#!/usr/bin/env python3
"""Antigravity PreToolUse hook guard against leaking personal paths or credentials."""

from __future__ import annotations

import json
import re
import sys
from typing import Any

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

SECRET_RX = re.compile(
    r"(?:"
    + r"ghp" + r"_[A-Za-z0-9]{20,}"
    + r"|"
    + r"AI" + r"za[0-9A-Za-z_-]{25,}"
    + r")"
)


def extract_strings(node: Any) -> list[str]:
    """Collect text payloads from write_file/edit_file hook arguments."""
    texts: list[str] = []
    if isinstance(node, str):
        texts.append(node)
    elif isinstance(node, dict):
        for key, value in node.items():
            if key.lower() in {"path", "file", "filepath", "target_file"}:
                continue
            texts.extend(extract_strings(value))
    elif isinstance(node, list):
        for item in node:
            texts.extend(extract_strings(item))
    return texts


def evaluate_payload(payload: dict[str, Any]) -> dict[str, str]:
    target = payload.get("tool_input") or payload.get("input") or payload
    for text in extract_strings(target):
        if LOCAL_PATH_RX.search(text):
            return {
                "decision": "deny",
                "reason": "Blocked write/edit containing an absolute personal machine path. Use relative paths or env vars.",
            }
        if SECRET_RX.search(text):
            return {
                "decision": "deny",
                "reason": "Blocked write/edit matching a credential token prefix. Move secrets to environment variables.",
            }
    return {}


def main() -> int:
    raw = sys.stdin.read().strip()
    if not raw:
        print("{}")
        return 0
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        print("{}")
        return 0

    result = evaluate_payload(payload)
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
