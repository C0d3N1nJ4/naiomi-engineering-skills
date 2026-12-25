"""Read and validate the shared, read-only skill pack catalog."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
SKILL_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*/[a-z0-9]+(?:-[a-z0-9]+)*")


@dataclass(frozen=True)
class SkillPack:
    id: str
    title: str
    description: str
    skill_ids: tuple[str, ...]

    def metadata(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "skill_count": len(self.skill_ids),
        }


def load_skill_packs(root: Path) -> dict[str, SkillPack]:
    """Validate all pack definitions and resolve only canonical skill IDs."""
    skills = (root / "skills").resolve()
    catalog = (skills / "packs.json").resolve()
    if not skills.is_relative_to(root.resolve()) or not catalog.is_relative_to(skills):
        raise ValueError("Skill pack catalog is outside the knowledge base.")
    data = json.loads(catalog.read_text(encoding="utf-8"))
    if (
        not isinstance(data, dict)
        or type(data.get("schema_version")) is not int
        or data["schema_version"] != 1
        or not isinstance(data.get("packs"), list)
        or not data["packs"]
    ):
        raise ValueError("Invalid skill pack catalog schema.")

    packs: dict[str, SkillPack] = {}
    for entry in data["packs"]:
        if not isinstance(entry, dict):
            raise ValueError("Invalid skill pack definition.")
        pack_id, title, description, skill_ids = (
            entry.get("id"), entry.get("title"), entry.get("description"), entry.get("skill_ids")
        )
        if not isinstance(pack_id, str) or not SLUG.fullmatch(pack_id):
            raise ValueError("Invalid skill pack ID.")
        if pack_id in packs:
            raise ValueError(f"Duplicate skill pack ID: {pack_id}")
        if not isinstance(title, str) or not title.strip() or not isinstance(description, str) or not description.strip():
            raise ValueError(f"Missing skill pack title or description: {pack_id}")
        if not isinstance(skill_ids, list) or not skill_ids:
            raise ValueError(f"Empty skill pack: {pack_id}")

        seen: set[str] = set()
        for skill_id in skill_ids:
            if not isinstance(skill_id, str) or not SKILL_ID.fullmatch(skill_id):
                raise ValueError(f"Invalid skill ID in pack: {pack_id}")
            if skill_id in seen:
                raise ValueError(f"Duplicate skill ID in pack: {pack_id}: {skill_id}")
            seen.add(skill_id)
            source = (skills / f"{skill_id}.md").resolve()
            if not source.is_relative_to(skills) or not source.is_file():
                raise ValueError(f"Unknown or unsafe skill ID in pack: {pack_id}: {skill_id}")
        packs[pack_id] = SkillPack(pack_id, title, description, tuple(skill_ids))
    return dict(sorted(packs.items()))


def select_skill_pack(root: Path, pack_id: str) -> SkillPack:
    packs = load_skill_packs(root)
    if pack_id not in packs:
        raise ValueError("Unknown skill pack ID. List available packs first.")
    return packs[pack_id]
