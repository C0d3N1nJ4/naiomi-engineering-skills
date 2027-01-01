from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from scripts.generate_agent_skills import (
    SOURCE_URL,
    build_packages,
    check_output,
    package_name,
    portable_links,
)
from scripts.generate_skill_registry import render_registry

SKILL = """# Example Skill

## Purpose

Design reliable services: validate inputs.

## When To Use This

When building a service.

## When Not To Use This

Do not use for trivial changes.

## Core Principles

Prefer tests and small changes.

## Related Skills

- [Other](other.md#purpose)
- [Standard](../../standards/skill-writing-standard.md)
- [External](https://example.com)
- [Purpose](#purpose)

```
[Example](other.md)
```
"""


class AgentSkillsTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        (self.root / "skills/backend").mkdir(parents=True)
        self.source = self.root / "skills/backend/service.md"
        self.source.write_text(SKILL, encoding="utf-8")
        (self.root / "LICENSE").write_text("Example license\n", encoding="utf-8")
        self.registry = self.root / "skills/registry.json"
        self.registry.write_text(render_registry(self.root), encoding="utf-8")

    def test_native_package_contains_identity_description_guidance_and_license(self) -> None:
        files = build_packages(self.root)
        skill = files[Path("naiomi-backend-service/SKILL.md")]
        frontmatter = skill.split("---\n", 2)[1]
        fields = dict(line.split(": ", 1) for line in frontmatter.splitlines() if ": " in line)
        self.assertEqual("naiomi-backend-service", fields["name"])
        self.assertIn("When building a service.", json.loads(fields["description"]))
        self.assertIn("Do not use for trivial changes.", skill)
        self.assertIn("Prefer tests and small changes.", skill)
        self.assertEqual("Example license\n", files[Path("naiomi-backend-service/LICENSE")])

    def test_links_remain_portable_and_examples_are_unchanged(self) -> None:
        body = portable_links(SKILL, "skills/backend/service.md")
        self.assertIn(SOURCE_URL + "skills/backend/other.md#purpose", body)
        self.assertIn(SOURCE_URL + "standards/skill-writing-standard.md", body)
        self.assertIn("[External](https://example.com)", body)
        self.assertIn("[Purpose](#purpose)", body)
        self.assertIn("[Example](other.md)", body)
        with self.assertRaises(ValueError):
            portable_links("[Escape](../../../outside.md)", "skills/backend/service.md")

    def test_names_are_valid_and_unambiguous(self) -> None:
        self.assertEqual("naiomi-backend-service", package_name("backend/service"))
        for name in ("bad/Name", "bad/--name", "a/" + "b" * 64):
            with self.subTest(name=name), self.assertRaises(ValueError):
                package_name(name)
        (self.root / "skills/back-end").mkdir()
        (self.root / "skills/back").mkdir()
        (self.root / "skills/back-end/service.md").write_text(SKILL, encoding="utf-8")
        (self.root / "skills/back/end-service.md").write_text(SKILL, encoding="utf-8")
        self.registry.write_text(render_registry(self.root), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            build_packages(self.root)

    def test_curated_pack_exports_only_ordered_members(self) -> None:
        (self.root / "skills/backend/second.md").write_text(SKILL, encoding="utf-8")
        self.registry.write_text(render_registry(self.root), encoding="utf-8")
        (self.root / "skills/packs.json").write_text(json.dumps({
            "schema_version": 1, "packs": [{
                "id": "backend-engineer", "title": "Backend", "description": "Build services.",
                "skill_ids": ["backend/second"],
            }],
        }), encoding="utf-8")
        self.assertEqual({
            Path("naiomi-backend-second/SKILL.md"), Path("naiomi-backend-second/LICENSE")
        }, set(build_packages(self.root, "backend-engineer")))
        self.assertEqual(4, len(build_packages(self.root)))
        with self.assertRaises(ValueError):
            build_packages(self.root, "missing")

    def test_repository_role_packs_export_exact_members(self) -> None:
        root = Path(__file__).resolve().parents[2]
        from scripts.generate_agent_skills import load_skill_packs
        packs = load_skill_packs(root)
        self.assertEqual({
            "software-architect", "backend-engineer", "ai-engineer",
            "quality-engineer", "platform-engineer", "security-engineer", "frontend-engineer", "data-engineer", "staff-engineer",
        }, set(packs))
        for pack in packs.values():
            with self.subTest(pack=pack.id):
                files = build_packages(root, pack.id)
                self.assertEqual({package_name(skill_id) for skill_id in pack.skill_ids},
                                 {path.parent.name for path in files})
                self.assertEqual(2 * len(pack.skill_ids), len(files))

    def test_stale_registry_is_rejected(self) -> None:
        self.source.write_text(SKILL.replace("Design reliable", "Build robust"), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "stale"):
            build_packages(self.root)

    def test_check_does_not_write_and_rejects_foreign_output(self) -> None:
        files = build_packages(self.root)
        output = self.root / "dist"
        with self.assertRaises(ValueError):
            check_output(output, files, check=True)
        self.assertFalse(output.exists())
        for relative, content in files.items():
            path = output / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        check_output(output, files, check=True)
        path = output / "naiomi-backend-service/SKILL.md"
        path.write_text("Manually authored skill", encoding="utf-8")
        with self.assertRaises(ValueError):
            check_output(output, files, check=True)
        with self.assertRaises(ValueError):
            check_output(output, files, check=False)
        self.assertEqual("Manually authored skill", path.read_text(encoding="utf-8"))
        (output / "unrelated.txt").write_text("keep", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Unexpected"):
            check_output(output, files, check=False)


if __name__ == "__main__":
    unittest.main()
