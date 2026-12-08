---
name: github-traceability
description: >-
  Provision full GitHub traceability via gh CLI and GraphQL: labels, milestones,
  issues linking to Swarm Boards (#seq) and Gates, GitHub Projects v2 custom
  fields and multi-layout views (Table, Board Kanban, Filtered, Roadmap), About/Topics,
  and Releases.
---

# GitHub Traceability & Projects v2 Setup

Use `scripts/setup_github_project.py` (with `--config <file>.json`, `--owner`, `--repo`) to create idempotent GitHub traceability without Windows PowerShell UTF-8 encoding issues or fragile inline quoting.

## 1. Prerequisites Verification

```bash
gh auth status          # Must include 'repo' and 'project' scopes (plus 'workflow' if pushing CI)
git status -s           # Repository should have target files committed or staged intentionally
```

## 2. Declarative Board Configuration (`templates/project-board.example.json`)

Define your project structure declaratively:
- **`labels`**: semantic categories (`infra-repo`, `feature`, `swarm-gate`, `qa`, `release`).
- **`milestones`**: ordered delivery stages with ISO-8601 `due_on` timestamps (`close: true` for completed milestones).
- **`project`**: title, short `description`, `readme`, `Status` options (`Backlog`, `Ready`, `In progress`, `In review`, `Done`), and custom fields (`Module`, `Type`, `Deadline`, `Completed On`, `Commit Ref`, `Board / Gate Ref`).
- **`views`**:
  1. `Table Overview` (`TABLE_LAYOUT`) showing all traceability columns;
  2. `Board (Kanban)` (`BOARD_LAYOUT`) grouped vertically by `Status`;
  3. Filtered Table (`TABLE_LAYOUT` + `filter`, e.g., `label:swarm-gate`);
  4. `Roadmap` (`ROADMAP_LAYOUT`).
- **`issues`**: each issue attaches exact `blob/main/` links verified on disk, commit hashes, and Swarm Board / Gate references (`Board #01-#24 · Gate 1 Approved`).

## 3. Execution & Verification

```bash
# 1. Dry-run to validate paths, fields, and issue specs locally
python scripts/setup_github_project.py --config templates/project-board.example.json --owner <OWNER> --repo <OWNER>/<REPO> --dry-run

# 2. Apply idempotently
python scripts/setup_github_project.py --config templates/project-board.example.json --owner <OWNER> --repo <OWNER>/<REPO>
```

Note that `CreateProjectV2ViewInput` does not accept `filter`; filters are always applied immediately afterward via `updateProjectV2View`.

## 4. Repository Polish (`About`, `Topics`, `Release`)

1. Set concise repository `description`, `homepage` (pointing directly to the Project Board view `.../views/2`), and `has_wiki: false` if unused via `PATCH repos/<OWNER>/<REPO>`.
2. Set `topics` via `PUT repos/<OWNER>/<REPO>/topics`.
3. Create an immutable tagged release (`gh release create v1.0.0 ...`) attaching final deliverables when shipping milestones.
