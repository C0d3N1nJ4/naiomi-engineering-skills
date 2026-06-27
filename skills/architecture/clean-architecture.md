# Clean Architecture Skill

## Purpose

Help humans and AI assistants protect enterprise and application rules from delivery, storage, and framework details.

## When To Use This

Use this skill for long-lived systems with significant business policy, multiple interfaces, or infrastructure expected to change independently.

## When Not To Use This

Do not use it for small CRUD services, prototypes, or domains whose rules are too uncertain to justify stable inner boundaries.

## Core Principles

- Source dependencies point inward.
- Inner policy defines interfaces needed from outer mechanisms.
- Crossing a boundary requires explicit data translation.

## Trade-Offs

The dependency rule makes policy durable and testable, but increases mappings, files, and onboarding cost. Too many rings can turn simple changes into ceremony.

## Recommended Practices

- Keep entities focused on enterprise invariants.
- Model interactors around user goals rather than tables.
- Put controllers, presenters, gateways, and frameworks outside use cases.
- Enforce dependency direction automatically.

```mermaid
flowchart TD
  F[Frameworks and drivers] --> A[Interface adapters]
  A --> U[Use cases]
  U --> E[Entities]
```

## Common Mistakes

- Treating folder names as architecture while dependencies still point outward.
- Returning ORM or HTTP types from use cases.
- Splitting trivial code among every possible ring.

## Anti-Patterns

- A framework-independent core that imports framework annotations.
- Use cases that are generic repository wrappers.
- Shared models crossing all boundaries unchanged.

## Example Implementation Guidance

For account closure, make the interactor enforce eligibility and coordinate ports. Translate the HTTP request into input data, translate the result through a presenter, and implement persistence and notification gateways outside.

## Testing Implications

Unit-test entities and use cases with simple fakes. Test interface adapters for translation, gateway adapters against real dependencies, and a small set of end-to-end paths for wiring and policy enforcement.

## Security Implications

Outer layers authenticate and normalize input; use cases authorize business actions; entities preserve invariants. Do not allow a delivery mechanism to bypass policy, and keep secret-handling and cryptography behind explicit gateways.

## Operational Implications

Separate policy failures from adapter and dependency failures in telemetry. The architecture does not supply resilience automatically: define timeouts, retry ownership, idempotency, health, and transaction behavior at boundaries.

## Example Prompts For AI Assistants

```md
Apply the Clean Architecture Skill to design this use case. Show dependency direction, boundary data, policy ownership, tests, security, and operational failure handling.
```

```md
Review this module for inward-dependency violations and framework leakage. Prefer the least ceremonial fix.
```

## Review Checklist

- [ ] Dependencies point inward and are enforced.
- [ ] Use cases describe user goals.
- [ ] Boundary models do not leak mechanisms inward.
- [ ] Security policy cannot be bypassed by an adapter.
- [ ] Tests and telemetry distinguish policy from integration failures.

## Related Skills

- [Hexagonal Architecture Skill](hexagonal-architecture.md)
- [Domain-Driven Design Skill](domain-driven-design.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [SOLID Principles Skill](../software-engineering/solid-principles.md)

