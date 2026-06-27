# Implementation Plan Guidance Skill

## Purpose

Help humans and AI assistants translate an approved specification into a feasible architecture and implementation plan with explicit decisions, validation, sequencing, and review points.

## When To Use This

Use this after material requirements and acceptance criteria are understood and before creating executable tasks or changing production code.

## When Not To Use This

Do not plan around unresolved product decisions that change the architecture, treat a plan as approval to implement, or redesign unrelated systems.

## Core Principles

- Base every design choice on a requirement, constraint, or measured risk.
- Understand the existing system before proposing changes.
- Prefer the simplest design that meets functional and quality needs.
- Make alternatives, tradeoffs, migrations, rollback, and validation explicit.
- Keep architecture sections proportionate to the feature.

## Recommended Practices

- Inspect repository instructions, relevant code, interfaces, tests, and deployment topology.
- Summarize current and target behavior and identify impacted components and data flows.
- Document architecture decisions, rejected alternatives, and rationale.
- Address contracts, data models, compatibility, security, privacy, observability, rollout, migration, and rollback where relevant.
- Define implementation phases with entry and exit criteria.
- Map plan sections back to requirements and forward to tasks and tests.
- Mark decisions that require human or specialist approval.

## Common Mistakes

- Producing a generic architecture without examining the repository.
- Naming technologies without connecting them to constraints.
- Ignoring existing consumers, data migration, deployment order, or rollback.
- Mixing granular coding tasks into the architectural narrative.

## Anti-Patterns

- “Use microservices for scalability” without a measurable need.
- A diagram that contradicts the written data flow.
- An irreversible big-bang migration when staged compatibility is feasible.
- Presenting assumptions as confirmed repository facts.

## Example Implementation Guidance

A useful plan includes:

1. Context and requirement coverage.
2. Current-state findings and constraints.
3. Proposed component boundaries and end-to-end data flow.
4. Contracts and data-model changes.
5. Security, reliability, performance, and observability considerations.
6. Alternatives and architecture decisions.
7. Migration, rollout, compatibility, and rollback.
8. Test approach, implementation phases, and unresolved decisions.

For a saved-cart capability, explain ownership of cart state, price revalidation boundaries, persistence lifecycle, API compatibility, telemetry, and staged rollout. Do not fabricate repository paths; label proposed paths as proposed.

## Example Prompts For AI Assistants

### GitHub Copilot Spec Kit

```text
/speckit.plan Create an implementation plan from the approved specification. First inspect repository conventions and current architecture. Include requirement coverage, current and target data flows, component and contract changes, data migration, security, observability, compatibility, rollout and rollback, alternatives, decisions, and validation gates. Mark unsupported assumptions and approval points.
```

```text
Challenge this Spec Kit plan against the requirements and constitution. Identify missing quality attributes, untraced design choices, migration hazards, unsafe rollout assumptions, and unnecessary complexity. Suggest narrow alternatives with tradeoffs.
```

## Review Checklist

- [ ] The plan is grounded in inspected repository evidence.
- [ ] Architecture choices trace to requirements and constraints.
- [ ] Components, data flows, contracts, and data changes are clear.
- [ ] Quality attributes and operational concerns are addressed.
- [ ] Alternatives and tradeoffs are recorded.
- [ ] Migration, compatibility, rollout, and rollback are credible.
- [ ] Validation gates and human decisions are explicit.

## Related Skills

- [Specification Guidance Skill](specification-guidance.md)
- [Task Breakdown Guidance Skill](task-breakdown-guidance.md)
- [Testing Strategy Guidance Skill](testing-strategy-guidance.md)
- [Risk Assessment Guidance Skill](risk-assessment-guidance.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Clean Architecture Skill](../architecture/clean-architecture.md)
