# Enterprise Integration Project Context

## Scope

Use this context for connecting enterprise systems through APIs, messages, files, events, or managed integration platforms while preserving contracts, auditability, and operational control.

## Recommended Architecture

- Put canonical concepts at deliberate boundaries; do not force one enterprise-wide model everywhere.
- Separate transport adapters, validation, mapping, orchestration, and domain-facing ports.
- Prefer asynchronous messaging for decoupling where eventual consistency is acceptable.
- Use correlation, idempotency, replay, dead-letter handling, reconciliation, and explicit delivery semantics.
- Keep systems of record and data ownership unambiguous.

## Folder Structure

```text
integrations/<flow-name>/
  contracts/{source,target,canonical}
  src/{adapter,mapping,orchestration,validation}
  tests/{unit,contract,integration,reconciliation}
  config/
  deploy/
  runbooks/
schemas/
docs/{data-lineage,interface-catalog,decisions}
```

Adapt this layout to an integration platform while retaining version-controlled contracts, mappings, tests, and operational documentation.

## Preferred Technologies

- OpenAPI, AsyncAPI, Protobuf, JSON Schema, Avro, or XML Schema as appropriate
- Managed messaging/streaming and integration platforms where organizationally supported
- Schema registry and contract testing
- Workflow orchestration for long-running, stateful processes
- Managed file transfer for unavoidable batch interfaces
- Centralized secrets, telemetry, audit, and data-lineage tooling

## Coding Standards

- Validate at ingress and make transformations deterministic and versioned.
- Preserve original message identity and add correlation and causation identifiers.
- Define ordering, duplicate, retry, timeout, poison-message, and partial-failure behavior.
- Keep credentials, endpoints, and environment configuration externalized.
- Use structured errors and redact protected data from logs and dead-letter stores.
- Document timezone, encoding, precision, locale, and null semantics.

## Testing Strategy

- Unit-test mappings and validation with representative golden datasets.
- Contract-test producers and consumers and verify schema compatibility.
- Integration-test retries, duplicates, ordering, timeouts, dead letters, replay, reconciliation, and dependency outages.
- Test volume, latency, batch windows, disaster recovery, and migration where business-critical.
- Use masked or synthetic test data and verify audit and lineage evidence.

## Security Considerations

- Authenticate workloads and authorize each interface with least privilege.
- Encrypt data in transit and at rest and manage keys and certificates centrally.
- Classify data and enforce minimization, residency, retention, deletion, masking, and audit requirements.
- Validate files and payloads against injection, entity expansion, decompression, and malware threats.
- Protect queues, topics, dead-letter stores, backups, and operational consoles.

## Deployment Approach

Version contracts and mappings, deploy backward-compatible consumers before producers, and use parallel runs or strangler migration for critical flows. Provide replay-safe rollback, reconciliation, cutover criteria, dependency coordination, monitoring, alerting, runbooks, and named operational ownership.

## Useful Skills To Consult

- [Event-Driven Architecture](../skills/architecture/event-driven-architecture.md)
- [API-First Design](../skills/architecture/api-first-design.md)
- [REST API Design](../skills/api-design/rest-api-design.md)
- [gRPC Guidelines](../skills/api-design/grpc-guidelines.md)
- [Idempotency](../skills/api-design/idempotency.md)
- [Error Handling](../skills/software-engineering/error-handling.md)
- [Observability](../skills/software-engineering/observability.md)
- [PII and GDPR](../skills/security/pii-gdpr.md)
- [Contract Testing](../skills/testing/contract-testing.md)
- [Transactional Outbox](../skills/distributed-systems/transactional-outbox.md)
- [Saga Pattern](../skills/distributed-systems/saga-pattern.md)
- [Distributed Transactions](../skills/distributed-systems/distributed-transactions.md)
- [Data Modelling](../skills/data-engineering/data-modelling.md)
- [Data Quality](../skills/data-engineering/data-quality.md)
- [Architecture Governance](../skills/engineering-leadership/architecture-governance.md)
- [Technical Strategy](../skills/engineering-leadership/technical-strategy.md)

## AI Assistant Prompts

```text
Apply the Enterprise Integration context to this interface. Identify systems of record and ownership, define versioned contracts and mappings, delivery/order/duplicate semantics, idempotency, retry and dead-letter behavior, reconciliation, security, lineage, telemetry, deployment order, rollback, and contract/integration tests.
```

```text
Review this integration for ambiguous ownership, lossy transformations, schema incompatibility, duplicate side effects, poison-message loops, sensitive data in logs or dead letters, missing reconciliation, unsafe cutover, and gaps in operational ownership.
```

