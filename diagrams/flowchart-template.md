# Mermaid Flowchart Template

Use this for decisions, processing stages, and exception paths. Each decision should have labeled exits and every terminal state should be explicit.

```mermaid
flowchart TD
  Start([Start: [trigger]]) --> Validate{Input and identity valid?}
  Validate -->|No| Reject[Return safe validation/auth error]
  Validate -->|Yes| Authorize{Action authorized?}
  Authorize -->|No| Deny[Return denial and audit]
  Authorize -->|Yes| Process[Perform [bounded operation]]
  Process --> Result{Outcome}
  Result -->|Success| Persist[Persist state / publish event]
  Result -->|Retryable failure| Retry{Retry budget remains?}
  Retry -->|Yes| Process
  Retry -->|No| Escalate[Record failure and escalate]
  Result -->|Permanent failure| Compensate[Compensate or safely stop]
  Persist --> Done([Success])
  Deny --> End([End])
  Reject --> End
  Escalate --> End
  Compensate --> End
```

Avoid crossing lines and unlabeled diamonds. Distinguish current behavior from proposed behavior with subgraphs or separate diagrams rather than color alone.
## Related Guidance

- [Diagram catalog](../INDEX.md#diagrams)
- [Engineering Skills](../skills/README.md)
