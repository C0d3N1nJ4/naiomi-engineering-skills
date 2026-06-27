# Acceptance Criteria Guidance Skill

## Purpose

Help humans and AI assistants define observable conditions that determine whether a requirement or user story is acceptably complete.

## When To Use This

Use this while refining stories and requirements, before implementation planning, and when reviewers need a shared acceptance boundary.

## When Not To Use This

Do not use acceptance criteria as detailed test scripts, implementation instructions, or a replacement for exploratory and quality-attribute testing.

## Core Principles

- Describe externally observable behavior and business outcomes.
- Cover happy paths, meaningful alternatives, boundaries, and failures.
- Keep criteria deterministic and independently verifiable.
- Trace every criterion to a requirement or story.
- Distinguish acceptance conditions from universal Definition of Done controls.

## Recommended Practices

- Give criteria stable IDs such as `AC-REQ-007-01`.
- Use Given/When/Then when state transitions benefit from examples; use concise rules otherwise.
- State actor, initial state, trigger, expected result, and prohibited side effects.
- Include authorization, validation, recovery, idempotency, and concurrency cases when relevant.
- Use concrete values for boundaries while keeping examples consistent with the governing rule.
- Review criteria with product, engineering, and test perspectives.

## Common Mistakes

- Repeating the story without adding observable conditions.
- Writing UI click sequences that overconstrain design.
- Omitting negative and boundary behavior.
- Using “works correctly,” “user-friendly,” or other unverifiable outcomes.

## Anti-Patterns

- Criteria that assert internal classes, tables, or methods without a mandated constraint.
- One enormous scenario covering unrelated rules.
- Treating the examples as an exhaustive test plan.
- Marking a story accepted while linked criteria remain unresolved.

## Example Implementation Guidance

For `REQ-007`:

```gherkin
@AC-REQ-007-01
Scenario: Save a non-empty cart under a new name
  Given a signed-in customer has a cart containing an available item
  And the customer has no saved cart named "Weekend"
  When the customer saves the cart as "Weekend"
  Then a saved cart named "Weekend" is associated with that customer
  And the active cart remains unchanged
```

Add separate criteria for an empty cart, duplicate name, unauthenticated access, invalid name boundaries, and retry behavior. Link those criteria to test cases rather than assuming the scenarios alone provide complete coverage.

## Example Prompts For AI Assistants

### GitHub Copilot Spec Kit

```text
For each REQ-nnn in the Spec Kit specification, draft uniquely identified acceptance criteria. Use Given/When/Then for behavioral examples and rule statements for invariants. Cover primary, alternate, boundary, validation, authorization, and failure paths without prescribing UI or code structure.
```

```text
Review these acceptance criteria for observability, determinism, contradictions, missing negative cases, and accidental implementation coupling. Return a requirement-to-criteria coverage matrix and list questions instead of inventing business rules.
```

## Review Checklist

- [ ] Every criterion links to a requirement or story.
- [ ] Preconditions, action, and observable outcome are unambiguous.
- [ ] Primary, alternate, boundary, and relevant failure paths are covered.
- [ ] Criteria avoid unnecessary implementation and interface coupling.
- [ ] Examples agree with business rules.
- [ ] Criteria can map to tests without becoming test scripts.

## Related Skills

- [Requirements Guidance Skill](requirements-guidance.md)
- [Testing Strategy Guidance Skill](testing-strategy-guidance.md)
- [Definition of Done Skill](definition-of-done.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Requirements Guidance Skill](requirements-guidance.md)

