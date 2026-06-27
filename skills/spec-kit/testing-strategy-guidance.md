# Testing Strategy Guidance Skill

## Purpose

Help humans and AI assistants design a risk-based test plan that demonstrates requirement coverage at appropriate test levels and supports safe delivery.

## When To Use This

Use this while refining acceptance criteria, creating an implementation plan, breaking down tasks, or reviewing readiness for release.

## When Not To Use This

Do not use it to demand exhaustive testing, prescribe test tools without repository context, or treat passing automated tests as proof of complete correctness.

## Core Principles

- Derive coverage from requirements, acceptance criteria, architecture, and risk.
- Test behavior at the lowest level that gives sufficient confidence.
- Reserve end-to-end tests for critical journeys and integration boundaries.
- Include quality attributes and operational failure modes.
- Make test data, environment assumptions, and evidence reproducible.

## Recommended Practices

- Build a requirement-to-criteria-to-test coverage matrix.
- Classify unit, component, contract, integration, end-to-end, exploratory, and non-functional tests.
- Cover positive, negative, boundary, state-transition, concurrency, retry, and recovery behavior where relevant.
- Define security, accessibility, performance, reliability, compatibility, migration, and observability validation based on risk.
- State test data, fixtures, environments, mocks, external dependencies, and cleanup needs.
- Identify release gates, owners when known, and evidence to retain.
- Define how flaky tests and discovered regressions are handled.

## Common Mistakes

- Copying acceptance criteria into only end-to-end tests.
- Measuring coverage only by line percentage.
- Ignoring contract compatibility, migration verification, or rollback tests.
- Using production-like data without privacy and cleanup controls.

## Anti-Patterns

- A test pyramid applied as a fixed quota.
- Mocking the behavior under test so integration risk disappears.
- Performance goals with no workload, environment, percentile, or duration.
- Manual testing described as “click around.”

## Example Implementation Guidance

For saved carts:

- Unit-test name and lifecycle rules.
- Component-test authorization and persistence behavior.
- Contract-test request, response, and compatibility semantics.
- Integration-test inventory and price revalidation failures.
- End-to-end-test the critical save-and-restore journey.
- Exercise concurrent updates, retries, migration, telemetry, accessibility, and the agreed latency objective according to risk.

Record each test against its `REQ` and `AC` IDs and identify gaps that require product or architecture decisions.

## Example Prompts For AI Assistants

### GitHub Copilot Spec Kit

```text
Create the testing-strategy section for this Spec Kit feature. Map REQ and AC IDs to the smallest effective test level, then cover critical journeys, boundaries, failures, contracts, security, accessibility, performance, reliability, migration, observability, test data, environments, and release evidence. Explain intentional coverage gaps.
```

```text
Review the plan and tasks for testability. Find requirements without tests, excessive end-to-end reliance, unrealistic mocks, missing quality-attribute validation, and absent migration or rollback checks. Propose risk-prioritized additions without inventing tools.
```

## Review Checklist

- [ ] Every material requirement and criterion has planned evidence.
- [ ] Test levels are chosen according to confidence and cost.
- [ ] Boundary, failure, recovery, and concurrency risks are considered.
- [ ] Relevant quality attributes have measurable validation.
- [ ] Test data, environments, dependencies, and cleanup are defined.
- [ ] Migration, compatibility, rollout, and rollback are tested where needed.
- [ ] Coverage gaps and release gates are visible.

## Related Skills

- [Acceptance Criteria Guidance Skill](acceptance-criteria-guidance.md)
- [Task Breakdown Guidance Skill](task-breakdown-guidance.md)
- [Definition of Done Skill](definition-of-done.md)
- [Testing Pyramid Skill](../software-engineering/testing-pyramid.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Testing Pyramid Skill](../software-engineering/testing-pyramid.md)

