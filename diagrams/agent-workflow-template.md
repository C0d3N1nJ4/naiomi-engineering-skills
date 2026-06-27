# Mermaid Agent Workflow Template

Use this state-machine template to put deterministic controls around probabilistic model decisions.

```mermaid
stateDiagram-v2
  [*] --> ValidateGoal
  ValidateGoal --> Observe: goal and authority valid
  ValidateGoal --> Reject: invalid or unauthorized
  Observe --> Decide
  Decide --> ValidateAction
  ValidateAction --> ExecuteTool: policy permits read-only action
  ValidateAction --> AwaitApproval: consequential action
  ValidateAction --> Escalate: forbidden or uncertain
  AwaitApproval --> ExecuteTool: approved token received
  AwaitApproval --> Cancelled: rejected, expired, or cancelled
  ExecuteTool --> Observe: result received and budget remains
  ExecuteTool --> Recover: timeout or partial failure
  Recover --> Observe: safe retry permitted
  Recover --> Escalate: retry budget exhausted
  Decide --> Complete: success criteria met
  Observe --> Escalate: step/time/cost limit reached
  Complete --> [*]
  Reject --> [*]
  Cancelled --> [*]
  Escalate --> [*]
```

Alongside the diagram define tools, schemas, authority, budgets, idempotency, stop conditions, approvals, audit evidence, recovery, and evaluations. Authorization must not depend on model judgment.
## Related Guidance

- [Agent Workflow Example](../examples/ai-agent-workflow.md)
- [Agent Design](../skills/agentic-ai/agent-design.md)
