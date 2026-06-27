# Agent Planning and Reflection Skill

## Purpose

Help humans and AI assistants use plans and bounded self-review to improve multi-step execution without creating wasteful loops.

## When To Use This

Use planning for tasks with dependencies, uncertain branches, multiple tools, or expensive mistakes; use reflection at meaningful checkpoints.

## When Not To Use This

Do not require elaborate plans for one-step actions or repeated reflection without new evidence.

## Core Principles

- Plans are revisable control artifacts, not proof of correctness.
- Reflection checks evidence and outcomes, not hidden reasoning quality.
- Progress must be grounded in observable state.

## Recommended Practices

- Define goal, constraints, milestones, dependencies, risks, and completion tests.
- Plan at the coarsest useful granularity and replan after material changes.
- Record assumptions and verify high-impact ones early.
- Reflect against outputs, tests, tool results, and policy.
- Cap retries and escalate when the same blocker repeats.

## Common Mistakes

- Planning every implementation detail before inspecting reality.
- Marking steps complete based on model narration.
- Using reflection to repeatedly rewrite an already acceptable answer.

## Anti-Patterns

- Infinite plan-act-reflect loops.
- Plans that hide irreversible actions.
- Self-critique used instead of external validation.

## Example Implementation Guidance

For a code migration, inspect the repository, define reversible milestones, run focused checks after each milestone, and replan only when evidence invalidates an assumption.

## Example Prompts For AI Assistants

```md
Use the Planning and Reflection Skill for this task. Produce a bounded plan with evidence-based completion checks, approval points, retry limits, and replanning triggers.
```

## Review Checklist

- [ ] Planning effort matches task complexity.
- [ ] Completion is tied to observable evidence.
- [ ] Assumptions, approvals, and replanning triggers are visible.
- [ ] Reflection and retries are bounded.

## Related Skills

- [Agent Design Skill](agent-design.md)
- [Evaluation Skill](../ai-engineering/evaluation.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)

