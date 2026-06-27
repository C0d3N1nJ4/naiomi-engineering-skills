# Domain-Driven Design Skill

## Purpose

Help humans and AI assistants model complex business behavior using shared language, explicit boundaries, and domain-focused design.

## When To Use This

Use this skill when business rules are complex or changing, domain experts are available, terminology causes defects, or multiple models need clear boundaries.

## When Not To Use This

Do not use tactical patterns for simple CRUD, infrastructure utilities, or when domain access is too limited to validate a model.

## Core Principles

- Build a ubiquitous language with domain experts.
- A bounded context owns a coherent model.
- Models should express behavior and invariants, not merely data.

## Trade-Offs

DDD improves alignment and protects complex rules, but requires sustained collaboration and careful modeling. Aggregates, repositories, and events used mechanically create ceremony without insight.

## Recommended Practices

- Discover contexts and relationships before choosing services or modules.
- Keep aggregates small and enforce invariants within a transaction.
- Use value objects for meaningful concepts.
- Translate between contexts with explicit contracts and anti-corruption layers.

```mermaid
flowchart LR
  S[Sales context] -->|Order placed event| F[Fulfillment context]
  F -->|translation| L[Logistics provider]
  S -. context map .-> F
```

## Common Mistakes

- Creating one enterprise-wide canonical model.
- Designing aggregates around database joins.
- Calling data containers “domain models.”

## Anti-Patterns

- An anemic domain model for behavior-rich rules.
- Reusing the same entity type across bounded contexts.
- Inventing domain language without expert validation.

## Example Implementation Guidance

Run lightweight event-storming for a fulfillment change, record commands, events, policies, invariants, and ambiguous terms, then propose bounded contexts. Implement only tactical patterns that protect identified rules.

## Testing Implications

Express examples from domain experts as unit tests for value objects, aggregates, and policies. Test context contracts and translations separately; cover concurrency and invariant violations. Tests should use domain language.

## Security Implications

Model security-sensitive invariants—such as ownership, approval limits, and state transitions—in the appropriate domain boundary. Keep authentication mechanisms outside the model while passing sufficient trusted identity and authorization context.

## Operational Implications

Tag telemetry with bounded context and business outcome, publish domain events reliably, and define reconciliation for cross-context inconsistency. Context boundaries should align with ownership and incident routing.

## Example Prompts For AI Assistants

```md
Use the Domain-Driven Design Skill to analyze these domain notes. Identify language, invariants, candidate contexts, aggregates, events, uncertainties, tests, and security rules.
```

```md
Review this model for anemic behavior, oversized aggregates, and concepts leaking between contexts. Do not invent domain facts.
```

## Review Checklist

- [ ] Domain language is validated and used consistently.
- [ ] Context and aggregate boundaries protect real invariants.
- [ ] Cross-context translations are explicit.
- [ ] Tests describe domain examples and concurrency risks.
- [ ] Ownership, security rules, and reconciliation are assigned.

## Related Skills

- [Modular Monolith Skill](modular-monolith.md)
- [Event-Driven Architecture Skill](event-driven-architecture.md)
- [Clean Architecture Skill](clean-architecture.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Clean Code Skill](../software-engineering/clean-code.md)

