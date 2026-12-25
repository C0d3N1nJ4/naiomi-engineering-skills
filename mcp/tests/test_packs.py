from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from naiomi_engineering_skills_mcp.packs import load_skill_packs, select_skill_pack


class SkillPackTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        (self.root / "skills/architecture").mkdir(parents=True)
        for name in ("one", "two"):
            (self.root / f"skills/architecture/{name}.md").write_text("# Skill\n", encoding="utf-8")
        self.pack = {
            "id": "architect", "title": "Architect", "description": "Design systems.",
            "skill_ids": ["architecture/two", "architecture/one"],
        }

    def write_catalog(self, packs: list, version: int = 1) -> None:
        (self.root / "skills/packs.json").write_text(json.dumps({
            "schema_version": version, "packs": packs,
        }), encoding="utf-8")

    def test_pack_preserves_member_order(self) -> None:
        self.write_catalog([self.pack])
        pack = select_skill_pack(self.root, "architect")
        self.assertEqual(("architecture/two", "architecture/one"), pack.skill_ids)
        self.assertEqual(2, pack.metadata()["skill_count"])
        with self.assertRaisesRegex(ValueError, "Unknown"):
            select_skill_pack(self.root, "../architect")

    def test_invalid_definitions_fail_closed(self) -> None:
        for entry in (
            {**self.pack, "skill_ids": []},
            {**self.pack, "skill_ids": ["architecture/one", "architecture/one"]},
            {**self.pack, "skill_ids": ["architecture/missing"]},
            {**self.pack, "skill_ids": ["../architecture/one"]},
            {**self.pack, "skill_ids": [123]},
            {**self.pack, "id": "bad/id"},
            {**self.pack, "description": ""},
        ):
            with self.subTest(entry=entry):
                self.write_catalog([entry])
                with self.assertRaises(ValueError):
                    load_skill_packs(self.root)
        self.write_catalog([self.pack, self.pack])
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            load_skill_packs(self.root)
        self.write_catalog([self.pack], version=2)
        with self.assertRaisesRegex(ValueError, "schema"):
            load_skill_packs(self.root)

    def test_outside_symlink_is_rejected(self) -> None:
        outside = self.root / "outside.md"
        outside.write_text("Secret", encoding="utf-8")
        link = self.root / "skills/architecture/link.md"
        try:
            link.symlink_to(outside)
        except (OSError, NotImplementedError):
            self.skipTest("Symlinks not available")
        self.write_catalog([{**self.pack, "skill_ids": ["architecture/link"]}])
        with self.assertRaisesRegex(ValueError, "unsafe"):
            load_skill_packs(self.root)


if __name__ == "__main__":
    unittest.main()
