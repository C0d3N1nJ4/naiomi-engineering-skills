#!/usr/bin/env python3
"""Evaluate task-based skill retrieval using versioned curated relevance-labelled scenarios."""

from __future__ import annotations

import argparse
import json
import math
import statistics
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "mcp" / "src"))
from naiomi_engineering_skills_mcp.config import Settings
from naiomi_engineering_skills_mcp.loaders import DocumentNotFoundError, iter_documents
from naiomi_engineering_skills_mcp.packs import select_skill_pack
from naiomi_engineering_skills_mcp.recommendations import STRATEGY, recommend_for_task

GATED_METRICS = {
    "hit_rate_at_k", "recall_at_k", "mrr_at_k", "ndcg_at_k", "abstention_rate"
}


def load_dataset(path: Path, settings: Settings) -> dict[str, Any]:
    """Reject malformed labels, unknown skill IDs and incompatible pack scopes."""
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or type(data.get("schema_version")) is not int or data["schema_version"] != 1:
        raise ValueError("Unsupported evaluation dataset schema.")
    dataset_id = data.get("dataset_id")
    k = data.get("k")
    thresholds = data.get("thresholds")
    cases = data.get("cases")
    if not isinstance(dataset_id, str) or not dataset_id.strip():
        raise ValueError("Dataset ID is required.")
    if type(k) is not int or not 1 <= k <= settings.max_results:
        raise ValueError("Dataset k must be an integer within the supported result limit.")
    if not isinstance(thresholds, dict) or set(thresholds) != GATED_METRICS or any(
        type(value) not in (int, float) or not math.isfinite(value) or not 0 <= value <= 1
        for value in thresholds.values()
    ):
        raise ValueError("Dataset thresholds must specify every gated metric in [0, 1].")
    if not isinstance(cases, list) or not cases:
        raise ValueError("Dataset must include evaluation cases.")

    known = {
        doc.path.removeprefix("skills/").removesuffix(".md")
        for doc in iter_documents(settings, "skills")
        if doc.path != "skills/README.md"
    }
    ids: set[str] = set()
    positives = 0
    for case in cases:
        if not isinstance(case, dict):
            raise ValueError("Invalid dataset case.")
        case_id, task, expected = case.get("id"), case.get("task"), case.get("expected_skill_ids")
        if not isinstance(case_id, str) or not case_id.strip() or case_id in ids:
            raise ValueError("Case IDs must be unique non-empty strings.")
        ids.add(case_id)
        if not isinstance(task, str) or not task.strip() or len(task) > 4000:
            raise ValueError(f"{case_id}: invalid task.")
        if not isinstance(expected, list) or any(
            not isinstance(skill_id, str) or skill_id not in known for skill_id in expected
        ):
            raise ValueError(f"{case_id}: expected skills must be canonical known IDs.")
        if len(set(expected)) != len(expected):
            raise ValueError(f"{case_id}: duplicate expected skill IDs.")
        for key in ("context_path", "pack_id"):
            value = case.get(key)
            if value is not None and (not isinstance(value, str) or not value.strip()):
                raise ValueError(f"{case_id}: invalid {key}.")
        if case.get("pack_id") is not None:
            pack = select_skill_pack(settings.repository_root, case["pack_id"])
            if not set(expected).issubset(pack.skill_ids):
                raise ValueError(f"{case_id}: expected skill is outside the selected pack.")
        positives += bool(expected)
    if positives == 0 or positives == len(cases):
        raise ValueError("Dataset must contain both relevant and no-match cases.")
    return data


def score_case(expected: list[str], ranked: list[str], k: int) -> dict[str, Any]:
    """Binary-labelled retrieval metrics; missing result slots count against precision."""
    if k < 1:
        raise ValueError("k must be positive.")
    ranked = ranked[:k]
    if len(set(ranked)) != len(ranked):
        raise ValueError("Ranked results contain duplicate skill IDs.")
    if not expected:
        return {"abstained": not ranked}
    relevant = set(expected)
    hits = [index for index, skill_id in enumerate(ranked, 1) if skill_id in relevant]
    ideal = sum(1 / math.log2(index + 1) for index in range(1, min(k, len(relevant)) + 1))
    return {
        "hit": bool(hits),
        "precision_at_k": len(hits) / k,
        "recall_at_k": len(hits) / len(relevant),
        "reciprocal_rank_at_k": 1 / hits[0] if hits else 0.0,
        "ndcg_at_k": sum(1 / math.log2(index + 1) for index in hits) / ideal,
        "first_relevant_rank": hits[0] if hits else None,
    }


