#!/usr/bin/env python3
"""Validate all relative Markdown links across the repository."""

from __future__ import annotations

import pathlib
import re
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parents[1]
IGNORED_DIRS = {".git", "node_modules", ".venv", "venv"}
EXTERNAL_SCHEMES = ("http://", "https://", "mailto:", "antigravity://", "customization://", "#")
FENCED_BLOCK_RX = re.compile(r"```.*?```|~~~.*?~~~", re.DOTALL)


def iter_markdown_files(root: pathlib.Path) -> list[pathlib.Path]:
    return sorted(
        p
        for p in root.rglob("*.md")
        if not any(part in IGNORED_DIRS for part in p.parts)
    )


def check_markdown_links(root: pathlib.Path) -> tuple[int, int, list[str]]:
    """Return (markdown_file_count, relative_links_checked, broken_links)."""
    md_files = iter_markdown_files(root)
    checked = 0
    broken: list[str] = []

    for md_file in md_files:
        raw_text = md_file.read_text(encoding="utf-8", errors="replace")
        text = FENCED_BLOCK_RX.sub("", raw_text)
        for match in re.finditer(r"\[[^\]]*\]\((<[^>]+>|[^)\s]+)\)", text):
            raw = match.group(1).strip("<>")
            if raw.startswith(EXTERNAL_SCHEMES):
                continue
            target_rel = urllib.parse.unquote(raw.split("#")[0])
            if not target_rel:
                continue
            target = (md_file.parent / target_rel).resolve()
            checked += 1
            if not target.exists():
                broken.append(f"{md_file.relative_to(root).as_posix()} -> {raw}")

    return len(md_files), checked, broken


def main() -> int:
    num_files, checked, broken = check_markdown_links(ROOT)
    print(f"Markdown files checked: {num_files} | Relative links: {checked}")
    if broken:
        print("BROKEN LINKS:")
        for item in broken:
            print(" -", item)
        return 1

    print("OK - 0 broken links")
    return 0


if __name__ == "__main__":
    sys.exit(main())
