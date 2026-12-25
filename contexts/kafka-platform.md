# Apache Kafka Platform Context

## Scope

Use this context for systems that publish, store, consume, or process durable event streams with Apache Kafka. It is framework-neutral and applies to self-managed and managed Kafka platforms. Treat organizational platform standards, data classifications, and established topic contracts as authoritative.

## Recommended Architecture

- Treat topics and event schemas as durable public interfaces with explicit owners and compatibility policies.
- Separate business events, commands, integration events, and change-data-capture records; do not use one generic topic for unrelated contracts.
- Choose record keys from the required ordering and co-location boundary. Kafka guarantees ordering within a partition, not across a topic.
- Size partition counts from throughput, consumer parallelism, recovery time, and key distribution; increasing them can change key-to-partition assignment.
- Assume at-least-once processing and make consumers idempotent unless an end-to-end exactly-once design is justified and verified.
- Use an outbox or change-data-capture pattern when database state and event publication must remain consistent.
- Define retention, compaction, replay, deletion, and disaster-recovery requirements before production use.

## Resource Organization

```text
kafka/
  contracts/<domain>/<event>/<version>.{avsc,json,proto}
  topics/<environment>.yaml
  acls/<application>.yaml
  connectors/<connector>.yaml
  streams/<application>/
  runbooks/{consumer-lag,replay,broker-recovery}.md
```

Keep application-specific producer and consumer code in the owning application repository. Keep centrally managed topic, schema, ACL, and connector declarations in the platform's infrastructure repository.

## Preferred Technologies

- A currently supported Apache Kafka release or a managed service with documented compatibility
- KRaft-based clusters for current Kafka deployments
- Avro, Protobuf, or JSON Schema with a schema registry and enforced compatibility
- Kafka Connect for supported data movement and Kafka Streams for Kafka-native stream processing
- Infrastructure as code for topics, quotas, ACLs, connectors, and platform configuration

## Topic and Contract Standards

- Use stable, documented naming conventions that encode domain and purpose without encoding transient deployment details.
- Give every topic an owner, description, data classification, schema policy, retention policy, partition strategy, and service-level objective.
- Include a stable event identifier, event type, schema version, occurrence time, producer identity, correlation metadata, and domain payload.
- Keep business identity in the key when events for that identity require ordering.
- Prefer additive schema evolution. Never silently reuse a field with different semantics.
- Do not put mutable authorization decisions, credentials, or unnecessary personal data in headers or payloads.
- Use log compaction only when records represent the latest value by key and tombstone behavior is understood.

## Producer Standards

- Set acknowledgements, retries, delivery timeout, compression, and batching deliberately.
- Keep idempotent production enabled and use a stable key where ordering matters.
- Treat successful broker acknowledgement as persistence to Kafka, not successful downstream processing.
- Bound message size and avoid using Kafka as blob storage; store large objects externally and publish references.
- Handle asynchronous send failures and expose delivery-failure metrics.
- Use Kafka transactions only when atomic Kafka writes or read-process-write semantics are genuinely required.

## Consumer Standards

- Use a unique consumer group for each independent logical subscription.
- Make processing idempotent using event identifiers, business keys, or durable inbox state.
- Commit offsets only after required side effects succeed; understand the duplicate or loss window of the chosen commit strategy.
- Keep polling responsive and align processing time with consumer liveness settings.
- Use bounded retries with backoff and jitter. Quarantine poison records with enough context for diagnosis and controlled replay.
- Treat rebalances, duplicate delivery, missing records, and out-of-order records across partitions as normal operating conditions.
- Do not rely on topic retention as a permanent business archive unless it is explicitly governed as one.

## Stream Processing and Connect

- Define event-time, processing-time, window, grace-period, late-data, and state-retention behavior explicitly.
- Plan for repartition topics, changelogs, state restoration, and application reset procedures.
- Validate connector delivery semantics, source offsets, delete propagation, schema evolution, and error handling.
- Isolate connector permissions and capacity; a connector is production code even when configured rather than compiled.

## Testing Strategy

- Test contracts for backward and forward compatibility according to the declared policy.
- Run integration tests against a real Kafka broker, preferably with Testcontainers or an equivalent ephemeral environment.
- Cover duplicate delivery, rebalances, partition loss, broker unavailability, retries, poison records, schema evolution, and replay.
- Test key distribution and ordering using realistic data.
- Verify outbox, inbox, transactions, and offset behavior at crash boundaries.
- Load-test throughput, end-to-end latency, consumer lag recovery, and state restoration.

## Security Considerations

- Encrypt traffic with TLS and authenticate clients with an approved SASL mechanism or mutual TLS.
- Apply least-privilege ACLs separately to producers, consumers, consumer groups, transactional IDs, topics, and cluster operations.
- Isolate administrative identities and rotate credentials without downtime.
- Protect schema registries, Connect APIs, and management tooling as part of the same trust boundary.
- Classify data, minimize sensitive fields, control retention, encrypt storage where required, and redact payloads from logs.
- Apply quotas and limits to reduce noisy-neighbor and denial-of-service risk.

## Operations and Deployment

- Use replication and minimum in-sync replica settings appropriate to the durability objective.
- Spread replicas across failure domains and continuously test broker and zone failure behavior.
- Monitor broker availability, under-replicated and offline partitions, controller health, disk and network saturation, request latency, produce errors, consumer lag, rebalance frequency, and dead-letter volume.
- Alert on lag relative to business freshness objectives rather than using one global threshold.
- Make topic changes, partition increases, reassignments, upgrades, certificate rotation, replay, and disaster recovery runbook-driven.
- Back up configuration and critical metadata, and prove recovery through exercises.

## Useful Skills To Consult

- [Event-Driven Architecture](../skills/architecture/event-driven-architecture.md)
- [API Versioning](../skills/api-design/api-versioning.md)
- [Spring Boot Messaging Context](spring-boot-messaging.md)
- [Observability](../skills/software-engineering/observability.md)
- [Performance Basics](../skills/software-engineering/performance-basics.md)
- [Authentication](../skills/security/authentication.md)
- [Authorization](../skills/security/authorization.md)
- [PII and GDPR](../skills/security/pii-gdpr.md)
- [Testcontainers](../skills/testing/testcontainers.md)
- [Contract Testing](../skills/testing/contract-testing.md)
- [Transactional Outbox](../skills/distributed-systems/transactional-outbox.md)
- [Saga Pattern](../skills/distributed-systems/saga-pattern.md)
- [Apache Kafka](../skills/data-engineering/apache-kafka.md)
- [Data Pipelines](../skills/data-engineering/data-pipelines.md)
- [Data Quality](../skills/data-engineering/data-quality.md)

## AI Assistant Prompts

```text
Apply the Apache Kafka Platform context. Define topic ownership, keys and ordering, partitions, schemas and compatibility, retention or compaction, delivery semantics, idempotency, offset handling, retry and quarantine behavior, replay, security, observability, and failure tests. Mark assumptions and distinguish Kafka guarantees from application guarantees.
```

```text
Review this Kafka design for hot partitions, incorrect ordering assumptions, contract incompatibility, message loss or duplication windows, unsafe offset commits, retry storms, unbounded lag, excessive data retention, weak ACLs, and missing replay or disaster-recovery procedures.
```
