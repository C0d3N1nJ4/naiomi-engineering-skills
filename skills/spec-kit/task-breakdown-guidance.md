# Task Breakdown Guidance Skill

## Purpose

Help humans and AI assistants convert an approved implementation plan into ordered, reviewable tasks that can be completed and verified with minimal ambiguity.

## When To Use This

Use this after architecture and validation strategy are sufficiently stable, when preparing an implementation backlog or Spec Kit `tasks.md`.

## When Not To Use This

Do not create tasks to conceal unresolved design decisions, infer team ownership or estimates without evidence, or authorize implementation through task generation alone.

## Core Principles

- Each task should produce one coherent, verifiable outcome.
- Dependencies and safe parallel work must be explicit.
- Tests and operational work are part of implementation, not cleanup.
- Tasks must trace to requirements, criteria, and plan sections.
- Sequence work to reduce uncertainty and integration risk early.

## Recommended Practices

- Group tasks by deliverable or user story and assign stable IDs.
- Include exact file paths only when confirmed; otherwise identify the component or mark paths as proposed.
- State expected change, prerequisites, requirement links, and verification.
- Mark truly independent tasks as parallelizable.
- Include contract, migration, documentation, telemetry, security, testing, rollout, and cleanup tasks where applicable.
- Create investigation tasks with a decision output when uncertainty cannot be resolved from current evidence.
- Keep commits and review units small enough to understand and reverse.

## Common Mistakes

- Writing vague tasks such as “implement backend.”
- Splitting work by technical layer so no task delivers testable behavior.
- Claiming tasks are parallel while they modify the same contract or file.
- Deferring all tests, migrations, and documentation to the end.

## Anti-Patterns

- Hundreds of mechanical steps that remove implementer judgment.
- Tasks with no completion evidence.
- Circular or hidden dependencies.
- A task list that introduces features absent from the specification.

## Example Implementation Guidance

Prefer:

```text
T012 [US-03] Define the saved-cart API contract in <confirmed contract path>.
Links: REQ-007, AC-REQ-007-01
Depends on: T004 price-revalidation decision
Verify: contract validation passes and compatibility review is recorded.
```

Follow contract work with consumer/producer changes, focused tests, telemetry, documentation, and rollout tasks. A task marked `[P]` must touch independent state and not depend on unfinished behavior.

## Example Prompts For AI Assistants

### GitHub Copilot Spec Kit

```text
/speckit.tasks Generate an executable task list from the approved plan. Use stable IDs, group by user story, link each task to REQ and AC IDs, show dependencies, mark only genuinely independent work [P], include confirmed paths, and give each task an observable verification step. Include tests, migration, telemetry, documentation, rollout, and rollback tasks where applicable.
```

```text
Review tasks.md for missing requirement coverage, vague outcomes, false parallelism, dependency cycles, oversized tasks, and work not authorized by the specification. Return a corrected dependency order and coverage matrix.
```

## Review Checklist

- [ ] Every task has a stable ID, bounded outcome, and verification.
- [ ] Tasks trace to requirements, criteria, or an explicit enabling need.
- [ ] Dependencies and parallel markers are accurate.
- [ ] Confirmed and proposed paths are distinguishable.
- [ ] Tests and operational concerns appear alongside feature work.
- [ ] No task silently expands approved scope.
- [ ] The sequence supports incremental integration and rollback.

## Related Skills

- [Implementation Plan Guidance Skill](implementation-plan-guidance.md)
- [Testing Strategy Guidance Skill](testing-strategy-guidance.md)
- [Definition of Done Skill](definition-of-done.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Implementation Plan Guidance Skill](implementation-plan-guidance.md)

