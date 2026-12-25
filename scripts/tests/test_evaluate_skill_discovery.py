from __future__ import annotations

import json
import math
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.evaluate_skill_discovery import GATED_METRICS, evaluate, load_dataset, render_markdown, score_case
from naiomi_engineering_skills_mcp.config import Settings


class MetricTests(unittest.TestCase):
    def test_binary_metrics_are_rank_sensitive(self) -> None:
        result = score_case(["a", "b"], ["other", "a", "b"], 3)
        self.assertTrue(result["hit"])
        self.assertAlmostEqual(2 / 3, result["precision_at_k"])
        self.assertEqual(1.0, result["recall_at_k"])
        self.assertEqual(0.5, result["reciprocal_rank_at_k"])
        self.assertAlmostEqual(
            (1 / math.log2(3) + 1 / math.log2(4)) / (1 + 1 / math.log2(3)),
            result["ndcg_at_k"],
        )
        self.assertEqual(2, result["first_relevant_rank"])

    def test_short_results_and_no_match_cases(self) -> None:
        result = score_case(["a", "b"], ["a"], 5)
        self.assertEqual(0.2, result["precision_at_k"])
        self.assertEqual(0.5, result["recall_at_k"])
        self.assertEqual({"abstained": True}, score_case([], [], 5))
        self.assertEqual({"abstained": False}, score_case([], ["a"], 5))
        self.assertFalse(score_case(["a"], [], 5)["hit"])
        with self.assertRaises(ValueError):
            score_case(["a"], ["a", "a"], 5)


class EvaluationTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        (self.root / "skills/security").mkdir(parents=True)
        (self.root / "skills/security/authentication.md").write_text(
            "# Authentication Skill\n\n## Purpose\n\nAuthenticate callers.\n"
            "\n## When To Use This\n\nVerify identity.\n", encoding="utf-8"
        )
        self.settings = Settings(repository_root=self.root)
        self.dataset = {
            "schema_version": 1, "dataset_id": "test-v1", "k": 3,
            "thresholds": {metric: 1.0 for metric in sorted(GATED_METRICS)},
            "cases": [
                {"id": "auth", "task": "authentication", "expected_skill_ids": ["security/authentication"]},
                {"id": "negative", "task": "nebula", "expected_skill_ids": []},
            ],
        }
        self.path = self.root / "dataset.json"

    def write_dataset(self, dataset: dict) -> None:
        self.path.write_text(json.dumps(dataset), encoding="utf-8")

    def test_report_is_reproducible_and_gates_are_independent(self) -> None:
        self.write_dataset(self.dataset)
        data = load_dataset(self.path, self.settings)
        report = evaluate(data, self.settings)
        self.assertTrue(report["passed"])
        self.assertEqual(report, evaluate(data, self.settings))
        self.assertEqual(1.0, report["metrics"]["hit_rate_at_k"])
        self.assertAlmostEqual(1 / 3, report["metrics"]["precision_at_k"])
        self.assertNotIn("precision_at_k", report["gates"])
        self.assertIn("PASS", render_markdown(report))

    def test_invalid_dataset_labels_and_thresholds_are_rejected(self) -> None:
        case = self.dataset["cases"][0]
        invalid = [
            {**self.dataset, "schema_version": 2},
            {**self.dataset, "k": 0},
            {**self.dataset, "thresholds": {"hit_rate_at_k": 1}},
            {**self.dataset, "cases": [case]},
            {**self.dataset, "cases": self.dataset["cases"] + [case]},
            {**self.dataset, "cases": [{**case, "expected_skill_ids": ["unknown/id"]}, self.dataset["cases"][1]]},
            {**self.dataset, "cases": [{**case, "expected_skill_ids": ["security/authentication"] * 2}, self.dataset["cases"][1]]},
        ]
        for data in invalid:
            with self.subTest(data=data):
                self.write_dataset(data)
                with self.assertRaises(ValueError):
                    load_dataset(self.path, self.settings)

    def test_failed_gate_returns_nonzero_and_preserves_reports(self) -> None:
        self.dataset["cases"][0]["task"] = "galaxies"
        self.write_dataset(self.dataset)
        script = Path(__file__).resolve().parents[1] / "evaluate_skill_discovery.py"
        command = [sys.executable, "-S", str(script), "--root", str(self.root), "--dataset", str(self.path)]
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(1, result.returncode, result.stderr)
        output = self.root / "dist/evaluations/skill-discovery.json"
        report = json.loads(output.read_text(encoding="utf-8"))
        self.assertFalse(report["passed"])
        self.assertFalse(report["gates"]["hit_rate_at_k"]["passed"])
        self.assertEqual(["security/authentication"], report["cases"][0]["missed_expected_skill_ids"])
        self.assertIn("FAIL", (output.parent / "skill-discovery.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
