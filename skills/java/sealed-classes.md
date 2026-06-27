# Java Sealed Classes Skill

## Purpose

Help humans and AI assistants model a deliberately closed set of domain alternatives.

## When To Use This

Use sealed types for finite result states, commands, domain events, policies, or algebraic-style hierarchies controlled by one module.

## When Not To Use This

Do not seal extension points intended for third parties, plugin APIs, or hierarchies whose variants change independently.

## Core Principles

- Closing a hierarchy is an API and ownership decision.
- Each permitted subtype should represent a meaningful alternative.
- Pair sealed types with exhaustive pattern matching where clarity improves.

## Recommended Practices

- Keep permitted types near their parent and use records for value-like variants.
- Choose `final`, `sealed`, or `non-sealed` descendants intentionally.
- Document compatibility implications before adding or removing variants.

## Common Mistakes

- Sealing only to avoid a `default` branch.
- Creating marker variants with unclear semantics.
- Forgetting that new variants can break exhaustive consumers.

## Anti-Patterns

- A sealed hierarchy spanning unrelated domain concepts.
- `non-sealed` used casually, defeating closure.
- Public sealed APIs changed without consumer impact analysis.

## Example Implementation Guidance

```java
public sealed interface PaymentResult permits Approved, Declined {}
public record Approved(String authorizationId) implements PaymentResult {}
public record Declined(DeclineReason reason) implements PaymentResult {}
```

## Testing Advice

Test behavior for every permitted variant and boundary mappings. Compilation provides exhaustiveness help, but tests must still validate business semantics and serialization compatibility.

## Example Prompts For AI Assistants

```md
Apply the Sealed Classes Skill to model these result states. Explain ownership and compatibility trade-offs and test every variant.
```

## Review Checklist

- [ ] The alternative set is genuinely closed.
- [ ] Each subtype has domain meaning.
- [ ] Extension and compatibility consequences are acceptable.
- [ ] Every variant has behavioral tests.

## Related Skills

- [Pattern Matching Skill](pattern-matching.md)
- [Records Skill](records.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [SOLID Principles Skill](../software-engineering/solid-principles.md)

