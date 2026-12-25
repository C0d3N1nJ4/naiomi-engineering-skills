#!/usr/bin/env python3
"""Export native Agent Skills packages from canonical engineering guidance."""

from __future__ import annotations

import argparse
import json
import posixpath
import re
import sys
from pathlib import Path
from urllib.parse import quote, urlsplit

if __package__:
    from .generate_skill_registry import FENCE, render_registry, repository_root
else:
    from generate_skill_registry import FENCE, render_registry, repository_root

# The pack catalog reader is shared with the MCP server and uses only the standard library.
# Import it directly from the checkout so exporting requires no MCP installation.
sys.path.insert(0, str(repository_root() / "mcp" / "src"))
from naiomi_engineering_skills_mcp.packs import load_skill_packs, select_skill_pack

NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
LINK = re.compile(r"(?P<opening>\]\()(?P<target>[^)\s]+)(?P<closing>\))")
SOURCE_URL = "https://github.com/C0d3N1nJ4/naiomi-engineering-skills/blob/main/"
GENERATED = "<!-- Generated from canonical engineering skills; do not edit. -->"


def package_name(skill_id: str) -> str:
    name = "naiomi-" + skill_id.replace("/", "-")
    if len(name) > 64 or not NAME.fullmatch(name):
        raise ValueError(f"{skill_id}: invalid Agent Skills package name {name!r}")
    return name


def portable_links(markdown: str, source_path: str) -> str:
    """Retain external/anchor links and resolve repository links to canonical URLs."""
    def replace(match: re.Match[str]) -> str:
        target = match["target"]
        parts = urlsplit(target)
        if parts.scheme or parts.netloc or not parts.path:
            return match[0]
        if parts.path.startswith("/"):
            raise ValueError(f"{source_path}: unsupported absolute link {target!r}")
        path = posixpath.normpath(posixpath.join(posixpath.dirname(source_path), parts.path))
        if path == ".." or path.startswith("../"):
            raise ValueError(f"{source_path}: link escapes repository: {target!r}")
        url = SOURCE_URL + quote(path, safe="/%")
        if parts.query:
            url += "?" + parts.query
        if parts.fragment:
            url += "#" + parts.fragment
        return match["opening"] + url + match["closing"]

    lines: list[str] = []
    fence: str | None = None
    for line in markdown.splitlines(keepends=True):
        marker = FENCE.match(line)
        if fence is not None:
            lines.append(line)
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
        elif marker:
            fence = marker[1]
            lines.append(line)
        else:
            lines.append(LINK.sub(replace, line))
    return "".join(lines)


def render_skill(entry: dict[str, str], markdown: str) -> str:
    name = package_name(entry["id"])
    description = " ".join(
        (entry["description"] + " " + entry["when_to_use"]).split()
    )
    if not description or len(description) > 1024:
        raise ValueError(f"{entry['id']}: Agent Skills description must be 1–1024 characters")

    # JSON double-quoted strings are valid YAML scalars and avoid YAML punctuation traps.
    frontmatter = [
        "---",
        f"name: {name}",
        "description: " + json.dumps(description, ensure_ascii=False),
        "license: Apache-2.0",
        "metadata:",
        "  naiomi-skill-id: " + json.dumps(entry["id"]),
        "---",
        "",
        GENERATED,
        "",
    ]
    content = portable_links(markdown, entry["path"]).strip()
    if len(content.splitlines()) + len(frontmatter) > 500:
        raise ValueError(f"{name}: skill exceeds 500 lines; split guidance into references")
    return "\n".join(frontmatter) + "\n" + content + "\n"


def build_packages(root: Path, pack_id: str | None = None) -> dict[Path, str]:
    """Build package files in memory; refuse stale registry or colliding names."""
    registry = (root / "skills/registry.json").read_text(encoding="utf-8")
    if registry != render_registry(root):
        raise ValueError("Skill registry is stale; run scripts/generate_skill_registry.py")
    license_text = (root / "LICENSE").read_text(encoding="utf-8")
    files: dict[Path, str] = {}
    entries = json.loads(registry)["skills"]
    if pack_id is not None:
        pack = select_skill_pack(root, pack_id)
        by_id = {entry["id"]: entry for entry in entries}
        if not all(skill_id in by_id for skill_id in pack.skill_ids):
            raise ValueError("Skill pack references a skill missing from the registry.")
        entries = [by_id[skill_id] for skill_id in pack.skill_ids]
    for entry in entries:
        name = package_name(entry["id"])
        skill = Path(name) / "SKILL.md"
        if skill in files:
            raise ValueError(f"Duplicate Agent Skills package name: {name}")
        markdown = (root / entry["path"]).read_text(encoding="utf-8")
        files[skill] = render_skill(entry, markdown)
        files[Path(name) / "LICENSE"] = license_text
    return files


def check_output(output: Path, files: dict[Path, str], *, check: bool) -> None:
    """Refuse unexpected files and symlinks in a dedicated export directory."""
    if output.is_symlink() or (output.exists() and not output.is_dir()):
        raise ValueError("Export location must be a real directory")
    directories = {path.parent for path in files}
    if output.exists():
        for path in output.rglob("*"):
            relative = path.relative_to(output)
            if path.is_symlink():
                raise ValueError(f"Unexpected symlink in export directory: {relative}")
            if path.is_dir() and relative in directories:
                continue
            if path.is_file() and relative in files:
                continue
            raise ValueError(f"Unexpected export entry: {relative}; choose a fresh directory")
    for relative, expected in files.items():
        path = output / relative
        if check:
            if not path.is_file() or path.read_text(encoding="utf-8") != expected:
                raise ValueError(f"Missing or stale package file: {relative}")
        elif path.is_file():
            existing = path.read_text(encoding="utf-8")
            if existing != expected and (
                relative.name != "SKILL.md" or GENERATED not in existing
            ):
                raise ValueError(f"Refusing to overwrite non-generated file: {relative}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=repository_root())
    parser.add_argument("--output", type=Path, help="Dedicated export directory.")
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--pack", help="Export only one curated pack.")
    selection.add_argument("--list-packs", action="store_true", help="List available curated packs.")
    parser.add_argument("--check", action="store_true", help="Verify existing output without writing.")
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        if args.list_packs:
            if args.check or args.output:
                parser.error("--list-packs cannot be combined with --check or --output")
            for pack in load_skill_packs(root).values():
                print(f"{pack.id}: {pack.title} ({len(pack.skill_ids)} skills) — {pack.description}")
            return 0
        files = build_packages(root, args.pack)
        default_output = Path("dist/agent-skill-packs") / args.pack if args.pack else Path("dist/agent-skills")
        output = args.output or default_output
        output = output if output.is_absolute() else root / output
        check_output(output, files, check=args.check)
        if not args.check:
            for relative, content in files.items():
                destination = output / relative
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_text(content, encoding="utf-8")
        print(f"{'Verified' if args.check else 'Generated'} {len(files) // 2} Agent Skills packages in {output}")
        return 0
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"Agent Skills export failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
