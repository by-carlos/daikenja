#!/usr/bin/env python3
"""Lint a domain glossary file (see the review skill's "Domain glossary" section).

Every line that starts with "- " must be one entry:

    - **TERM** — gloss of ten words or fewer. [project · YYYY-MM-DD · source]
    - **TERM** — gloss. [project · YYYY-MM-DD · source · unverified]

Headings, blank lines and plain prose are ignored, so the file can carry a
short header. Exit 0 when every entry passes, 1 when any is rejected, 2 on a
usage or read error. Rejected lines are printed as "<line>: <reason>".
"""
from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path

MAX_GLOSS_WORDS = 10
ENTRY = re.compile(
    r"^- \*\*(?P<term>[^*]+)\*\* — (?P<gloss>.+?) \[(?P<meta>[^\[\]]+)\]\s*$"
)


def check_line(text: str) -> str | None:
    """Return the reason the entry is rejected, or None when it passes."""
    m = ENTRY.match(text)
    if not m:
        return "not in the shape '- **TERM** — gloss. [project · date · source]'"
    if not m.group("term").strip():
        return "empty term"
    words = m.group("gloss").split()
    if len(words) > MAX_GLOSS_WORDS:
        return f"gloss is {len(words)} words, the cap is {MAX_GLOSS_WORDS}"
    meta = [part.strip() for part in m.group("meta").split("·")]
    if meta and meta[-1].lower() == "unverified":
        meta = meta[:-1]
    if len(meta) != 3 or not all(meta):
        return "bracket must hold project, date and source, separated by '·'"
    try:
        date.fromisoformat(meta[1])
    except ValueError:
        return f"date '{meta[1]}' is not YYYY-MM-DD"
    return None


def lint(text: str) -> list[tuple[int, str]]:
    problems: list[tuple[int, str]] = []
    seen: dict[tuple[str, str], int] = {}
    for number, line in enumerate(text.splitlines(), start=1):
        if not line.startswith("- "):
            continue
        reason = check_line(line)
        if reason:
            problems.append((number, reason))
            continue
        m = ENTRY.match(line)
        project = m.group("meta").split("·")[0].strip().lower()
        key = (m.group("term").strip().lower(), project)
        if key in seen:
            problems.append((number, f"duplicate of line {seen[key]} for the same project"))
        else:
            seen[key] = number
    return problems


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: glossary_lint.py <glossary.md>", file=sys.stderr)
        return 2
    path = Path(argv[1]).expanduser()
    try:
        text = path.read_text(encoding="utf-8-sig")
    except OSError as exc:
        print(f"cannot read {path}: {exc}", file=sys.stderr)
        return 2
    problems = lint(text)
    for number, reason in problems:
        print(f"{number}: {reason}")
    if problems:
        return 1
    print("glossary ok")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