def evaluate(dataset: dict[str, Any], settings: Settings) -> dict[str, Any]:
    """Run the actual MCP recommendation service, not a separate test ranker."""
    k = dataset["k"]
    positives: list[dict[str, Any]] = []
    negatives: list[dict[str, Any]] = []
    details: list[dict[str, Any]] = []
    for case in dataset["cases"]:
        expected = case["expected_skill_ids"]
        response = recommend_for_task(
            settings, case["task"], context_path=case.get("context_path"),
            pack_id=case.get("pack_id"), limit=k,
        )
        ranked = [result["id"] for result in response["results"]]
        metrics = score_case(expected, ranked, k)
        (positives if expected else negatives).append(metrics)
        details.append({
            **case,
            "ranked_skill_ids": ranked,
            "missed_expected_skill_ids": [skill_id for skill_id in expected if skill_id not in ranked],
            "metrics": metrics,
        })

    aggregate = {
        "hit_rate_at_k": statistics.mean(row["hit"] for row in positives),
        "precision_at_k": statistics.mean(row["precision_at_k"] for row in positives),
        "recall_at_k": statistics.mean(row["recall_at_k"] for row in positives),
        "mrr_at_k": statistics.mean(row["reciprocal_rank_at_k"] for row in positives),
        "ndcg_at_k": statistics.mean(row["ndcg_at_k"] for row in positives),
        "abstention_rate": statistics.mean(row["abstained"] for row in negatives),
    }
    gates = {
        metric: {"minimum": minimum, "passed": aggregate[metric] >= minimum}
        for metric, minimum in dataset["thresholds"].items()
    }
    return {
        "dataset_id": dataset["dataset_id"], "dataset_schema_version": dataset["schema_version"],
        "strategy": STRATEGY, "k": k, "positive_cases": len(positives),
        "no_match_cases": len(negatives), "metrics": aggregate, "gates": gates,
        "passed": all(gate["passed"] for gate in gates.values()), "cases": details,
    }


def render_markdown(report: dict[str, Any]) -> str:
    status = "PASS" if report["passed"] else "FAIL"
    lines = [
        f"# Skill discovery evaluation — {status}", "",
        f"Dataset: {report['dataset_id']} | Strategy: {report['strategy']} | k: {report['k']}",
        f"Positive cases: {report['positive_cases']} | No-match cases: {report['no_match_cases']}", "",
        "| Metric | Score | Minimum | Gate |", "| --- | ---: | ---: | --- |",
    ]
    for name, value in report["metrics"].items():
        gate = report["gates"].get(name)
        minimum = f"{gate['minimum']:.2%}" if gate else "—"
        result = ("PASS" if gate["passed"] else "FAIL") if gate else "Informational"
        lines.append(f"| {name} | {value:.2%} | {minimum} | {result} |")
    lines.extend(["", "## Case results", "",
                  "| Case | First relevant rank | Recall | Missed labels |",
                  "| --- | ---: | ---: | --- |"])
    for case in report["cases"]:
        metrics = case["metrics"]
        if case["expected_skill_ids"]:
            rank = metrics["first_relevant_rank"] or "—"
            recall = f"{metrics['recall_at_k']:.2%}"
            missed = ", ".join(case["missed_expected_skill_ids"]) or "—"
        else:
            rank = "Abstained" if metrics["abstained"] else "Unexpected results"
            recall = "—"
            missed = ", ".join(case["ranked_skill_ids"]) or "—"
        lines.append(f"| {case['id']} | {rank} | {recall} | {missed} |")
    lines.extend(["", "Metrics use curated binary relevance labels, not exhaustive relevance judgments.", ""])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=REPO_ROOT)
    parser.add_argument("--dataset", type=Path, default=Path("evaluations/datasets/skill-discovery-v1.json"))
    parser.add_argument("--json-output", type=Path, default=Path("dist/evaluations/skill-discovery.json"))
    parser.add_argument("--markdown-output", type=Path, default=Path("dist/evaluations/skill-discovery.md"))
    args = parser.parse_args()
    root = args.root.resolve()

    def relative(path: Path) -> Path:
        return path if path.is_absolute() else root / path

    try:
        settings = Settings(repository_root=root)
        dataset = load_dataset(relative(args.dataset), settings)
        report = evaluate(dataset, settings)
        markdown = render_markdown(report)
        for path, content in (
            (relative(args.json_output), json.dumps(report, ensure_ascii=False, indent=2) + "\n"),
            (relative(args.markdown_output), markdown),
        ):
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        print(markdown)
        return 0 if report["passed"] else 1
    except (DocumentNotFoundError, OSError, UnicodeError, ValueError) as exc:
        print(f"Skill discovery evaluation failed: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
