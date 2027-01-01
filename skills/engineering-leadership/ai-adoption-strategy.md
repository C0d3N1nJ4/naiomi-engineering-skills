# AI Adoption Strategy Skill

## Purpose

Plan responsible AI adoption for engineering workflows with use-case selection, baseline measurement, controlled pilots, enablement, value evaluation and staged scaling.

## When To Use This

- Designing an organization-wide AI-assisted development or agentic AI adoption pilot.
- Prioritizing AI use cases such as documentation alignment, test coverage analysis or developer assistance.
- Assessing AI adoption outcomes, costs, risks and rollout readiness.

## When Not To Use This

- A narrow model integration task needs implementation guidance rather than organizational adoption strategy.
- The organization has not authorized the proposed data or provider use.

## Core Principles

- Start with a measurable workflow problem, not AI usage targets.
- Preserve human responsibility for consequential engineering decisions.
- Scale only after evidence of quality, value and manageable risk.

## Recommended Practices

- Inventory candidate workflows and classify impact, data sensitivity, autonomy, dependencies and reversible failure modes.
- Choose a bounded pilot with an accountable owner, approved tools and a non-AI baseline.
- Define outcome measures such as cycle time, review effort, defect escapes, task success, cost and user satisfaction; monitor unintended effects.
- Provide training in verification, prompting, safe context handling and escalation; keep source changes reviewable.
- Evaluate representative tasks with deterministic checks and independent human review where needed.
- Scale in stages based on agreed criteria, monitoring, support and rollback; discontinue ineffective or unsafe use cases.

## Common Mistakes

- Counting generated lines or prompts as productivity exaggerates value.
- Assuming pilot participants represent every team biases conclusions.
- Using sensitive source material without explicit authorization creates avoidable risk.

## Anti-Patterns

- Requiring all teams to adopt a model without a valid workflow or evaluation.
- Automating privileged changes without bounded permissions or review.

## Example Implementation Guidance

Example: pilot an assistant that identifies missing test coverage in selected repositories. Compare its findings against a reviewed baseline and measure actionable suggestions, false positives, engineer review time and cost. Keep changes in reviewed pull requests. Expand only if quality and security criteria are met and teams agree the workflow is valuable.

## Example Prompts For AI Assistants

- Design a staged AI adoption pilot with candidate use cases, baseline, evaluation rubrics, approved data policy, training, cost and scale/stop criteria.
- Assess this AI adoption initiative for measurable benefit, risk, human oversight and unintended workflow impacts.

## Review Checklist

- [ ] Workflow and baseline are defined.
- [ ] Data/provider approval and human oversight are explicit.
- [ ] Pilot includes quality, cost and outcome evaluation.
- [ ] Scale and stop criteria are agreed.

## Related Skills

- [AI Governance](ai-governance.md)
- [Evaluation](../ai-engineering/evaluation.md)
- [Developer Experience](developer-experience.md)

## References

- [DORA AI research and capabilities model](https://dora.dev/ai/)
