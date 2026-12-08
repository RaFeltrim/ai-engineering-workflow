#!/usr/bin/env python3
"""
Idempotent GitHub traceability setup via gh CLI & GraphQL.

Provisions Labels, Milestones, a GitHub Project v2 (with custom fields and
multi-layout views: Table, Kanban Board, Filtered Table, Roadmap), and Issues
referencing commits, artifacts, and Swarm Boards/Gates.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.parse
from pathlib import Path
from typing import Any

DESIRED_STATUS_OPTIONS = [
    {"name": "Backlog", "color": "GRAY", "description": ""},
    {"name": "Ready", "color": "BLUE", "description": ""},
    {"name": "In progress", "color": "YELLOW", "description": ""},
    {"name": "In review", "color": "PURPLE", "description": ""},
    {"name": "Done", "color": "GREEN", "description": ""},
]

STATUS_FALLBACK_MAP = {
    "Backlog": "Todo",
    "Ready": "Todo",
    "In progress": "In Progress",
    "In review": "In Progress",
    "Done": "Done",
}

CREATE_VIEW_MUT = """
mutation($input: CreateProjectV2ViewInput!) {
  createProjectV2View(input: $input) {
    projectV2View { id name number layout }
  }
}
"""

UPDATE_VIEW_MUT = """
mutation($input: UpdateProjectV2ViewInput!) {
  updateProjectV2View(input: $input) {
    projectV2View { id name number layout filter }
  }
}
"""

UPDATE_FIELD_MUT = """
mutation($fieldId: ID!, $options: [ProjectV2SingleSelectFieldOptionInput!]!) {
  updateProjectV2Field(input: { fieldId: $fieldId, singleSelectOptions: $options }) {
    projectV2Field {
      ... on ProjectV2SingleSelectField {
        id
        name
        options { id name }
      }
    }
  }
}
"""


def run_gh(args: list[str], cwd: Path, check: bool = True) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    res = subprocess.run(["gh", *args], cwd=str(cwd), capture_output=True, text=True, encoding="utf-8", env=env)
    if check and res.returncode != 0:
        raise RuntimeError(f"gh failed ({res.returncode}): gh {' '.join(args)}\n{res.stderr or res.stdout}")
    return res


def run_gh_json(args: list[str], cwd: Path) -> Any:
    res = run_gh(args, cwd=cwd, check=True)
    return json.loads(res.stdout) if res.stdout.strip() else None


def run_graphql(query: str, variables: dict[str, Any], cwd: Path, check: bool = True) -> dict[str, Any]:
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".json", delete=False) as tf:
        json.dump({"query": query, "variables": variables}, tf, ensure_ascii=False)
        tf_path = tf.name
    try:
        res = run_gh(["api", "graphql", "--input", tf_path], cwd=cwd, check=check)
    finally:
        os.unlink(tf_path)
    if res.returncode != 0:
        return {"_error": res.stderr or res.stdout}
    data = json.loads(res.stdout)
    if data.get("errors"):
        if check:
            raise RuntimeError(f"GraphQL errors: {json.dumps(data['errors'], ensure_ascii=False)}")
        return {"_error": json.dumps(data["errors"], ensure_ascii=False)}
    return data


def gh_api_input(endpoint: str, method: str, payload: dict[str, Any], cwd: Path) -> Any:
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".json", delete=False) as tf:
        json.dump(payload, tf, ensure_ascii=False)
        tf_path = tf.name
    try:
        return run_gh_json(["api", endpoint, "--method", method, "--input", tf_path], cwd=cwd)
    finally:
        os.unlink(tf_path)


def format_artifact_bullets(repo_root: Path, repo_slug: str, rel_paths: list[str]) -> str:
    lines: list[str] = []
    for rel in rel_paths:
        full = repo_root / rel
        if not full.exists():
            continue
        kind = "tree" if full.is_dir() else "blob"
        encoded = urllib.parse.quote(rel.replace("\\", "/"), safe="/")
        lines.append(f"- [`{rel}`](https://github.com/{repo_slug}/{kind}/main/{encoded})")
    return "\n".join(lines) if lines else "- *(See repository commit history)*"


def format_issue_body(spec: dict[str, Any], repo_root: Path, repo_slug: str) -> str:
    fields = spec.get("fields", {})
    rows = "\n".join(f"| **{k}** | `{v}` |" for k, v in fields.items() if v)
    artifacts = format_artifact_bullets(repo_root, repo_slug, spec.get("paths", []))
    return (
        f"## Summary\n\n{spec['summary']}\n\n"
        f"## Traceability Metadata\n\n"
        f"| Field | Value |\n| :--- | :--- |\n{rows}\n\n"
        f"## Audit & Evidence (Swarm / Verification)\n\n{spec.get('traceability', '')}\n\n"
        f"## Repository Artifacts\n\n{artifacts}\n"
    )


def apply_board(config: dict[str, Any], owner: str, repo_slug: str, repo_root: Path, dry_run: bool) -> dict[str, Any]:
    labels = config.get("labels", [])
    milestones = config.get("milestones", [])
    project_cfg = config["project"]
    custom_fields = config.get("custom_fields", [])
    views_cfg = config.get("views", [])
    issues = config.get("issues", [])

    if dry_run:
        return {
            "dry_run": True,
            "owner": owner,
            "repo": repo_slug,
            "labels": len(labels),
            "milestones": len(milestones),
            "project_title": project_cfg["title"],
            "custom_fields": [f["name"] for f in custom_fields],
            "views": [v["name"] for v in views_cfg],
            "issues": len(issues),
        }

    # 1. Labels
    for lbl in labels:
        run_gh(["label", "create", lbl["name"], "--repo", repo_slug, "--color", lbl["color"], "--description", lbl.get("description", ""), "--force"], cwd=repo_root)

    # 2. Milestones
    existing_ms = {m["title"]: m for m in run_gh_json(["api", f"repos/{repo_slug}/milestones?state=all&per_page=100"], cwd=repo_root)}
    ms_numbers: dict[str, int] = {}
    for ms in milestones:
        title = ms["title"]
        if title in existing_ms:
            num = existing_ms[title]["number"]
            if existing_ms[title]["state"] != "open":
                gh_api_input(f"repos/{repo_slug}/milestones/{num}", "PATCH", {"state": "open"}, cwd=repo_root)
        else:
            payload = {"title": title, "state": "open", "description": ms.get("description", "")}
            if ms.get("due_on"):
                payload["due_on"] = ms["due_on"]
            created = gh_api_input(f"repos/{repo_slug}/milestones", "POST", payload, cwd=repo_root)
            num = created["number"]
        ms_numbers[title] = num

    # 3. Project v2
    projects = run_gh_json(["project", "list", "--owner", owner, "--limit", "50", "--format", "json"], cwd=repo_root)
    proj = next((p for p in projects.get("projects", []) if p.get("title") == project_cfg["title"]), None)
    if not proj:
        proj = run_gh_json(["project", "create", "--owner", owner, "--title", project_cfg["title"], "--format", "json"], cwd=repo_root)

    proj_num = str(proj["number"])
    proj_id = proj["id"]
    link_res = run_gh(["project", "link", proj_num, "--owner", owner, "--repo", repo_slug], cwd=repo_root, check=False)
    if link_res.returncode != 0 and "already" not in (link_res.stderr or "").lower():
        raise RuntimeError(link_res.stderr)

    run_gh(
        [
            "project", "edit", proj_num, "--owner", owner,
            "--visibility", project_cfg.get("visibility", "PUBLIC"),
            "--description", project_cfg.get("description", ""),
            "--readme", project_cfg.get("readme", ""),
        ],
        cwd=repo_root,
    )

    # 4. Status + Custom Fields
    fields_raw = run_gh_json(["project", "field-list", proj_num, "--owner", owner, "--format", "json"], cwd=repo_root)
    status_field = next((f for f in fields_raw.get("fields", []) if f["name"] == "Status"), None)
    if status_field:
        run_graphql(UPDATE_FIELD_MUT, {"fieldId": status_field["id"], "options": DESIRED_STATUS_OPTIONS}, cwd=repo_root, check=False)

    existing_field_names = {f["name"] for f in run_gh_json(["project", "field-list", proj_num, "--owner", owner, "--format", "json"], cwd=repo_root).get("fields", [])}
    for cf in custom_fields:
        if cf["name"] in existing_field_names:
            continue
        args = ["project", "field-create", proj_num, "--owner", owner, "--name", cf["name"], "--data-type", cf["data_type"]]
        if cf.get("options"):
            args.extend(["--single-select-options", ",".join(cf["options"])])
        run_gh(args, cwd=repo_root)
        time.sleep(0.25)

    fields_by_name = {f["name"]: f for f in run_gh_json(["project", "field-list", proj_num, "--owner", owner, "--format", "json"], cwd=repo_root).get("fields", [])}

    # 5. Issues & Items
    existing_issues = {i["title"]: i for i in run_gh_json(["issue", "list", "--repo", repo_slug, "--state", "all", "--limit", "100", "--json", "number,title,state,url"], cwd=repo_root)}
    existing_items = {
        (it.get("content") or {}).get("url"): it["id"]
        for it in run_gh_json(["project", "item-list", proj_num, "--owner", owner, "--limit", "100", "--format", "json"], cwd=repo_root).get("items", [])
        if (it.get("content") or {}).get("url")
    }

    for spec in issues:
        title = spec["title"]
        if title in existing_issues:
            issue = existing_issues[title]
            issue_url, issue_num, issue_state = issue["url"], issue["number"], issue["state"]
        else:
            body = format_issue_body(spec, repo_root, repo_slug)
            with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".md", delete=False) as tf:
                tf.write(body)
                tf_path = tf.name
            try:
                args = ["issue", "create", "--repo", repo_slug, "--title", title, "--body-file", tf_path]
                if spec.get("milestone"):
                    args.extend(["--milestone", spec["milestone"]])
                for lbl in spec.get("labels", []):
                    args.extend(["--label", lbl])
                issue_url = run_gh(args, cwd=repo_root).stdout.strip().splitlines()[-1].strip()
                issue_num = int(issue_url.rstrip("/").split("/")[-1])
                issue_state = "OPEN"
            finally:
                os.unlink(tf_path)
            time.sleep(0.25)

        item_id = existing_items.get(issue_url)
        if not item_id:
            item_id = run_gh_json(["project", "item-add", proj_num, "--owner", owner, "--url", issue_url, "--format", "json"], cwd=repo_root)["id"]
            time.sleep(0.25)

        status_opts = {o["name"].lower(): o["id"] for o in fields_by_name["Status"].get("options", [])}
        desired_status = spec.get("status", "Backlog")
        status_opt_id = status_opts.get(desired_status.lower()) or status_opts.get(STATUS_FALLBACK_MAP.get(desired_status, desired_status).lower())
        if status_opt_id:
            run_gh(["project", "item-edit", "--project-id", proj_id, "--id", item_id, "--field-id", fields_by_name["Status"]["id"], "--single-select-option-id", status_opt_id], cwd=repo_root)
            time.sleep(0.25)

        for fname, fval in spec.get("fields", {}).items():
            if not fval or fname not in fields_by_name:
                continue
            fdef = fields_by_name[fname]
            args = ["project", "item-edit", "--project-id", proj_id, "--id", item_id, "--field-id", fdef["id"]]
            if fdef["type"] == "ProjectV2SingleSelectField":
                opt = next((o for o in fdef.get("options", []) if o["name"] == fval), None)
                if not opt:
                    raise RuntimeError(f"Option '{fval}' missing in field '{fname}'")
                args.extend(["--single-select-option-id", opt["id"]])
            elif any(cf["name"] == fname and cf["data_type"] == "DATE" for cf in custom_fields):
                args.extend(["--date", fval])
            else:
                args.extend(["--text", fval])
            run_gh(args, cwd=repo_root)
            time.sleep(0.25)

        if spec.get("state") == "CLOSED" and issue_state != "CLOSED":
            run_gh(["issue", "close", str(issue_num), "--repo", repo_slug, "--reason", "completed"], cwd=repo_root)
            time.sleep(0.25)

    # 6. Views
    q_views = """query($id: ID!) { node(id: $id) { ... on ProjectV2 { views(first: 20) { nodes { id name number layout } } } } }"""
    cur_views = run_graphql(q_views, {"id": proj_id}, cwd=repo_root)["data"]["node"]["views"]["nodes"]
    views_by_name = {v["name"]: v for v in cur_views}
    views_by_num = {v["number"]: v for v in cur_views}

    for idx, vcfg in enumerate(views_cfg, start=1):
        vname = vcfg["name"]
        vlayout = vcfg["layout"]
        vis_ids = [fields_by_name[n]["id"] for n in vcfg.get("visible_fields", []) if n in fields_by_name]
        existing_v = views_by_name.get(vname) or (views_by_num.get(1) if idx == 1 and vcfg.get("replace_default") else None)

        if existing_v:
            vid = existing_v["id"]
        else:
            create_in: dict[str, Any] = {"projectId": proj_id, "name": vname, "layout": vlayout}
            if vis_ids and vlayout != "ROADMAP_LAYOUT":
                create_in["configuration"] = {"visibleFieldIds": vis_ids}
            res = run_graphql(CREATE_VIEW_MUT, {"input": create_in}, cwd=repo_root, check=False)
            if "_error" in res:
                res = run_graphql(CREATE_VIEW_MUT, {"input": {"projectId": proj_id, "name": vname, "layout": vlayout}}, cwd=repo_root)
            vid = res["data"]["createProjectV2View"]["projectV2View"]["id"]

        update_in: dict[str, Any] = {"viewId": vid, "name": vname, "layout": vlayout}
        if vcfg.get("filter"):
            update_in["filter"] = vcfg["filter"]
        if vis_ids and vlayout != "ROADMAP_LAYOUT":
            update_in["configuration"] = {"visibleFieldIds": vis_ids}
        run_graphql(UPDATE_VIEW_MUT, {"input": update_in}, cwd=repo_root, check=False)

    # 7. Close completed milestones
    for ms in milestones:
        if ms.get("close"):
            gh_api_input(f"repos/{repo_slug}/milestones/{ms_numbers[ms['title']]}", "PATCH", {"state": "closed"}, cwd=repo_root)

    return {"project_number": proj["number"], "project_url": proj["url"], "issues_processed": len(issues)}


def main() -> int:
    parser = argparse.ArgumentParser(description="Provision GitHub Project v2 traceability from JSON config.")
    parser.add_argument("--config", required=True, help="Path to JSON board specification.")
    parser.add_argument("--owner", required=True, help="GitHub user or org login.")
    parser.add_argument("--repo", required=True, help="Target repository slug (OWNER/REPO).")
    parser.add_argument("--dry-run", action="store_true", help="Validate config without calling gh.")
    args = parser.parse_args()

    cfg_path = Path(args.config).resolve()
    config = json.loads(cfg_path.read_text(encoding="utf-8"))
    repo_root = Path.cwd()
    summary = apply_board(config, args.owner, args.repo, repo_root, dry_run=args.dry_run)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
