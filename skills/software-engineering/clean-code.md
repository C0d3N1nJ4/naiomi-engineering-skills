# Clean Code Skill

## Purpose

Help humans and AI coding assistants write and review code that is easy to read, change, test, and safely maintain.

This skill focuses on clarity, naming, structure, small units of behavior, and reducing accidental complexity. It is most useful during implementation, code review, refactoring, and assistant-generated code cleanup.

## When To Use This

Use this skill when:

- implementing new application or library code
- reviewing generated or human-written code for readability
- simplifying code before adding behavior
- preparing code for long-term ownership
- explaining why a change is hard to understand

## When Not To Use This

Do not use this skill when:

- performance constraints require a deliberate low-level implementation first
- repository-specific style rules already define a different convention
- the code is generated and not intended for manual editing
- a larger architectural problem must be addressed before local cleanup matters

## Core Principles

- Code is read more often than it is written.
- Names should reveal intent without requiring comments.
- Functions and classes should do one coherent thing at one level of abstraction.
- Prefer explicit, boring code over clever code.
- Keep behavior close to the data and dependencies it needs.
- Make invalid states and surprising paths visible.

## Recommended Practices

- Use domain-specific names such as `InvoiceApprovalPolicy` instead of vague names such as `Manager` or `Processor`.
- Keep methods short enough that their control flow can be understood quickly.
- Extract helper methods when they name a meaningful concept, not just to reduce line count.
- Prefer guard clauses for invalid or exceptional inputs when they reduce nesting.
- Keep public APIs stable, small, and intentional.
- Remove dead code instead of commenting it out.
- Replace magic values with named constants when the value has meaning.
- In Java, prefer immutable value objects where mutation is not required.
- Use comments to explain why, tradeoffs, or non-obvious constraints, not what the code plainly does.

## Common Mistakes

- Renaming variables mechanically without improving domain meaning.
- Splitting code into many tiny methods that obscure the flow.
- Adding comments to compensate for unclear names or structure.
- Mixing validation, persistence, transformation, and presentation logic in one method.
- Treating clean code as formatting only.
- Accepting assistant-generated code that passes tests but is hard to reason about.

## Anti-Patterns

- Large classes named `Service`, `Helper`, `Util`, or `Manager` with unrelated responsibilities.
- Boolean parameters that change method behavior in hidden ways.
- Deeply nested conditionals where guard clauses or polymorphism would clarify intent.
- Catch-all methods such as `process()` that perform several unrelated actions.
- Over-abstracting simple behavior before real duplication or variation exists.
- Leaving TODO comments as a substitute for issue tracking or design decisions.

## Example Implementation Guidance

When improving unclear Java code, first identify the domain concept hidden inside the implementation.

Example:

```java
// Before
if (u.getType().equals("A") && u.getBalance().compareTo(BigDecimal.ZERO) > 0) {
    send(u);
}

// After
if (customer.isActive() && customer.hasOutstandingBalance()) {
    reminderService.sendPaymentReminder(customer);
}
```

Prefer the second version because the names explain the business rule without requiring the reader to decode abbreviations, string constants, or service behavior.

For AI coding assistants:

- preserve existing style unless it reduces clarity or conflicts with repository standards
- make the smallest readable change that solves the task
- explain any cleanup that changes public API or behavior
- avoid broad refactors unless the user asked for them
- validate cleanup with tests or targeted inspection

## Example Prompts For AI Assistants

```md
Use the Clean Code Skill to review this Java class for readability, naming, cohesion, and unnecessary complexity. Report only actionable findings with file and line references.
```

```md
Apply the Clean Code Skill to simplify this method without changing behavior. Keep the diff small and preserve existing tests.
```

```md
Use the Clean Code Skill before implementing this feature. Identify any local code structure that should be clarified first, and explain why.
```

## Review Checklist

Before accepting the code, confirm:

- [ ] Names describe domain intent.
- [ ] Methods and classes have cohesive responsibilities.
- [ ] Control flow is easy to follow.
- [ ] Comments explain non-obvious intent or constraints.
- [ ] Dead code and unused abstractions are removed.
- [ ] Public API changes are intentional.
- [ ] Java examples follow existing project conventions.
- [ ] Tests still describe the expected behavior.

## Related Skills

- [Refactoring Skill](refactoring.md)
- [Code Smells Skill](code-smells.md)
- [DRY, KISS, YAGNI Skill](dry-kiss-yagni.md)
- [Testing Pyramid Skill](testing-pyramid.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Skill Template](../../templates/skill-template.md)
