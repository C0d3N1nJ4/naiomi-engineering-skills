# Java 21 Guidelines Skill

## Purpose

Help humans and AI assistants write maintainable enterprise Java 21 using modern language features without sacrificing clarity, compatibility, or operability.

## When To Use This

Use this skill when creating, modernizing, or reviewing Java 21 production code.

## When Not To Use This

Do not use Java 21 features when the project toolchain or runtime targets an earlier release, or when repository rules require another style.

## Core Principles

- Prefer explicit domain models and immutable data.
- Use modern features when they remove accidental complexity.
- Treat nullability, failures, concurrency, and resource ownership deliberately.

## Recommended Practices

- Compile with a Java 21 toolchain and `--release 21`.
- Prefer records for transparent immutable data and sealed types for closed alternatives.
- Use pattern matching for clear type-driven behavior.
- Use `java.time`, try-with-resources, unmodifiable views, and meaningful exceptions.
- Keep preview features disabled unless adoption and migration are explicitly approved.

## Common Mistakes

- Assuming a Java 21 compiler guarantees a Java 21 production runtime.
- Using `Optional` in fields, parameters, or serialization models indiscriminately.
- Replacing readable code with dense streams.

## Anti-Patterns

- Static mutable global state.
- Catching `Exception` and continuing silently.
- Reflection-heavy frameworks leaking into the domain model.

## Example Implementation Guidance

```java
public record Money(BigDecimal amount, Currency currency) {
    public Money {
        Objects.requireNonNull(amount);
        Objects.requireNonNull(currency);
        if (amount.signum() < 0) throw new IllegalArgumentException("amount must be non-negative");
    }
}
```

Use compact constructors to protect record invariants; do not use records merely as mutable-entity replacements.

## Testing Advice

Test public behavior, invariants, failure paths, locale/time-zone behavior, and concurrency assumptions. Run tests on the same Java release used in production and add architecture or static-analysis checks for durable rules.

## Example Prompts For AI Assistants

```md
Apply the Java 21 Guidelines Skill to modernize this code. Preserve behavior, avoid preview features, and include focused tests and compatibility risks.
```

## Review Checklist

- [ ] Build and runtime versions agree.
- [ ] Modern features improve clarity.
- [ ] Null, failure, resource, and concurrency behavior is explicit.
- [ ] Tests cover important invariants and edge cases.

## Related Skills

- [Records Skill](records.md)
- [Pattern Matching Skill](pattern-matching.md)
- [Virtual Threads Skill](virtual-threads.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Clean Code Skill](../software-engineering/clean-code.md)

