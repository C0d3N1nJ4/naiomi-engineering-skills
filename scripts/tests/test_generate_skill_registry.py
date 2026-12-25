from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.generate_skill_registry import build_registry, extract_metadata, render_registry

SKILL = """# Example Skill

## Purpose

Design reliable services.

## When To Use This

- Building a service.
- Reviewing a change.

## When Not To Use This

Use a simpler guide for trivial changes.

## Core Principles

```
## Purpose
# Not a title
```
"""


class SkillRegistryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        (self.root / "skills").mkdir()

    def write_skill(self, path: str, text: str = SKILL) -> None:
        destination = self.root / "skills" / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(text, encoding="utf-8")

    def test_metadata_preserves_markdown_and_ignores_fenced_headings(self) -> None:
        result = extract_metadata(SKILL, "skills/backend/example.md")
        self.assertEqual("Example Skill", result["title"])
        self.assertEqual("Design reliable services.", result["description"])
        self.assertEqual("- Building a service.\n- Reviewing a change.", result["when_to_use"])
        self.assertEqual("Use a simpler guide for trivial changes.", result["when_not_to_use"])

    def test_registry_excludes_catalog_and_sorts_stable_ids(self) -> None:
        self.write_skill("README.md", "# Skills catalog\n")
        self.write_skill("zeta/second.md")
        self.write_skill("alpha/first.md")
        result = build_registry(self.root)
        self.assertEqual(1, result["schema_version"])
        self.assertEqual(["alpha/first", "zeta/second"], [s["id"] for s in result["skills"]])
        self.assertEqual("skills/alpha/first.md", result["skills"][0]["path"])
        self.assertEqual("alpha", result["skills"][0]["category"])
        self.assertEqual(result, json.loads(render_registry(self.root)))
        self.assertEqual(render_registry(self.root), render_registry(self.root))

    def test_rejects_missing_empty_or_duplicate_metadata(self) -> None:
        for text in (
            SKILL.replace("## Purpose", "## Other"),
            SKILL.replace("Design reliable services.", ""),
            SKILL.replace("## Core Principles", "## Purpose"),
            SKILL.replace("# Example Skill", "Example Skill"),
        ):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    extract_metadata(text, "skills/example.md")

    def test_rejects_misplaced_skill_and_empty_registry(self) -> None:
        with self.assertRaises(ValueError):
            build_registry(self.root)
        self.write_skill("unclassified.md")
        with self.assertRaises(ValueError):
            build_registry(self.root)

    def test_check_detects_stale_registry_and_does_not_modify_it(self) -> None:
        self.write_skill("backend/service.md")
        script = Path(__file__).resolve().parents[1] / "generate_skill_registry.py"
        command = [sys.executable, str(script), "--root", str(self.root)]
        self.assertEqual(1, subprocess.run(command + ["--check"], capture_output=True).returncode)
        self.assertEqual(0, subprocess.run(command, capture_output=True).returncode)
        self.assertEqual(0, subprocess.run(command + ["--check"], capture_output=True).returncode)
        registry = self.root / "skills" / "registry.json"
        previous = registry.read_text(encoding="utf-8")
        self.write_skill("backend/service.md", SKILL.replace("Design reliable", "Build robust"))
        self.assertEqual(1, subprocess.run(command + ["--check"], capture_output=True).returncode)
        self.assertEqual(previous, registry.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
