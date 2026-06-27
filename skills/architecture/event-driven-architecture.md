# Event-Driven Architecture Skill

## Purpose

Help humans and AI assistants design systems whose components communicate through facts about state changes.

## When To Use This

Use this skill for asynchronous workflows, fan-out consumers, temporal decoupling, stream processing, or integrations that tolerate eventual consistency.

## When Not To Use This

Do not use it when an immediate consistent answer is required, event infrastructure cannot be operated reliably, or a direct call is clearer and sufficient.

## Core Principles

- Events are immutable facts, not disguised commands.
- Delivery is usually at least once; consumers must be idempotent.
- Producers own schemas and consumers own reactions.

## Trade-Offs

Events improve decoupling, scalability, and extensibility but reduce flow visibility, introduce eventual consistency, complicate debugging, and require schema and broker operations.

## Recommended Practices

- Name events in past tense and define stable schemas.
- Publish transactionally with an outbox where database state and events must agree.
- Carry event identity, occurrence time, correlation, and causation metadata.
- Define ordering, retry, dead-letter, replay, and retention semantics.

```mermaid
sequenceDiagram
  participant P as Producer
  participant D as Database
  participant B as Broker
  participant C as Consumer
  P->>D: Commit state + outbox
  D-->>B: Relay event
  B-->>C: Deliver event
  C->>C: Deduplicate and handle
```

## Common Mistakes

- Assuming exactly-once business processing.
- Breaking consumers with incompatible schema changes.
- Treating a dead-letter queue as permanent storage.

## Anti-Patterns

- Event payloads that expose internal database models.
- Hidden request/response workflows built on topics.
- Dual writes without a consistency mechanism.

## Example Implementation Guidance

For `OrderPlaced`, document its business meaning, owner, schema, sensitive fields, ordering key, consumers, retention, and compatibility policy. Use an outbox, make handlers idempotent, and provide replay-safe recovery.

## Testing Implications

Unit-test producers and handlers, schema/contract-test events, integration-test broker configuration and outbox relay, and test duplicates, reordering, poison messages, replay, and consumer downtime.

## Security Implications

Authorize producers and consumers per topic, encrypt transport and storage, minimize payload data, validate schemas, and audit access. Retention and replay can prolong exposure of personal or secret data.

## Operational Implications

Monitor publish failures, consumer lag, age, throughput, retries, dead letters, and schema errors. Assign topic ownership, capacity limits, replay procedures, and runbooks before production use.

## Example Prompts For AI Assistants

```md
Apply the Event-Driven Architecture Skill to design this event flow. Include semantics, schema evolution, idempotency, ordering, security, tests, observability, and recovery.
```

```md
Review this event design for dual writes, disguised commands, sensitive data, and unsafe replay behavior.
```

## Review Checklist

- [ ] Events express owned, immutable business facts.
- [ ] Publication and consumption handle duplicates and failures.
- [ ] Schemas evolve compatibly and minimize sensitive data.
- [ ] Replay, retention, lag, and dead letters are operationally owned.
- [ ] Tests cover asynchronous failure modes.

## Related Skills

- [Event Sourcing Skill](event-sourcing.md)
- [CQRS Skill](cqrs.md)
- [Microservices Architecture Skill](microservices.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Observability Skill](../software-engineering/observability.md)

