# Engineering Skill Evaluation

The current keyword strategy (v2) adds a task-level abstention gate: multi-keyword requests require a title match or two matched terms in at least one candidate. This is a conservative heuristic, not semantic intent recognition.

The evaluation framework measures whether the recommendation engine returns useful engineering skills for a task. It uses the same task/context/pack selection service as the MCP tool, without starting an MCP server or requiring an LLM.

## Run the benchmark

From the repository root:

```bash
python scripts/evaluate_skill_discovery.py
```

The runner writes:

- `dist/evaluations/skill-discovery.json`: machine-readable aggregate metrics, thresholds, ranked skill IDs and per-case misses.
- `dist/evaluations/skill-discovery.md`: readable scorecard with per-case results.

Both reports are ignored by Git. CI executes the benchmark, fails on regression thresholds and publishes the Markdown scorecard in the workflow summary. A failed gate returns exit code 1 and preserves the reports; invalid datasets or evaluation errors return exit code 2.

## Dataset

The [version 1 benchmark](datasets/skill-discovery-v1.json) contains 24 engineering scenarios and four clearly unrelated tasks. Each scenario identifies the requirement, expected canonical skill IDs and optional project context or role pack. Empty expected IDs indicate a no-match request. These are curated, binary relevance labels, not exhaustive assessments of every potentially relevant skill.

Example case:

```json
{
  "id": "payment-idempotency",
  "task": "Implement idempotency for retried payment API requests and prevent duplicate side effects",
  "expected_skill_ids": ["api-design/idempotency", "api-design/error-response-design"],
  "context_path": "contexts/spring-boot-api.md",
  "pack_id": "backend-engineer"
}
```

The [testing and distributed systems benchmark](datasets/testing-distributed-systems-v1.json) adds eight focused domain scenarios and two unrelated tasks. All versioned datasets run in CI with separate scorecards. This targeted dataset tests new skill discoverability, not independent holdout performance.

```bash
python scripts/evaluate_skill_discovery.py --dataset evaluations/datasets/testing-distributed-systems-v1.json --json-output dist/evaluations/testing-distributed-systems.json --markdown-output dist/evaluations/testing-distributed-systems.md
```

The [platform engineering benchmark](datasets/platform-engineering-v1.json) covers the eight platform skills and two unrelated tasks scoped as appropriate. It is a targeted discovery benchmark, not an independent holdout.

```bash
python scripts/evaluate_skill_discovery.py --dataset evaluations/datasets/platform-engineering-v1.json --json-output dist/evaluations/platform-engineering.json --markdown-output dist/evaluations/platform-engineering.md
```

The [language and frontend benchmark](datasets/language-frontend-v1.json) covers four language guides, four frontend guides, and two unrelated tasks. It measures focused discovery without assessing implementation correctness or serving as an independent holdout.

```bash
python scripts/evaluate_skill_discovery.py --dataset evaluations/datasets/language-frontend-v1.json --json-output dist/evaluations/language-frontend.json --markdown-output dist/evaluations/language-frontend.md
```

The [data engineering benchmark](datasets/data-engineering-v1.json) covers eight data skills and two unrelated tasks. It is a targeted discovery benchmark, not an independent holdout.

```bash
python scripts/evaluate_skill_discovery.py --dataset evaluations/datasets/data-engineering-v1.json --json-output dist/evaluations/data-engineering.json --markdown-output dist/evaluations/data-engineering.md
```

The [engineering leadership benchmark](datasets/engineering-leadership-v1.json) covers eight staff-level skills and two unrelated tasks. It is a targeted discovery benchmark, not an independent holdout.

```bash
python scripts/evaluate_skill_discovery.py --dataset evaluations/datasets/engineering-leadership-v1.json --json-output dist/evaluations/engineering-leadership.json --markdown-output dist/evaluations/engineering-leadership.md
```

Supply a different benchmark using `--dataset path/to/dataset.json`. Use `--json-output` and `--markdown-output` to choose output paths. The evaluator rejects unknown or duplicate labels, duplicate case IDs, out-of-pack labels and invalid thresholds.

## Metrics

All positive-case metrics are macro averages, so each labelled engineering scenario receives equal weight. The default cutoff is five results.

| Metric | Interpretation |
| --- | --- |
| Hit rate@k | Fraction of positive cases with at least one labelled skill in the top k |
| Precision@k | Fraction of the k result slots occupied by labelled skills; missing slots count as non-relevant |
| Recall@k | Fraction of expected skills retrieved within k |
| MRR@k | Mean reciprocal rank of the first labelled skill, or zero when absent |
| nDCG@k | Binary discounted gain normalized by the ideal ranking, rewarding labelled skills near the top |
| Abstention rate | Fraction of no-match scenarios with no returned skill |

Precision is informational because the dataset does not label all acceptable alternatives. Other metrics have minimum gates in the versioned dataset. Thresholds for v1 were set below the measured initial positive-case baseline (while requiring all four no-match cases to abstain), giving a bounded regression allowance without requiring an exact ranking.

## Maintain the benchmark

- Curate cases across engineering domains and include contextual, scoped, ambiguous and no-match cases.
- Label expected skills by stable registry IDs after reviewing their scope, rather than automatically treating current output as ground truth.
- Keep existing cases and their labels stable; revise inaccurate labels transparently and version material benchmark changes.
- Review per-case misses and unlabelled results rather than interpreting the aggregate score as a universal quality guarantee.
- Compare retrieval strategies on the same benchmark before changing the default engine. Add an independent holdout benchmark before doing substantial ranking tuning.
- Do not lower gates solely to accept a ranking regression.

## Scope of this evaluation

This offline benchmark measures skill discovery, not whether an assistant follows a skill or produces correct code. It does not evaluate architecture correctness, instruction adherence, security outcomes, generated test coverage, tokens or cost. A future live-model evaluation should compare the same engineering tasks with and without selected skill context, using testable rubrics and reproducible execution. Only use approved model providers and non-sensitive data.
