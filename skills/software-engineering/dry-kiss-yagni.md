# DRY, KISS, YAGNI Skill

## Purpose

Help humans and AI coding assistants balance reuse, simplicity, and restraint when writing or reviewing software.

This skill prevents two common failures: duplicating important logic until it diverges, and abstracting too early until simple work becomes difficult.

## When To Use This

Use this skill when:

- deciding whether to extract shared code
- reviewing duplicate logic
- evaluating proposed abstractions
- simplifying an implementation plan
- challenging unnecessary configuration, indirection, or framework use

## When Not To Use This

Do not use this skill when:

- duplication is temporary and part of a safe migration plan
- regulatory, security, or correctness requirements demand explicit repetition
- performance constraints require specialized implementations
- the team has already chosen a pattern for consistency across the codebase

## Core Principles

- DRY: avoid duplicating knowledge, decisions, and business rules.
- KISS: prefer the simplest design that clearly solves the current problem.
- YAGNI: do not build capabilities until there is a real need.
- Similar code is not always duplicated knowledge.
- Abstraction should reduce change cost, not merely reduce line count.
- Simplicity includes ease of testing, debugging, and onboarding.

## Recommended Practices

- Extract shared code only after confirming the duplicated logic changes for the same reason.
- Keep two similar implementations separate when they represent different domain concepts.
- Prefer straightforward Java methods over generic frameworks for small, stable behavior.
- Use configuration only when a value must vary by environment, deployment, or user need.
- Make the first implementation direct, then refactor when variation becomes clear.
- Remove unused extension points, feature flags, and parameters.
- Ask whether a future requirement is committed, likely, and design-shaping before building for it.

## Common Mistakes

- Treating every repeated line as a DRY violation.
- Building generic utilities before understanding the domain.
- Adding options, flags, or hooks for hypothetical future consumers.
- Hiding simple logic behind reflection, annotations, or dynamic dispatch without need.
- Using KISS to justify poor names, weak tests, or missing error handling.
- Using YAGNI to reject necessary seams for testing or safety.

## Anti-Patterns

- `CommonUtils` classes that collect unrelated helpers.
- Generic `execute(Map<String, Object> input)` APIs that erase type safety.
- Premature plugin systems for a single implementation.
- Configuration-driven behavior that no one can reason about statically.
- Abstract factories created before there are meaningful families of objects.
- Copy-pasted business rules that drift across services.

## Example Implementation Guidance

When deciding whether to remove duplication in Java, distinguish duplicated text from duplicated knowledge.

Example:

```java
// Keep separate if these concepts may evolve independently.
Duration trialGracePeriod = Duration.ofDays(14);
Duration invoicePaymentWindow = Duration.ofDays(14);

// Extract if this is one business rule repeated in multiple places.
Duration paymentWindow = billingPolicy.invoicePaymentWindow();
```

For AI coding assistants:

- explain whether duplication is structural, accidental, or domain-level
- avoid introducing generic abstractions unless at least two real use cases need them
- prefer small direct code for first implementations
- flag future-proofing that increases current maintenance cost
- preserve clarity even when reducing duplication

## Example Prompts For AI Assistants

```md
Use the DRY, KISS, YAGNI Skill to review this implementation for premature abstraction and risky duplication.
```

```md
Apply the DRY, KISS, YAGNI Skill to simplify this Java design. Keep only abstractions justified by current requirements.
```

```md
Use the DRY, KISS, YAGNI Skill to decide whether these similar methods should be extracted, kept separate, or renamed.
```

## Review Checklist

Before accepting the change, confirm:

- [ ] Shared code represents shared knowledge, not just similar syntax.
- [ ] The implementation solves current requirements directly.
- [ ] Future extension points are justified by real needs.
- [ ] Configuration is necessary and understandable.
- [ ] Type safety has not been sacrificed for false flexibility.
- [ ] Utilities are cohesive and discoverable.
- [ ] Simplicity does not hide missing validation, tests, or error handling.
- [ ] Removed duplication did not merge separate domain concepts.

## Related Skills

- [Clean Code Skill](clean-code.md)
- [Refactoring Skill](refactoring.md)
- [Code Smells Skill](code-smells.md)
- [SOLID Principles Skill](solid-principles.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Skill Template](../../templates/skill-template.md)
