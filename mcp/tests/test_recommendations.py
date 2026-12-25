from __future__ import annotations

import unittest
from pathlib import Path

from naiomi_engineering_skills_mcp.config import Settings
from naiomi_engineering_skills_mcp.loaders import iter_documents, load_document
from naiomi_engineering_skills_mcp.models import Document
from naiomi_engineering_skills_mcp.recommendations import recommend


def skill(name: str, title: str, purpose: str, use: str, avoid: str = "", body: str = "") -> Document:
    return Document(
        path=f"skills/test/{name}.md", collection="skills", category="test",
        title=title, summary=purpose,
        content=(
            f"# {title}\n\n## Purpose\n\n{purpose}\n\n## When To Use This\n\n{use}"
            f"\n\n## When Not To Use This\n\n{avoid}\n\n## Recommended Practices\n\n{body}"
        ),
    )


class RecommendationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.auth = skill("auth", "Authentication", "Authenticate callers.", "Verify identity.")
        self.api = skill("api", "API Design", "Define HTTP contracts.", "Design endpoints.", body="Review authentication.")
        self.context = Document(
            path="contexts/demo.md", collection="contexts", category="contexts",
            title="Demo", summary="Demo context.",
            content="# Demo\n\n## Useful Skills To Consult\n\n- [API](../skills/test/api.md)\n",
        )

    def test_title_and_purpose_outweigh_body_match_and_explain_score(self) -> None:
        results = recommend([self.api, self.auth], "Authenticate", context=self.context)
        self.assertEqual([self.auth.path, self.api.path], [r["path"] for r in results])
        self.assertEqual(["authentication"], results[0]["matched_terms"]["title"])
        self.assertTrue(results[1]["context_linked"])
        self.assertGreater(results[1]["context_boost"], 0)

    def test_context_is_bounded_and_never_introduces_unmatched_skills(self) -> None:
        results = recommend([self.api, self.auth], "identity", context=self.context)
        self.assertEqual([self.auth.path], [r["path"] for r in results])
        self.assertEqual([], recommend([self.api, self.auth], "astronomy", context=self.context))

    def test_scope_and_negative_guidance_are_not_positive_evidence(self) -> None:
        negative = skill("negative", "Other", "Define models.", "Map entities.", "Do not use for authentication.")
        result = recommend([negative, self.auth], "authentication")
        self.assertEqual([self.auth.path], [r["path"] for r in result])
        boundary = skill("boundary", "API", "HTTP contracts.", "Create endpoints.", "Not for batch jobs.")
        self.assertEqual("Not for batch jobs.", recommend([boundary], "api")[0]["when_not_to_use"])

    def test_exact_tokens_stopwords_and_deterministic_order(self) -> None:
        rest = skill("rest", "REST", "REST endpoints.", "Build APIs.")
        forest = skill("forest", "Forest", "Forest metrics.", "Review forestry.")
        self.assertEqual([rest.path], [r["path"] for r in recommend([forest, rest], "REST")])
        self.assertEqual(
            recommend([self.api, self.auth], "API authentication"),
            recommend([self.auth, self.api], "API authentication"),
        )
        self.assertEqual(1, len(recommend([self.api, self.auth], "API authentication", limit=1)))
        for task in ("!!!", "please help me", "a" * 4001):
            with self.subTest(task=task[:30]), self.assertRaises(ValueError):
                recommend([self.auth], task)
        with self.assertRaises(ValueError):
            recommend([self.auth], "identity", limit=0)

    def test_multiword_request_requires_corroborating_evidence_or_title(self) -> None:
        frontend = skill("ui", "SvelteKit", "Design web rendering.", "Debug SSR hydration.")
        baking = "Sourdough ciabatta hydration yeast"
        self.assertEqual([], recommend([frontend], baking))
        self.assertEqual([frontend.path], [r["path"] for r in recommend([frontend], "SSR hydration")])
        self.assertEqual([frontend.path], [r["path"] for r in recommend([frontend], "SvelteKit migration")])
        self.assertEqual([frontend.path], [r["path"] for r in recommend([frontend], "hydration")])

    def test_secondary_matches_remain_after_task_anchor(self) -> None:
        frontend = skill("ui", "SvelteKit", "Design web rendering.", "Debug SSR hydration.")
        rendering = skill("render", "Rendering", "Design rendering.", "Investigate hydration.")
        result = recommend([frontend, rendering], "SvelteKit SSR hydration")
        self.assertEqual({frontend.path, rendering.path}, {r["path"] for r in result})

    def test_repository_skill_discovery_smoke_cases(self) -> None:
        root = Path(__file__).resolve().parents[2]
        settings = Settings(repository_root=root)
        documents = iter_documents(settings, "skills")
        cases = [
            ("Idempotent payment API retries", "api-design/idempotency", None),
            ("Implement OAuth2 OIDC authentication", "security/oauth2-oidc", "spring-boot-api.md"),
            ("RAG retrieval and vector embeddings", "ai-engineering/rag-guidelines", None),
            ("Design hexagonal architecture with ports and adapters", "architecture/hexagonal-architecture", None),
            ("Test Spring Boot MVC controllers using integration tests", "spring-boot/testing-guidelines", "spring-boot-api.md"),
        ]
        for task, expected, context_path in cases:
            with self.subTest(task=task):
                context = load_document(settings, "contexts", context_path) if context_path else None
                results = recommend(documents, task, context=context, limit=3)
                self.assertIn(expected, [result["id"] for result in results])


if __name__ == "__main__":
    unittest.main()
