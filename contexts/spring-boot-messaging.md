# Spring Boot Messaging Project Context

## Scope

Use this context for a Spring Boot 4.x service built around asynchronous commands, events, queues, or streams using Kafka, RabbitMQ, Pulsar, or another supported broker.

## Recommended Architecture

- Treat message contracts as public interfaces with explicit ownership and compatibility rules.
- Separate transport envelopes, application commands/events, and domain objects.
- Assume at-least-once delivery unless the complete platform proves stronger guarantees.
- Use transactional outbox/inbox patterns when database state and message publication must remain consistent.
- Define ordering, partitioning, retry, dead-letter, replay, and retention behavior per message type.

## Folder Structure

```text
src/main/java/com/example/service/
  <feature>/{domain,application,adapter/in/messaging,adapter/out/messaging}
  shared/messaging/{config,envelope,idempotency}
src/test/java/com/example/service/
```

## Preferred Technologies

- Spring Boot 4.x with the broker-specific Spring integration
- Schema-managed JSON, Avro, or Protobuf contracts
- Testcontainers for broker integration and contract tests for producers and consumers
- Micrometer observations with trace-context propagation

## Coding Standards

- Make consumers idempotent and acknowledge only after required work succeeds.
- Validate envelopes, schemas, tenant identifiers, and business invariants.
- Use bounded retries with jitter for transient failures; route poison messages deliberately.
- Never deserialize arbitrary types or trust message headers as authenticated identity.
- Avoid long database transactions and remote calls inside consumer transactions.
- Include stable message identifiers, type, version, timestamp, producer, and correlation metadata.

## Testing Strategy

- Test serialization compatibility, duplicate delivery, ordering assumptions, retries, poison messages, rebalances, broker outages, and replay.
- Run integration tests against the actual broker technology.
- Verify outbox relay and inbox deduplication under process crashes and partial failures.
- Test consumer lag and throughput with realistic payloads.

## Security Considerations

Use TLS and broker authentication, least-privilege topic or queue permissions, schema validation, payload encryption where required, and safe logging. Threat-model forged events, cross-tenant routing, replay, and denial of service.

## Deployment Approach

Roll out consumers before producers when making backward-compatible contract changes. Monitor consumer lag, redelivery, dead-letter volume, processing latency, partition skew, and outbox backlog. Provide safe replay and quarantine procedures.

## Useful Skills To Consult

- [Event-Driven Architecture](../skills/architecture/event-driven-architecture.md)
- [Apache Kafka Platform Context](kafka-platform.md) when Kafka is the selected broker
- [Spring Boot Observability Guidelines](../skills/spring-boot/observability-guidelines.md)
- [Error Handling](../skills/software-engineering/error-handling.md)
- [Secure Coding](../skills/security/secure-coding.md)
- [Testing Pyramid](../skills/software-engineering/testing-pyramid.md)

## AI Assistant Prompts

```text
Apply the Spring Boot Messaging context. Define message ownership and schema, delivery and ordering guarantees, idempotency, outbox/inbox needs, retry and dead-letter policy, replay safety, authorization, telemetry, and broker integration tests.
```

```text
Review this messaging change for contract incompatibility, lost or duplicate messages, unsafe acknowledgements, retry storms, poison-message loops, ordering violations, forged metadata, and missing crash-boundary tests.
```
