#!/usr/bin/env python3
"""Verify Git index hygiene: reject local AI caches and absolute personal machine paths."""

from __future__ import annotations

import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]

FORBIDDEN_EXACT = {
    "graphify-out/.graphify_python",
    "graphify-out/.graphify_root",
    "graphify-out/cost.json",
}
FORBIDDEN_PREFIXES = ("graphify-out/cache/", ".gemini/", ".cursor/")
CODE_EXTENSIONS = {".py", ".js", ".ts", ".json", ".yml", ".yaml", ".css", ".sh", ".ps1"}

LOCAL_PATH_RX = re.compile(
    r"(?:"
    + r"[A-Za-z]:" + r"\\" + r"Users" + r"\\"
    + r"|"
    + r"[A-Za-z]:/" + r"Users/"
    + r"|"
    + r"(?<![A-Za-z0-9._-])/(?:Users|home)/[A-Za-z0-9._-]+/"
    + r")",
    re.IGNORECASE,
)


def scan_paths_in_text(text: str) -> list[tuple[int, str]]:
    """Return (line_number, snippet) pairs matching personal machine paths."""
    hits: list[tuple[int, str]] = []
    for line_no, line in enumerate(text.splitlines(), 1):
        if LOCAL_PATH_RX.search(line):
            hits.append((line_no, line.strip()[:120]))
    return hits


def find_forbidden_files(tracked_files: list[str]) -> list[str]:
    """Return tracked paths matching forbidden AI metadata or cache locations."""
    return [
        rel
        for rel in tracked_files
        if rel in FORBIDDEN_EXACT or rel.startswith(FORBIDDEN_PREFIXES)
    ]


def git_tracked_files(root: pathlib.Path) -> list[str]:
    res = subprocess.run(
        ["git", "-c", "core.quotepath=false", "ls-files"],
        cwd=root,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return [line for line in res.stdout.splitlines() if line.strip()]


def audit_repository(root: pathlib.Path = ROOT) -> tuple[int, list[str]]:
    """Audit all git-tracked files under root and return (count, violations)."""
    tracked = git_tracked_files(root)
    violations: list[str] = []

    forbidden = set(find_forbidden_files(tracked))
    for rel in sorted(forbidden):
        violations.append(f"Forbidden local cache/metadata tracked in Git: {rel}")

    for rel in tracked:
        if rel in forbidden:
            continue
        file_path = root / rel
        if not file_path.is_file() or file_path.suffix.lower() not in CODE_EXTENSIONS:
            continue
        text = file_path.read_text(encoding="utf-8", errors="replace")
        for line_no, snippet in scan_paths_in_text(text):
            violations.append(f"Absolute local path in {rel}:{line_no} -> {snippet}")

    return len(tracked), violations


def main() -> int:
    count, violations = audit_repository(ROOT)
    print(f"Tracked files audited: {count}")
    if violations:
        print("HYGIENE VIOLATIONS:")
        for item in violations:
            print(" -", item)
        return 1

    print("OK - 0 local AI cache files or personal machine paths found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
