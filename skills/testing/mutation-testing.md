# Mutation Testing Skill

## Purpose

Use mutation testing to assess whether assertions detect meaningful code changes. PIT mutation testing is useful for Java business logic and for investigating surviving mutants beyond line coverage.

## When To Use This

- Investigating surviving PIT mutants in domain rules.
- Improving assertion effectiveness and measuring targeted mutation score.
- Selecting regression tests for complex conditional logic.

## When Not To Use This

- Measuring application performance or validating cross-service integration.
- Mutating generated code or framework glue with no valuable observable behavior.

## Core Principles

- Coverage shows execution; mutation testing probes detection of selected faults.
- A surviving mutant is evidence to investigate, not automatically a missing test.
- Scope the expensive analysis to high-value changed code.

## Recommended Practices

- Start with deterministic unit tests and a green baseline.
- Use supported PIT integration and pin tool versions.
- Investigate survived, uncovered, timed-out and equivalent mutants distinctly.
- Add assertions for observable business outcomes, boundaries and negative cases.
- Set a measured baseline and ratchet gates gradually; document exclusions.

## Common Mistakes

- Chasing a perfect score encourages brittle tests.
- Ignoring uncovered mutants conceals untested behavior.
- Comparing scores across changed mutation operators or scopes misleads.

## Anti-Patterns

- Asserting private implementation details solely to kill a mutant.
- Excluding difficult business logic just to raise the score.

## Example Implementation Guidance

Example: a discount rule uses an inclusive minimum threshold. A boundary mutant changes >= to >. Add tests immediately below, at and above the threshold, asserting the calculated discount. If a surviving mutant is equivalent under the domain invariant, record the reasoning rather than adding an artificial assertion.

## Example Prompts For AI Assistants

- Run targeted PIT mutation testing for the pricing rules, classify survivors and propose behavior-based tests.
- Review mutation gates and exclusions against risk and baseline; do not lower existing regression checks to pass.

## Review Checklist

- [ ] Baseline suite passes and target scope is justified.
- [ ] Survivors are investigated, not blindly classified.
- [ ] Tests assert externally meaningful outcomes.
- [ ] Tool and scoring configuration remain comparable.

## Related Skills

- [Testing Pyramid](../software-engineering/testing-pyramid.md)
- [Clean Code](../software-engineering/clean-code.md)

## References

- [PIT mutation testing](https://pitest.org/)
