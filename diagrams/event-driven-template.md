# Mermaid Event-Driven Architecture Template

Use this template to show event ownership, schemas, topics, consumers, delivery semantics, retries, dead letters, and reconciliation.

```mermaid
flowchart LR
  Command["[Command/API request]"] --> Producer["[Owning service]"]
  Producer --> DB[("Owned database")]
  Producer --> Outbox[("Transactional outbox")]
  Relay["Outbox relay"] --> Outbox
  Relay -->|publish [EventName vN]| Topic[("[Topic / stream]")]

  Topic --> ConsumerA["[Consumer A]"]
  Topic --> ConsumerB["[Consumer B]"]
  ConsumerA --> InboxA[("Idempotency / inbox")]
  ConsumerB --> InboxB[("Idempotency / inbox")]
  ConsumerA -->|retry with backoff| Retry[("Retry topic")]
  Retry --> ConsumerA
  ConsumerA -->|poison message| DLQ[("Dead-letter topic")]
  DLQ --> Triage["Operator triage / replay"]

  Schema["Schema registry<br/>compatibility policy"] -.-> Relay
  Schema -.-> ConsumerA
  Schema -.-> ConsumerB
  Reconcile["Reconciliation job"] -.-> DB
  Reconcile -.-> ConsumerA
```

Document event meaning, owner, stable identifier, partition key, ordering scope, compatibility, retention, delivery guarantee, duplicate handling, replay safety, privacy, and observability. Events describe facts; avoid using them as undocumented remote commands.
## Related Guidance

- [Event-Driven Architecture](../skills/architecture/event-driven-architecture.md)
- [Enterprise Integration Context](../contexts/enterprise-integration.md)
