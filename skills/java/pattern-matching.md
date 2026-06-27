# Java Pattern Matching Skill

## Purpose

Help humans and AI assistants use Java 21 pattern matching for safer, clearer type-driven control flow.

## When To Use This

Use pattern variables and pattern `switch` for heterogeneous values, sealed hierarchies, and concise type refinement.

## When Not To Use This

Do not use type switches where polymorphism better owns behavior or where branching exposes domain logic in the wrong layer.

## Core Principles

- Prefer exhaustive handling over permissive defaults.
- Keep guards simple and side-effect free.
- Handle `null` explicitly according to the contract.

## Recommended Practices

- Use `instanceof` patterns to remove unsafe casts.
- Use sealed hierarchies with exhaustive `switch` expressions.
- Order guarded cases from specific to general.
- Extract complex branch behavior into named methods.

## Common Mistakes

- Adding `default` and hiding a newly introduced variant.
- Replacing good polymorphism with central type inspection.
- Assuming `switch` handles `null` without an explicit case.

## Anti-Patterns

- Long switches duplicated across the codebase.
- Guards that mutate state or perform I/O.
- Matching implementation classes from another module.

## Example Implementation Guidance

```java
static String message(PaymentResult result) {
    return switch (result) {
        case Approved(var id) -> "Approved: " + id;
        case Declined(var reason) -> "Declined: " + reason;
    };
}
```

## Testing Advice

Test every case, guard boundary, and null contract. For sealed inputs, ensure tests make each variant’s expected behavior visible even when compilation checks exhaustiveness.

## Example Prompts For AI Assistants

```md
Use the Pattern Matching Skill to simplify this branching. Preserve exhaustive behavior, avoid unsafe defaults, and add boundary tests.
```

## Review Checklist

- [ ] Pattern matching is clearer than dispatch alternatives.
- [ ] Cases are exhaustive and ordered correctly.
- [ ] Null and guard behavior is explicit.
- [ ] Complex behavior remains encapsulated.

## Related Skills

- [Sealed Classes Skill](sealed-classes.md)
- [Java 21 Guidelines Skill](java-21-guidelines.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Refactoring Skill](../software-engineering/refactoring.md)

