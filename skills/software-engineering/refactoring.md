# Refactoring Skill

## Purpose

Help humans and AI coding assistants improve code structure without changing observable behavior.

This skill supports safe, incremental refactoring in production codebases, especially Java services where behavior, tests, and public contracts must be preserved.

## When To Use This

Use this skill when:

- simplifying code before adding a feature
- reducing duplication or coupling
- extracting responsibilities from large classes
- improving testability
- preparing for a migration
- reviewing assistant-generated cleanup

## When Not To Use This

Do not use this skill when:

- behavior changes are required and should be designed explicitly
- tests are absent and the risk is too high without characterization
- public API changes need consumer coordination first
- the requested work is only formatting
- repository owners have asked to avoid unrelated cleanup

## Core Principles

- Refactoring changes structure, not behavior.
- Make small, reversible changes.
- Protect behavior with tests before risky edits.
- Prefer clarity over pattern introduction.
- Separate refactoring commits from feature commits when practical.
- Stop when the code is understandable enough for the current goal.

## Recommended Practices

- Start by identifying the behavior that must not change.
- Add characterization tests before changing poorly understood code.
- Use IDE-safe refactors for renames, moves, and signature changes when available.
- Extract methods only when they name a meaningful concept.
- Move behavior toward the class that owns the data or decision.
- Replace conditionals with polymorphism only when variation is stable.
- Run focused tests after each meaningful step.
- Keep diffs reviewable and explain the refactoring intent.

## Common Mistakes

- Mixing behavior changes with cleanup and making review difficult.
- Refactoring without tests in high-risk code.
- Introducing abstractions that make the code more complex.
- Renaming public APIs without checking consumers.
- Changing formatting across unrelated files.
- Continuing refactoring after the original design pressure is resolved.

## Anti-Patterns

- Big-bang rewrites presented as refactoring.
- Pattern-driven refactoring where the pattern is the goal.
- Moving code into generic utilities to avoid understanding ownership.
- Refactoring generated or vendored code.
- Assistant-generated broad cleanup across unrelated modules.
- Deleting "unused" code without verifying reflection, configuration, or external use.

## Example Implementation Guidance

For Java refactoring, preserve behavior with tests and change one concept at a time.

Example:

```java
// Before
BigDecimal total = items.stream()
        .map(i -> i.price().multiply(BigDecimal.valueOf(i.quantity())))
        .reduce(BigDecimal.ZERO, BigDecimal::add);

// After
BigDecimal total = invoice.totalPrice();
```

This refactor is useful only if `Invoice.totalPrice()` is tested and represents a real domain concept.

For AI coding assistants:

- state whether the change is behavior-preserving
- avoid unrelated cleanup in files touched for a feature
- add or request tests before risky restructuring
- keep public API and serialization changes explicit
- summarize refactoring steps in reviewable chunks

## Example Prompts For AI Assistants

```md
Use the Refactoring Skill to simplify this Java class without changing behavior. Add characterization tests first if needed.
```

```md
Apply the Refactoring Skill to identify a minimal sequence of safe refactors before implementing this feature.
```

```md
Use the Refactoring Skill to review this diff and flag any accidental behavior changes hidden inside cleanup.
```

## Review Checklist

Before accepting the refactor, confirm:

- [ ] Observable behavior is preserved or behavior changes are explicitly called out.
- [ ] Tests protect important existing behavior.
- [ ] The diff is focused and reviewable.
- [ ] Public contracts remain compatible unless intentionally changed.
- [ ] New abstractions are justified by current design pressure.
- [ ] Ownership and naming are clearer after the change.
- [ ] Generated, vendored, and unrelated files are not changed.
- [ ] Focused tests or checks were run.

## Related Skills

- [Clean Code Skill](clean-code.md)
- [Code Smells Skill](code-smells.md)
- [DRY, KISS, YAGNI Skill](dry-kiss-yagni.md)
- [Testing Pyramid Skill](testing-pyramid.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Skill Template](../../templates/skill-template.md)
