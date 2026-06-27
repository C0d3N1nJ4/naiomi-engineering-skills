# Mermaid Sequence Diagram Template

Use this template to show ordered interactions, trust boundaries, failures, and recovery for one scenario. Replace every bracketed placeholder.

```mermaid
sequenceDiagram
  autonumber
  actor User as [Actor]
  participant Client as [Client]
  participant API as [API / inbound adapter]
  participant App as [Application service]
  participant Store as [Data store]
  participant Dependency as [External dependency]

  User->>Client: [Intent]
  Client->>API: [Request + identity + correlation ID]
  API->>API: Validate and authenticate
  API->>App: [Validated command]
  App->>App: Authorize and apply rules
  App->>Store: [Read/write with transaction semantics]
  Store-->>App: [Result]
  App->>Dependency: [Bounded call with timeout]
  alt Dependency succeeds
    Dependency-->>App: [Success result]
    App-->>API: [Use-case result]
    API-->>Client: [Success response]
  else Dependency fails or times out
    Dependency--xApp: [Typed failure]
    App-->>API: [Safe failure]
    API-->>Client: [Error contract]
  end
```

Include only interactions needed to explain the scenario. Label protocol, identity, transaction, timeout, retry, idempotency, and asynchronous boundaries when relevant. Use `opt`, `alt`, `loop`, and `par` sparingly.
## Related Guidance

- [Diagram catalog](../INDEX.md#diagrams)
- [Engineering Skills](../skills/README.md)
