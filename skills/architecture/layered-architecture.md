# Layered Architecture Skill

## Purpose

Help humans and AI assistants organize a system into ordered presentation, application, domain, and infrastructure concerns.

## When To Use This

Use this skill for conventional business applications, clear request/response workflows, teams needing familiar boundaries, or systems where independent deployment is unnecessary.

## When Not To Use This

Do not use it for ultra-low-latency paths, highly asynchronous domains, or when layers would only wrap CRUD calls without adding a useful boundary.

## Core Principles

- Dependencies point toward more stable business rules.
- Each layer has a distinct responsibility and public contract.
- Bypass a layer only through an explicit architectural decision.

## Trade-Offs

Layers are easy to explain, test, and replace, but add mapping and indirection. Strict layering protects boundaries but can create pass-through code; relaxed layering is simpler but erodes isolation.

## Recommended Practices

- Group code by feature within layers when this improves ownership.
- Keep transport and persistence models out of domain logic.
- Define transaction boundaries in the application layer.
- Enforce dependency rules with build modules or architecture tests.

```mermaid
flowchart TD
  UI[Presentation] --> APP[Application]
  APP --> DOMAIN[Domain]
  APP --> INFRA[Infrastructure]
  INFRA --> DOMAIN
```

## Common Mistakes

- Putting business decisions in controllers or repositories.
- Creating cyclic dependencies between layers.
- Adding one-to-one layers that provide no abstraction.

## Anti-Patterns

- A shared `utils` layer used by everything.
- Domain objects coupled to HTTP, ORM, or framework APIs.
- Reaching directly from presentation into persistence.

## Example Implementation Guidance

For an order endpoint, parse and validate transport data in presentation, coordinate the use case and transaction in application, enforce ordering rules in domain, and implement database or message adapters in infrastructure.

## Testing Implications

Unit-test domain rules without frameworks, test application orchestration with boundary fakes, integration-test persistence and transport mappings, and reserve end-to-end tests for critical flows.

## Security Implications

Authenticate at the transport boundary, authorize use cases in the application layer, and enforce domain invariants regardless of caller. Validate untrusted input before conversion and keep secrets in infrastructure configuration.

## Operational Implications

Deploying as one unit simplifies releases and tracing. Add telemetry at layer boundaries without logging the same event repeatedly; monitor use-case latency, failures, database calls, and external dependencies.

## Example Prompts For AI Assistants

```md
Apply the Layered Architecture Skill to place this feature's responsibilities, dependencies, transaction boundary, tests, and security checks.
```

```md
Review this code for layer violations and unnecessary pass-through abstractions. Suggest the smallest safe correction.
```

## Review Checklist

- [ ] Dependencies point toward business rules.
- [ ] Layer boundaries add meaningful separation.
- [ ] Transactions, authorization, and validation have explicit owners.
- [ ] Tests cover domain behavior and real adapters.
- [ ] Operational signals cover critical boundaries.

## Related Skills

- [Hexagonal Architecture Skill](hexagonal-architecture.md)
- [Clean Architecture Skill](clean-architecture.md)
- [Modular Monolith Skill](modular-monolith.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Testing Pyramid Skill](../software-engineering/testing-pyramid.md)

