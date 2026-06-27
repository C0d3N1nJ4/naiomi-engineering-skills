from __future__ import annotations

import unittest

from naiomi_engineering_skills_mcp.models import Document
from naiomi_engineering_skills_mcp.search import keyword_search, tokenize


def document(path: str, title: str, summary: str, content: str) -> Document:
    return Document(
        path=path,
        collection="skills",
        category="testing",
        title=title,
        summary=summary,
        content=content,
    )


class KeywordSearchTests(unittest.TestCase):
    def setUp(self) -> None:
        self.documents = [
            document(
                "skills/testing/security.md",
                "API Security",
                "Secure API boundaries.",
                "# API Security\n\n## Authorization\n\nValidate every request.",
            ),
            document(
                "skills/testing/design.md",
                "API Design",
                "Design stable contracts.",
                "# API Design\n\nSecurity is reviewed at the boundary.",
            ),
        ]

    def test_title_matches_rank_above_body_only_matches(self) -> None:
        results = keyword_search(self.documents, "security", limit=10)
        self.assertEqual(
            ["skills/testing/security.md", "skills/testing/design.md"],
            [result.path for result in results],
        )
        self.assertGreater(results[0].score, results[1].score)

    def test_results_are_limited_and_non_matches_are_omitted(self) -> None:
        results = keyword_search(self.documents, "api", limit=1)
        self.assertEqual(1, len(results))
        self.assertEqual([], keyword_search(self.documents, "unrelated", limit=10))

    def test_query_and_limit_are_validated(self) -> None:
        with self.assertRaisesRegex(ValueError, "at least one keyword"):
            keyword_search(self.documents, "!!!", limit=10)
        with self.assertRaisesRegex(ValueError, "at least 1"):
            keyword_search(self.documents, "api", limit=0)

    def test_tokenization_is_case_insensitive_and_deduplicated(self) -> None:
        self.assertEqual(["java", "api"], tokenize("Java API java"))


if __name__ == "__main__":
    unittest.main()

