#!/usr/bin/env python3
"""Generate the machine-readable skill registry from canonical Markdown."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SCHEMA_VERSION = 1
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
HEADING = re.compile(r"^(#{1,2})[ \t]+(.+?)[ \t]*$")
FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})(.*)$")
METADATA_SECTIONS = {
    "Purpose": "description",
    "When To Use This": "when_to_use",
    "When Not To Use This": "when_not_to_use",
}


def repository_root() -> Path:
    return Path(__file__).resolve().parents[1]


def extract_metadata(text: str, path: str) -> dict[str, str]:
    """Capture the title and metadata sections, ignoring fenced-code headings."""
    titles: list[str] = []
    sections: dict[str, list[str]] = {}
    active: str | None = None
    fence: str | None = None

    for line in text.splitlines():
        marker = FENCE.match(line)
        if fence is not None:
            if active is not None:
                sections[active].append(line)
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
            continue
        if marker:
            fence = marker[1]
            if active is not None:
                sections[active].append(line)
            continue

        heading = HEADING.match(line)
        if heading:
            level, title = heading.groups()
            active = None
            if level == "#":
                titles.append(title.strip())
            elif title in METADATA_SECTIONS:
                if title in sections:
                    raise ValueError(f"{path}: duplicate metadata section {title!r}")
                sections[title] = []
                active = title
        elif active is not None:
            sections[active].append(line)

    if len(titles) != 1 or not titles[0]:
        raise ValueError(f"{path}: expected exactly one non-empty title")

    result = {"title": titles[0]}
    for heading, key in METADATA_SECTIONS.items():
        value = "\n".join(sections.get(heading, [])).strip()
        if not value:
            raise ValueError(f"{path}: missing or empty metadata section {heading!r}")
        result[key] = value
    return result


def build_registry(root: Path) -> dict[str, object]:
    """Return one deterministic entry for every skill, excluding the catalog."""
    skills_root = root / "skills"
    if not skills_root.is_dir():
        raise ValueError("skills/: directory not found")

    skills: list[dict[str, str]] = []
    for path in sorted(skills_root.rglob("*.md")):
        if path == skills_root / "README.md":
            continue
        relative = path.relative_to(skills_root)
        if len(relative.parts) != 2 or not all(
            SLUG.fullmatch(part) for part in (relative.parts[0], relative.stem)
        ):
            raise ValueError(f"skills/{relative.as_posix()}: expected category/skill-name.md")
        if not path.resolve().is_relative_to(skills_root.resolve()):
            raise ValueError(f"skills/{relative.as_posix()}: path escapes skills directory")
        repository_path = path.relative_to(root).as_posix()
        skills.append({
            "id": relative.with_suffix("").as_posix(),
            "category": relative.parts[0],
            "path": repository_path,
            **extract_metadata(path.read_text(encoding="utf-8"), repository_path),
        })

    if not skills:
        raise ValueError("skills/: no skill documents found")
    return {"schema_version": SCHEMA_VERSION, "skills": skills}


def render_registry(root: Path) -> str:
    return json.dumps(build_registry(root), ensure_ascii=False, indent=2) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=repository_root())
    parser.add_argument("--output", type=Path, default=Path("skills/registry.json"))
    parser.add_argument("--check", action="store_true", help="Fail if the registry is stale.")
    args = parser.parse_args()
    root = args.root.resolve()
    output = args.output if args.output.is_absolute() else root / args.output

    try:
        generated = render_registry(root)
        if args.check:
            if not output.is_file() or output.read_text(encoding="utf-8") != generated:
                print(f"{output}: registry is missing or stale; regenerate it.", file=sys.stderr)
                return 1
            print("Generated skill registry is current.")
            return 0
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(generated, encoding="utf-8")
        print(f"Wrote {output}")
        return 0
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"Unable to generate skill registry: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
