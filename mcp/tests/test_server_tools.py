from __future__ import annotations

import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from naiomi_engineering_skills_mcp.server import (
    get_checklist,
    get_context,
    get_skill_pack,
    list_skill_packs,
    get_skill,
    get_spec_guidance,
    list_categories,
    list_documents,
    search_skills,
    recommend_skills,
)


class ServerToolTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)
        for directory in ("skills", "templates", "checklists", "playbooks", "contexts"):
            (self.root / directory).mkdir()
        (self.root / "skills" / "spec-kit").mkdir()
        (self.root / "skills" / "security").mkdir()
        (self.root / "skills" / "security" / "auth.md").write_text(
            "# Authentication Skill\n\n## Purpose\n\nAuthenticate callers safely.\n",
            encoding="utf-8",
        )
        (self.root / "skills" / "spec-kit" / "testing.md").write_text(
            "# Testing Guidance\n\n## Purpose\n\nPlan requirement-based tests.\n",
            encoding="utf-8",
        )
        (self.root / "checklists" / "review.md").write_text(
            "# Review Checklist\n\n- [ ] Tests pass.\n", encoding="utf-8"
        )
        (self.root / "contexts" / "spring-boot-api.md").write_text(
            "# Spring Boot API\n\n## Purpose\n\nDesign a reliable HTTP API.\n\n"
            "## Useful Skills To Consult\n\n- [Authentication](../skills/security/auth.md)\n",
            encoding="utf-8",
        )
        (self.root / "skills" / "packs.json").write_text(json.dumps({
            "schema_version": 1,
            "packs": [{
                "id": "security-engineer",
                "title": "Security Engineer",
                "description": "Review security.",
                "skill_ids": ["security/auth", "spec-kit/testing"],
            }],
        }), encoding="utf-8")
        self.environment = patch.dict(
            os.environ, {"NAIOMI_SKILLS_ROOT": str(self.root)}, clear=False
        )
        self.environment.start()

    def tearDown(self) -> None:
        self.environment.stop()
        self.temporary_directory.cleanup()

    def test_search_and_get_skill(self) -> None:
        result = search_skills("authenticate")
        self.assertTrue(result["ok"])
        self.assertEqual("skills/security/auth.md", result["results"][0]["path"])

        loaded = get_skill("skills/security/auth.md")
        self.assertTrue(loaded["ok"])
        self.assertEqual("Authentication Skill", loaded["document"]["title"])

    def test_lists_categories_and_filtered_documents(self) -> None:
        categories = list_categories()
        self.assertEqual({"security": 1, "spec-kit": 1}, categories["skill_categories"])

        documents = list_documents(collection="skills", category="security")
        self.assertEqual(1, documents["count"])
        self.assertEqual("skills/security/auth.md", documents["documents"][0]["path"])

    def test_gets_checklist_and_spec_guidance(self) -> None:
        checklist = get_checklist("review.md")
        self.assertTrue(checklist["ok"])

        guidance = get_spec_guidance("testing.md")
        self.assertTrue(guidance["ok"])
        self.assertEqual("Testing Guidance", guidance["document"]["title"])

    def test_discovers_and_loads_project_context(self) -> None:
        documents = list_documents(collection="contexts")
        self.assertTrue(documents["ok"])
        self.assertEqual(1, documents["count"])
        path = documents["documents"][0]["path"]
        self.assertEqual("contexts/spring-boot-api.md", path)

        for requested_path in (path, "spring-boot-api.md"):
            with self.subTest(path=requested_path):
                loaded = get_context(requested_path)
                self.assertTrue(loaded["ok"])
                self.assertEqual("Spring Boot API", loaded["document"]["title"])
                self.assertIn("Design a reliable HTTP API.", loaded["document"]["content"])

    def test_context_rejects_unsafe_and_missing_paths(self) -> None:
        for path in (
            "../skills/security/auth.md",
            "contexts/../skills/security/auth.md",
            "skills/security/auth.md",
            "missing.md",
            "spring-boot-api.json",
            str(self.root / "contexts" / "spring-boot-api.md"),
        ):
            with self.subTest(path=path):
                result = get_context(path)
                self.assertFalse(result["ok"])
                self.assertNotIn(str(self.root), result["error"])

    def test_skill_pack_discovery_and_retrieval(self) -> None:
        result = list_skill_packs()
        self.assertTrue(result["ok"])
        self.assertEqual(1, result["count"])
        self.assertEqual(2, result["packs"][0]["skill_count"])
        pack = get_skill_pack("security-engineer")["pack"]
        self.assertEqual(["security/auth", "spec-kit/testing"], [s["id"] for s in pack["skills"]])
        self.assertTrue(get_skill(pack["skills"][0]["path"])["ok"])
        self.assertNotIn("content", pack["skills"][0])
        self.assertFalse(get_skill_pack("../security")["ok"])

    def test_recommendation_tool_uses_scope_and_context(self) -> None:
        result = recommend_skills(
            "Authenticate callers", context_path="contexts/spring-boot-api.md",
            pack_id="security-engineer", limit=1,
        )
        self.assertTrue(result["ok"])
        self.assertEqual("metadata-weighted-keyword-v2", result["strategy"])
        self.assertEqual(1, result["count"])
        recommendation = result["results"][0]
        self.assertEqual("skills/security/auth.md", recommendation["path"])
        self.assertTrue(recommendation["context_linked"])
        self.assertNotIn("content", recommendation)
        self.assertTrue(get_skill(recommendation["path"])["ok"])

    def test_recommendation_tool_rejects_invalid_inputs(self) -> None:
        for arguments in (
            {"task": ""},
            {"task": "authentication", "limit": 0},
            {"task": "authentication", "context_path": "../skills/security/auth.md"},
            {"task": "authentication", "context_path": "missing.md"},
            {"task": "authentication", "pack_id": "missing"},
        ):
            with self.subTest(arguments=arguments):
                self.assertFalse(recommend_skills(**arguments)["ok"])
        self.assertEqual([], recommend_skills("asteroid mineralogy")["results"])

    def test_returns_clean_errors(self) -> None:
        traversal = get_skill("../outside.md")
        self.assertFalse(traversal["ok"])
        self.assertNotIn(str(self.root), traversal["error"])

        unknown_collection = list_documents(collection="unknown")
        self.assertFalse(unknown_collection["ok"])


if __name__ == "__main__":
    unittest.main()

