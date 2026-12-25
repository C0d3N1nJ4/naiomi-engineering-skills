# Transactional Outbox Skill

## Purpose

Design a transactional outbox to commit business changes and pending events atomically in one local database transaction, then relay events reliably with duplicate-safe consumers.

## When To Use This

- Designing a transactional outbox relay for database changes and Kafka publication.
- Handling relay crashes after broker acknowledgement, duplicate event IDs and replay.
- Choosing polling versus change data capture.

## When Not To Use This

- All operations are within one database and no external event is required.
- Atomic cross-resource coordination is explicitly required and supported.

## Core Principles

- Commit the state change and outbox record together.
- Treat relay delivery as at least once unless stronger end-to-end guarantees are proven.
- Use stable event identifiers and aggregate keys; define ordering scope.

## Recommended Practices

- Store event ID, aggregate key, type, schema version, payload and occurrence time.
- Use a bounded polling relay with safe concurrency or an approved CDC connector.
- Mark sent only after acknowledgement; bound retries and alert on backlog age.
- Deduplicate at the consumer in the same local transaction as the business effect where feasible.
- Define retention, schema evolution, replay and privacy controls.

## Common Mistakes

- Publishing before transaction commit can emit rolled-back facts.
- Deleting before broker acknowledgement loses data.
- Assuming producer idempotence makes external side effects exactly once is unsafe.

## Anti-Patterns

- Dual writing database and broker with no recovery protocol.
- Unbounded retry loop on malformed outbox records.

## Example Implementation Guidance

Example: within a local transaction update payment state and insert a PaymentAccepted event with stable event ID. A relay publishes the event using payment ID as key. If the relay crashes after acknowledgement but before marking sent, the record may be published again. The consumer atomically records event ID with its local update; duplicate delivery becomes a no-op. Test rollback, relay interruption, redelivery and backlog recovery.

## Example Prompts For AI Assistants

- Design a transactional outbox for this service. Specify the schema, relay concurrency, acknowledgement boundary, idempotency and operational recovery.
- Review crash windows and test duplicate deliveries, rollback and ordering for each aggregate.

## Review Checklist

- [ ] State change and outbox insert share one local transaction.
- [ ] Relay acknowledges before marking published.
- [ ] Consumer effects and deduplication are coordinated.
- [ ] Backlog, replay and retention policies are defined.

## Related Skills

- [Event-Driven Architecture](../architecture/event-driven-architecture.md)
- [Idempotency](../api-design/idempotency.md)
- [Saga Pattern](saga-pattern.md)

## References

- [Transactional outbox pattern](https://microservices.io/patterns/data/transactional-outbox.html)
- [Debezium outbox event router](https://debezium.io/documentation/reference/stable/transformations/outbox-event-router.html)
