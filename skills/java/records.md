# Java Records Skill

## Purpose

Help humans and AI assistants use records for transparent, immutable data carriers with well-defined value semantics.

## When To Use This

Use records for DTOs, commands, events, query results, keys, and value objects whose state defines their identity.

## When Not To Use This

Do not use records for mutable lifecycle entities, framework proxies, types requiring hidden state, or abstractions whose API should not expose their representation.

## Core Principles

- Record components define state, accessors, equality, hashing, and representation.
- Validate invariants at construction.
- Immutability is shallow; mutable components still require defensive handling.

## Recommended Practices

- Use domain-specific component types and names.
- Defensively copy mutable collections in the compact constructor.
- Add behavior that naturally belongs to the value.
- Review serialization contracts before changing components.

## Common Mistakes

- Assuming a `List` component becomes immutable automatically.
- Adding redundant getters and boilerplate.
- Using records as JPA entities.

## Anti-Patterns

- Records with mutable arrays exposed directly.
- Records with dozens of unrelated components.
- Validation split across callers instead of construction.

## Example Implementation Guidance

```java
public record OrderRequest(CustomerId customerId, List<LineItem> items) {
    public OrderRequest {
        Objects.requireNonNull(customerId);
        items = List.copyOf(items);
        if (items.isEmpty()) throw new IllegalArgumentException("items must not be empty");
    }
}
```

## Testing Advice

Test construction invariants, equality, serialization where records cross boundaries, and defensive-copy behavior. Avoid tests for compiler-generated accessors unless a contract depends on them.

## Example Prompts For AI Assistants

```md
Use the Java Records Skill to assess these DTOs and value objects. Convert only suitable types and add invariant and serialization tests.
```

## Review Checklist

- [ ] Value semantics match the domain.
- [ ] Mutable components are copied safely.
- [ ] Framework and serialization compatibility is verified.
- [ ] Constructors enforce invariants.

## Related Skills

- [Java 21 Guidelines Skill](java-21-guidelines.md)
- [Sealed Classes Skill](sealed-classes.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Testing Pyramid Skill](../software-engineering/testing-pyramid.md)

