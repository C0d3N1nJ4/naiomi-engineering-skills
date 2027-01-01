# Technical Debt Management Skill

## Purpose

Identify, quantify and prioritize technical debt using recurring delivery friction, risk exposure, remediation cost, opportunity cost and evidence-based repayment decisions.

## When To Use This

- Building a technical debt register or prioritizing remediation.
- Assessing accumulated maintenance burden and repeated workarounds.
- Planning incremental refactoring or retirement with product stakeholders.

## When Not To Use This

- A critical security or correctness defect requires immediate remediation rather than discretionary backlog prioritization.
- The task is a purely stylistic preference without demonstrated impact.

## Core Principles

- Treat debt as a trade-off with future cost rather than a label for disliked code.
- Prioritize evidence of recurring cost and material risk.
- Repay debt in small bounded changes where possible.

## Recommended Practices

- Record the affected capability, observed friction, impact, owner, risk, remediation options and evidence.
- Separate intentional shortcuts, discovered deficiencies and required security or compliance remediation.
- Estimate recurring cost and uncertainty; compare mitigation, refactoring, replacement and acceptance.
- Rank by impact, probability, urgency and dependencies; allocate capacity with product stakeholders.
- Preserve behavior with characterization and regression tests; measure improvement after each increment.
- Set review dates for accepted debt and close records only with verified evidence.

## Common Mistakes

- Counting code smells does not establish financial or delivery impact.
- A full rewrite can cost more than targeted repair.
- Ignoring accepted debt after its initial approval removes accountability.

## Anti-Patterns

- Using technical debt as an unprioritized dumping ground.
- Combining broad unrelated refactors with high-risk feature changes.

## Example Implementation Guidance

Example: repeated API integration fixes consume four hours per release on average, based on recent work logs. Compare a bounded contract-testing improvement with a larger adapter refactor; record likely effort and uncertainty. Start with regression contracts, track reduced repeat fixes and retire the debt record only after evidence supports the outcome.

## Example Prompts For AI Assistants

- Create a technical debt assessment with evidence, recurring cost, risk, remediation options, dependencies and review date.
- Propose a low-risk incremental refactoring plan with behavior-preserving tests and measurable outcomes.

## Review Checklist

- [ ] Impact and evidence distinguish debt from preference.
- [ ] Alternatives, costs and uncertainty are transparent.
- [ ] Owner, priority and review date are agreed.
- [ ] Regression evidence confirms improvement.

## Related Skills

- [Technical Strategy](technical-strategy.md)
- [Code Smells](../software-engineering/code-smells.md)
- [Testing Pyramid](../software-engineering/testing-pyramid.md)

## References

- [Technical debt](https://martinfowler.com/bliki/TechnicalDebt.html)
- [Technical debt quadrant](https://martinfowler.com/bliki/TechnicalDebtQuadrant.html)
