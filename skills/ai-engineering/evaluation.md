# AI Evaluation Skill

## Purpose

Help humans and AI assistants measure AI application quality, safety, cost, and reliability before and after release.

## When To Use This

Use this skill for baselines, model/prompt/retrieval changes, release gates, experiments, and production monitoring.

## When Not To Use This

Do not reduce open-ended quality to one synthetic score or use model judges without calibration.

## Core Principles

- Evaluate the end-to-end user task and the components that explain failures.
- Datasets must represent real distributions and high-risk edge cases.
- Automated metrics require periodic human calibration.

## Recommended Practices

- Define dimensions, rubrics, thresholds, and segment-level acceptance criteria.
- Maintain versioned development, regression, and holdout sets.
- Combine deterministic assertions, human review, task metrics, and calibrated model judges.
- Track latency, cost, abstention, safety, and variance across repeated runs.
- Feed production failures back into curated regression cases.

## Common Mistakes

- Optimizing on the test set.
- Reporting only averages and hiding weak segments.
- Changing model, prompt, tools, and data simultaneously.

## Anti-Patterns

- “Looks good to me” release approval.
- Judge prompts with no agreement study.
- Benchmarks containing production secrets or personal data.

## Example Implementation Guidance

For grounded QA, score retrieval recall, citation support, answer correctness, abstention, latency, and cost. Require human review of disagreements and high-risk failures before release.

## Example Prompts For AI Assistants

```md
Use the AI Evaluation Skill to design a release evaluation for this application. Include datasets, rubrics, baselines, segments, safety cases, thresholds, and production feedback.
```

## Review Checklist

- [ ] Metrics map to user and risk outcomes.
- [ ] Data is representative, versioned, and protected.
- [ ] Judges are calibrated against humans.
- [ ] Release thresholds and regression ownership are explicit.

## Related Skills

- [LLMOps Skill](llmops.md)
- [Guardrails Skill](guardrails.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)

