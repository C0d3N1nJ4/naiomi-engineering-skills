from __future__ import annotations

import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from naiomi_engineering_skills_mcp.config import Settings


class SettingsTests(unittest.TestCase):
    def test_accepts_valid_configured_root(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            for collection in ("skills", "templates", "checklists", "contexts"):
                (root / collection).mkdir()
            with patch.dict(
                os.environ, {"NAIOMI_SKILLS_ROOT": str(root)}, clear=True
            ):
                settings = Settings.load()
            self.assertEqual(root.resolve(), settings.repository_root)

    def test_rejects_configured_directory_without_collections(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            with patch.dict(
                os.environ,
                {"NAIOMI_SKILLS_ROOT": temporary_directory},
                clear=True,
            ):
                with self.assertRaisesRegex(RuntimeError, "must point"):
                    Settings.load()


if __name__ == "__main__":
    unittest.main()
