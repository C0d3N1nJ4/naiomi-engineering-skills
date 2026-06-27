# Definition of Done Skill

## Purpose

Help humans and AI assistants define and apply a shared, evidence-based completion standard for implementation, review, release readiness, and follow-up work.

## When To Use This

Use this when establishing team or feature completion gates, reviewing a pull request, checking release readiness, or closing Spec Kit tasks.

## When Not To Use This

Do not use it to replace story-specific acceptance criteria, claim production rollout is complete when it is not, or impose a new team policy without agreement.

## Core Principles

- Done means required outcomes are demonstrated, not merely coded.
- Acceptance criteria are feature-specific; Definition of Done controls are reusable quality gates.
- Every completion claim should point to evidence.
- Exceptions must be visible, owned, risk-assessed, and time-bounded.
- “Implemented,” “merged,” “deployed,” and “validated in production” are distinct states.

## Recommended Practices

- Tailor a baseline checklist to repository and team standards.
- Require requirement and acceptance-criteria traceability.
- Include review, automated and manual validation, security, accessibility, documentation, observability, migration, rollback, and operational readiness as applicable.
- Confirm no unresolved critical defects, secret exposure, or unapproved scope.
- Record evidence such as test results, review approvals, screenshots, measurements, runbooks, and rollout status.
- Create owned follow-up items for approved exceptions.
- Keep the checklist short enough to apply consistently.

## Common Mistakes

- Marking done when code compiles or a pull request opens.
- Copying a universal checklist containing irrelevant gates.
- Leaving documentation and operational readiness until after release.
- Accepting unchecked boxes without explaining whether they are failed or not applicable.

## Anti-Patterns

- “Done except for tests.”
- Silently waiving failed checks to meet a date.
- Letting the assistant self-approve security or product decisions.
- Confusing deployment with verified user value.

## Example Implementation Guidance

A feature-level completion record might require:

```text
[ ] Linked requirements and acceptance criteria are satisfied.
[ ] Planned tests pass; exploratory results and accepted gaps are recorded.
[ ] Required reviews and quality gates are complete.
[ ] Security, privacy, accessibility, and performance checks are complete or N/A with rationale.
[ ] Documentation, telemetry, alerts, migration, rollout, and rollback are ready.
[ ] No critical defects remain; approved exceptions have owner and due date.
[ ] Current delivery state is recorded: merged / deployed / production-validated.
```

The responsible human or team approves exceptions; the assistant reports evidence and gaps.

## Example Prompts For AI Assistants

### GitHub Copilot Spec Kit

```text
Create a feature-specific Definition of Done from the repository standards, specification, plan, and risks. Separate universal quality gates from acceptance criteria. For every item name the required evidence and allow N/A only with rationale. Distinguish implemented, merged, deployed, and production-validated states.
```

```text
Assess this Spec Kit feature against its Definition of Done. Return Done, Not Done, or Not Applicable for each item with evidence links or missing evidence. Do not infer that unchecked work passed and do not waive gates.
```

## Review Checklist

- [ ] The Definition of Done complements rather than duplicates acceptance criteria.
- [ ] Each applicable item has objective evidence.
- [ ] Review, testing, documentation, and operational gates are represented.
- [ ] Security, privacy, accessibility, and performance are considered.
- [ ] Exceptions have rationale, approval, owner, and due date.
- [ ] Delivery state and production validation are not conflated.

## Related Skills

- [Acceptance Criteria Guidance Skill](acceptance-criteria-guidance.md)
- [Testing Strategy Guidance Skill](testing-strategy-guidance.md)
- [Risk Assessment Guidance Skill](risk-assessment-guidance.md)
- [Clean Code Skill](../software-engineering/clean-code.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Task Breakdown Guidance Skill](task-breakdown-guidance.md)
