#!/usr/bin/env python3
"""Validate Markdown titles, content, internal links, and skill structure."""

from __future__ import annotations

import argparse
import json
import re
import sys
import tomllib
from pathlib import Path
from urllib.parse import unquote

from check_required_sections import skill_errors

TITLE = re.compile(r"^#\s+\S.*$", re.MULTILINE)
LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
FENCE = re.compile(r"^\s*```")
EXTERNAL_SCHEMES = ("http://", "https://", "mailto:", "tel:", "data:")


def repository_root() -> Path:
    return Path(__file__).resolve().parents[1]


def _prose_without_fenced_code(text: str) -> str:
    lines: list[str] = []
    fenced = False
    for line in text.splitlines():
        if FENCE.match(line):
            fenced = not fenced
            continue
        if not fenced:
            lines.append(line)
    return "\n".join(lines)


def _link_target(raw_target: str) -> str:
    target = raw_target.strip()
    if target.startswith("<") and ">" in target:
        return target[1 : target.index(">")]
    # Markdown permits an optional title after a whitespace-separated URL.
    return target.split(maxsplit=1)[0]


def _slug(value: str) -> str:
    value = re.sub(r"[^\w\s-]", "", value.casefold())
    return re.sub(r"[-\s]+", "-", value).strip("-")


def _anchors(text: str) -> set[str]:
    anchors: set[str] = set()
    counts: dict[str, int] = {}
    for match in re.finditer(r"^#{1,6}\s+(.+?)\s*$", text, re.MULTILINE):
        base = _slug(match.group(1))
        count = counts.get(base, 0)
        anchors.add(base if count == 0 else f"{base}-{count}")
        counts[base] = count + 1
    return anchors


def markdown_errors(root: Path) -> list[str]:
    """Return validation errors for Markdown files below root."""
    errors = skill_errors(root)
    markdown_files = sorted(
        path for path in root.rglob("*.md") if ".git" not in path.parts and path.is_file()
    )
    anchors_by_path: dict[Path, set[str]] = {}

    for path in markdown_files:
        relative = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8")
        prose = _prose_without_fenced_code(text)
        if sum(1 for line in text.splitlines() if FENCE.match(line)) % 2:
            errors.append(f"{relative}: unclosed fenced code block")
        if not text.strip():
            errors.append(f"{relative}: empty Markdown file")
            continue
        if not TITLE.search(prose):
            errors.append(f"{relative}: missing level-one Markdown title")

        for raw_target in LINK.findall(prose):
            target = unquote(_link_target(raw_target))
            if not target or target.startswith(EXTERNAL_SCHEMES):
                continue

            file_part, separator, anchor = target.partition("#")
            # Templates intentionally demonstrate link shapes with explicit
            # example-* targets that consumers are expected to replace.
            if "templates" in path.parts and Path(file_part).name.startswith("example-"):
                continue
            if not file_part:
                destination = path
            else:
                destination = (path.parent / file_part).resolve()
                try:
                    destination.relative_to(root)
                except ValueError:
                    errors.append(f"{relative}: internal link escapes repository: {target}")
                    continue

            if not destination.exists():
                errors.append(f"{relative}: broken internal link: {target}")
                continue
            if destination.is_dir() or not separator or not anchor or destination.suffix != ".md":
                continue

            if destination not in anchors_by_path:
                destination_text = destination.read_text(encoding="utf-8")
                anchors_by_path[destination] = _anchors(_prose_without_fenced_code(destination_text))
            if anchor.casefold() not in anchors_by_path[destination]:
                errors.append(f"{relative}: missing Markdown anchor: {target}")

    return sorted(set(errors))


def structured_file_errors(root: Path) -> list[str]:
    """Validate non-Markdown configuration formats without third-party tools."""
    errors: list[str] = []
    for path in sorted(root.rglob("*.json")):
        if ".git" in path.parts:
            continue
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeError) as exc:
            errors.append(f"{path.relative_to(root).as_posix()}: invalid JSON: {exc}")

    for path in sorted(root.rglob("pyproject.toml")):
        try:
            tomllib.loads(path.read_text(encoding="utf-8"))
        except (tomllib.TOMLDecodeError, UnicodeError) as exc:
            errors.append(f"{path.relative_to(root).as_posix()}: invalid TOML: {exc}")

    for path in sorted(root.rglob("*.mdc")):
        relative = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---\n") or "\n---\n" not in text[4:]:
            errors.append(f"{relative}: missing closed YAML frontmatter")
            continue
        frontmatter = text.split("---", 2)[1]
        if not re.search(r"^description:\s*\S", frontmatter, re.MULTILINE):
            errors.append(f"{relative}: frontmatter requires a description")
        if not re.search(r"^alwaysApply:\s*(true|false)\s*$", frontmatter, re.MULTILINE):
            errors.append(f"{relative}: frontmatter requires boolean alwaysApply")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=repository_root())
    args = parser.parse_args()

    try:
        root = args.root.resolve()
        errors = markdown_errors(root) + structured_file_errors(root)
    except (OSError, UnicodeError) as exc:
        print(f"Unable to validate Markdown: {exc}", file=sys.stderr)
        return 2

    if errors:
        print("\n".join(errors), file=sys.stderr)
        print(f"\nMarkdown validation failed with {len(errors)} error(s).", file=sys.stderr)
        return 1
    print("Markdown validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
