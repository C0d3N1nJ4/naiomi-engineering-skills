from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from naiomi_engineering_skills_mcp.config import Settings
from naiomi_engineering_skills_mcp.loaders import (
    UnsafePathError,
    extract_summary,
    extract_title,
    iter_documents,
    load_document,
)


class LoaderTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)
        for directory in ("skills", "templates", "checklists", "playbooks", "contexts"):
            (self.root / directory).mkdir()
        (self.root / "skills" / "security").mkdir()
        (self.root / "skills" / "security" / "safe.md").write_text(
            "# Safe Skill\n\n## Purpose\n\nProtect important boundaries.\n",
            encoding="utf-8",
        )
        (self.root / "skills" / "security" / "ignored.txt").write_text(
            "not Markdown", encoding="utf-8"
        )
        self.settings = Settings(self.root)

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    def test_loads_title_summary_and_metadata(self) -> None:
        document = load_document(self.settings, "skills", "security/safe.md")
        self.assertEqual("Safe Skill", document.title)
        self.assertEqual("Protect important boundaries.", document.summary)
        self.assertEqual("security", document.category)

    def test_indexes_only_markdown(self) -> None:
        documents = iter_documents(self.settings, "skills")
        self.assertEqual(["skills/security/safe.md"], [item.path for item in documents])

    def test_rejects_path_traversal_and_non_markdown(self) -> None:
        for path in ("../outside.md", "/tmp/outside.md", "security/ignored.txt"):
            with self.subTest(path=path), self.assertRaises(UnsafePathError):
                load_document(self.settings, "skills", path)

    def test_extractors_have_safe_fallbacks(self) -> None:
        self.assertEqual("My Document", extract_title("No heading", "my-document"))
        self.assertEqual("A useful summary.", extract_summary("# Title\n\nA useful summary."))


if __name__ == "__main__":
    unittest.main()

