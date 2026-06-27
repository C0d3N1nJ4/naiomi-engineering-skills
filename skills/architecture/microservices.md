# Microservices Architecture Skill

## Purpose

Help humans and AI assistants decide whether and how to build independently owned, deployed, and operated services.

## When To Use This

Use this skill when proven business boundaries need independent release or scaling, teams can own production services, and distributed-system costs are justified.

## When Not To Use This

Do not use it to imitate large companies, split a small team’s CRUD application, avoid modular design, or compensate for weak delivery practices.

## Core Principles

- A service owns a business capability and its data.
- Contracts replace shared implementation coupling.
- Teams own build, deployment, reliability, and evolution.

## Trade-Offs

Services enable autonomy, isolation, and targeted scaling. They add network failures, eventual consistency, contract evolution, duplicated platform work, greater attack surface, and harder debugging.

## Recommended Practices

- Start with coarse boundaries and split only with evidence.
- Avoid shared databases; use APIs or events.
- Define timeouts, idempotency, retries with jitter, and circuit breaking deliberately.
- Version contracts compatibly and automate deployment.

```mermaid
flowchart LR
  C[Client] --> G[Gateway]
  G --> O[Orders service]
  G --> A[Accounts service]
  O --> OD[(Orders DB)]
  A --> AD[(Accounts DB)]
  O --> B[(Event broker)]
  B --> A
```

## Common Mistakes

- Producing a distributed monolith with synchronized releases.
- Creating a service per table or entity.
- Treating retries as safe without idempotency.

## Anti-Patterns

- Shared database ownership.
- Long synchronous request chains.
- A service mesh used as a substitute for application semantics.

## Example Implementation Guidance

Before extracting billing, document its capability boundary, data ownership, consumers, consistency requirements, SLO, threat model, and team owner. Introduce a stable contract, migrate traffic incrementally, and preserve rollback.

## Testing Implications

Emphasize service unit and integration tests, consumer-driven or schema contract tests, and dependency simulations. Keep end-to-end tests few; test resilience, duplicate messages, timeouts, partial failure, and backward compatibility.

## Security Implications

Use workload identity, least-privilege authorization, encrypted transport, secret rotation, and defense in depth. Validate every request and event, constrain east-west traffic, and centralize audit visibility without centralizing all policy.

## Operational Implications

Require automated delivery, service ownership, SLOs, tracing, correlated logs, metrics, runbooks, discovery, and safe configuration. Budget for broker, network, schema, incident, and multi-service rollback complexity.

## Example Prompts For AI Assistants

```md
Apply the Microservices Architecture Skill to evaluate this proposed extraction. Include evidence, boundaries, data, contracts, failure modes, security, SLOs, migration, and rollback.
```

```md
Review this service interaction for temporal coupling, unsafe retries, and operational blind spots.
```

## Review Checklist

- [ ] Independent deployment or scaling provides measurable value.
- [ ] Service and data ownership are unambiguous.
- [ ] Contracts evolve compatibly.
- [ ] Partial failure, security, and observability are designed.
- [ ] A team can operate every service it owns.

## Related Skills

- [Modular Monolith Skill](modular-monolith.md)
- [Event-Driven Architecture Skill](event-driven-architecture.md)
- [API-First Design Skill](api-first-design.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Observability Skill](../software-engineering/observability.md)

