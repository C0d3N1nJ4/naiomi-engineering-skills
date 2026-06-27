#!/usr/bin/env python3
"""Validate the required structure of every Markdown skill."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = (
    "Purpose",
    "When To Use This",
    "When Not To Use This",
    "Core Principles",
    "Recommended Practices",
    "Common Mistakes",
    "Anti-Patterns",
    "Example Implementation Guidance",
    "Example Prompts For AI Assistants",
    "Review Checklist",
    "Related Skills",
    "References",
)
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)


def repository_root() -> Path:
    return Path(__file__).resolve().parents[1]


def skill_errors(root: Path) -> list[str]:
    """Return stable, human-readable errors for malformed skills."""
    errors: list[str] = []
    skills_root = root / "skills"
    if not skills_root.is_dir():
        return ["skills/: directory not found"]

    for path in sorted(skills_root.rglob("*.md")):
        if path == skills_root / "README.md":
            continue
        relative = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8")
        headings = [(len(m.group(1)), m.group(2).strip()) for m in HEADING.finditer(text)]
        h1s = [title for level, title in headings if level == 1]
        if len(h1s) != 1:
            errors.append(f"{relative}: expected exactly one level-one title; found {len(h1s)}")

        level_two = [title for level, title in headings if level == 2]
        positions: list[int] = []
        for section in REQUIRED_SECTIONS:
            occurrences = [index for index, title in enumerate(level_two) if title == section]
            if not occurrences:
                errors.append(f"{relative}: missing required section '## {section}'")
                continue
            if len(occurrences) > 1:
                errors.append(f"{relative}: duplicate required section '## {section}'")
            positions.append(occurrences[0])
        if len(positions) == len(REQUIRED_SECTIONS) and positions != sorted(positions):
            errors.append(f"{relative}: required sections are not in the required order")

        section_matches = [
            match for match in HEADING.finditer(text) if len(match.group(1)) == 2
        ]
        for index, match in enumerate(section_matches):
            if match.group(2).strip() not in REQUIRED_SECTIONS:
                continue
            content_start = match.end()
            content_end = (
                section_matches[index + 1].start()
                if index + 1 < len(section_matches)
                else len(text)
            )
            if not text[content_start:content_end].strip():
                errors.append(
                    f"{relative}: required section '## {match.group(2).strip()}' is empty"
                )

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=repository_root(),
        help="Repository root (defaults to the parent of scripts/).",
    )
    args = parser.parse_args()

    try:
        errors = skill_errors(args.root.resolve())
    except (OSError, UnicodeError) as exc:
        print(f"Unable to read skills: {exc}", file=sys.stderr)
        return 2

    if errors:
        print("\n".join(errors), file=sys.stderr)
        print(f"\nRequired-section validation failed with {len(errors)} error(s).", file=sys.stderr)
        return 1
    print("Required-section validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
