#!/usr/bin/env python3
"""Unit and structural tests for portable workflow scripts and plugin configuration."""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import check_links
import check_repo_hygiene


class RepoHygieneTests(unittest.TestCase):
    def test_scan_paths_detects_personal_paths_and_allows_relative(self) -> None:
        win_path = "C:" + chr(92) + "Users" + chr(92) + "alice" + chr(92) + "repo" + chr(92) + "file.py"
        mac_path = "/" + "Users" + "/alice/repo/file.py"
        linux_path = "/" + "home" + "/alice/repo/file.py"
        clean_code = "from pathlib import Path\nROOT = Path(__file__).resolve().parents[1]\n"

        self.assertEqual(len(check_repo_hygiene.scan_paths_in_text(win_path)), 1)
        self.assertEqual(len(check_repo_hygiene.scan_paths_in_text(mac_path)), 1)
        self.assertEqual(len(check_repo_hygiene.scan_paths_in_text(linux_path)), 1)
        self.assertEqual(check_repo_hygiene.scan_paths_in_text(clean_code), [])

    def test_find_forbidden_files_detects_ai_caches(self) -> None:
        tracked = [
            "README.md",
            "scripts/check_repo_hygiene.py",
            "graphify-out/cost.json",
            "graphify-out/cache/stat-index.json",
            ".gemini/settings.json",
        ]
        found = check_repo_hygiene.find_forbidden_files(tracked)
        self.assertEqual(
            found,
            [
                "graphify-out/cost.json",
                "graphify-out/cache/stat-index.json",
                ".gemini/settings.json",
            ],
        )


class MarkdownLinksTests(unittest.TestCase):
    def test_check_markdown_links_catches_broken_and_ignores_fenced_and_schemes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            (tmp_root / "docs").mkdir()
            (tmp_root / "docs" / "guide with spaces.md").write_text("# Guide\n", encoding="utf-8")
            (tmp_root / "README.md").write_text(
                "\n".join(
                    [
                        "[Valid](./docs/guide%20with%20spaces.md)",
                        "[External](https://example.com)",
                        "[Plugin](antigravity://customizations/marketplaces)",
                        "[Missing](./docs/does-not-exist.md)",
                        "```markdown",
                        "[CodeBlockExample](./ignored/nonexistent.md)",
                        "```",
                    ]
                ),
                encoding="utf-8",
            )
            num_files, checked, broken = check_links.check_markdown_links(tmp_root)
            self.assertEqual(num_files, 2)
            self.assertEqual(checked, 2)
            self.assertEqual(broken, ["README.md -> ./docs/does-not-exist.md"])


class HookGuardTests(unittest.TestCase):
    def _run_hook(self, payload: dict) -> dict:
        proc = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "hook_hygiene_guard.py")],
            input=json.dumps(payload),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        return json.loads(proc.stdout.strip())

    def test_hook_denies_personal_path_and_secret_prefix(self) -> None:
        leaked_path = "C:" + chr(92) + "Users" + chr(92) + "dev" + chr(92) + "secret.txt"
        denied_path = self._run_hook({"tool_input": {"Content": f'BASE = "{leaked_path}"'}})
        self.assertEqual(denied_path.get("decision"), "deny")

        fake_tok = "ghp" + "_" + ("A1b2C3d4E5" * 3)
        denied_secret = self._run_hook({"tool_input": {"Replacement": f'TOKEN = "{fake_tok}"'}})
        self.assertEqual(denied_secret.get("decision"), "deny")

    def test_hook_allows_clean_code(self) -> None:
        allowed = self._run_hook(
            {"tool_input": {"Content": "from pathlib import Path\nROOT = Path(__file__).resolve().parent\n"}}
        )
        self.assertEqual(allowed, {})


class PluginIntegrityTests(unittest.TestCase):
    def test_manifests_skills_and_rules_follow_antigravity_schema(self) -> None:
        plugin = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
        self.assertRegex(plugin["name"], r"^[a-z0-9]+(-[a-z0-9]+)*$")
        for forbidden_prefix in ("antigravity", "gemini", "claude", "cursor"):
            self.assertFalse(plugin["name"].startswith(forbidden_prefix))
            self.assertFalse(plugin["displayName"].lower().startswith(forbidden_prefix))
        self.assertTrue((ROOT / plugin["logo"]).is_file())

        hooks = json.loads((ROOT / "hooks.json").read_text(encoding="utf-8"))
        self.assertIn("hygiene-guard", hooks)

        board_tpl = json.loads((ROOT / "templates" / "project-board.example.json").read_text(encoding="utf-8"))
        self.assertIn("views", board_tpl)

        skills_dir = ROOT / "skills"
        skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir())
        self.assertGreaterEqual(len(skill_dirs), 4)
        for sdir in skill_dirs:
            skill_md = (sdir / "SKILL.md").read_text(encoding="utf-8")
            match = re.search(r"^name:\s*(\S+)\s*$", skill_md, re.M)
            self.assertIsNotNone(match, f"Missing name in {sdir.name}/SKILL.md")
            self.assertEqual(match.group(1), sdir.name)

        ddd_rule = (ROOT / "rules" / "ddd-python-guardrails.md").read_text(encoding="utf-8")
        self.assertIn('globs: "**/*.py"', ddd_rule)


if __name__ == "__main__":
    unittest.main()
