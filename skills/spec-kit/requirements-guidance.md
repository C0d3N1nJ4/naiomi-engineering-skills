# Requirements Guidance Skill

## Purpose

Help humans and AI assistants produce clear, necessary, feasible, testable, and traceable functional and non-functional requirements, including useful user stories.

## When To Use This

Use this when extracting requirements from a feature idea, refining a specification, writing user stories, or reviewing requirements before planning.

## When Not To Use This

Do not use it to choose product policy without an owner, to encode implementation tasks as requirements, or when the underlying user problem is still unknown.

## Core Principles

- State required outcomes, not preferred implementation.
- Make each requirement atomic enough to verify.
- Use user stories for context, not as a substitute for detailed rules.
- Quantify quality attributes where they affect acceptance.
- Maintain bidirectional traceability without duplicating entire documents.

## Recommended Practices

- Assign stable IDs and use normative language consistently: `must` for required behavior and `may` for optional behavior.
- Write user stories as “As a [specific user], I want [capability], so that [value].”
- Add business rules, preconditions, triggers, outputs, failure behavior, and boundaries.
- Record source, priority, rationale, dependencies, and acceptance-criteria links when useful.
- Split compound requirements and define domain terms.
- Include accessibility, security, privacy, performance, reliability, compatibility, and observability requirements when relevant.

## Common Mistakes

- Writing “The system should…” when obligation or priority is unclear.
- Creating generic stories for “a user” with no distinct need.
- Combining several independently deliverable behaviors in one requirement.
- Mistaking a technical design preference for a business constraint.

## Anti-Patterns

- “As a developer, I want a database table” presented as user value.
- Requirements that merely restate task titles.
- A catch-all requirement such as “handle all errors gracefully.”
- Priorities assigned by the assistant without stakeholder authority.

## Example Implementation Guidance

Weak: “Users should be able to save carts quickly.”

Improved:

```text
REQ-007: A signed-in customer must be able to save a non-empty active cart under a name unique among that customer's saved carts.
REQ-008: For 95% of valid save requests, the service must confirm success within 500 ms, measured at the API boundary under the agreed reference load.
```

Attach acceptance criteria for duplicate names, empty carts, authorization, timeouts, and changed inventory. Record the reference load as an open question if it is not yet agreed.

## Example Prompts For AI Assistants

### GitHub Copilot Spec Kit

```text
/speckit.specify Convert this feature brief into user stories and atomic REQ-nnn requirements. For each requirement include rationale, priority only when supplied, business rules, boundary behavior, and linked acceptance-criteria placeholders. Cover relevant quality attributes and label missing policy as NEEDS CLARIFICATION.
```

```text
Audit the requirements in spec.md for ambiguity, compound statements, unverifiable adjectives, missing actors, unstated failure behavior, and solution bias. Preserve IDs and produce a traceability table from goals to stories and requirements.
```

## Review Checklist

- [ ] Every requirement has a stable ID and one clear obligation.
- [ ] User stories identify a specific actor, capability, and value.
- [ ] Terms, preconditions, boundaries, and failure behavior are clear.
- [ ] Quality attributes are measurable where material.
- [ ] Requirements do not prescribe unnecessary implementation.
- [ ] Sources, assumptions, priorities, and unresolved policy are visible.
- [ ] Each requirement can trace to criteria and tests.

## Related Skills

- [Specification Guidance Skill](specification-guidance.md)
- [Acceptance Criteria Guidance Skill](acceptance-criteria-guidance.md)
- [Testing Strategy Guidance Skill](testing-strategy-guidance.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Specification Guidance Skill](specification-guidance.md)

