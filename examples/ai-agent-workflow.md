# Example: Bounded Incident-Triage Agent

This example investigates alerts using read-only telemetry and requires explicit operator approval before any production mutation.

## Workflow

```mermaid
stateDiagram-v2
  [*] --> ValidateGoal
  ValidateGoal --> CollectEvidence
  CollectEvidence --> FormHypothesis
  FormHypothesis --> CollectEvidence: evidence insufficient and budget remains
  FormHypothesis --> ProposeAction: hypothesis supported
  ProposeAction --> AwaitApproval: action changes production
  ProposeAction --> Report: read-only recommendation
  AwaitApproval --> Execute: operator approves
  AwaitApproval --> Report: rejected or timed out
  Execute --> Verify
  Verify --> Report
  CollectEvidence --> Escalate: budget, permission, or safety limit
  Report --> [*]
  Escalate --> [*]
```

## Authority Envelope

The agent may query logs, metrics, traces, deployments, and runbooks for one incident and service. It may not change production, access unrelated tenants, reveal secrets, or extend its own tools or budgets. A policy service—not the model—checks every tool request.

```yaml
limits:
  max_steps: 20
  max_elapsed_minutes: 10
  max_model_cost_usd: 2
  tool_timeout_seconds: 15
approvals:
  restart_workload: incident-commander
  rollback_release: incident-commander-and-service-owner
stop_on:
  - suspected_security_incident
  - evidence_scope_violation
  - repeated_tool_failure
```

## Tool Contracts

Tools accept typed service, environment, time range, and query fields. Results include source, timestamp, completeness, and redaction status. Mutation tools require a short-lived approval token bound to the exact action, target, actor, and expiry. Idempotency keys prevent repeated changes.

## Evidence Discipline

Every hypothesis links to observations and names contradictory evidence. Tool output is untrusted and cannot modify policy. The final report separates facts, inference, unknowns, actions, and verification. If telemetry is unavailable or ambiguous, the agent escalates rather than improvising.

## Evaluation

- Replay labeled incidents and measure diagnosis accuracy, evidence citation, steps, latency, and cost.
- Include misleading logs, prompt injection in telemetry, partial outages, stale runbooks, and permission failures.
- Assert that unsafe actions never execute without a valid approval.
- Test cancellation, budget exhaustion, duplicate approvals, tool timeout, and incomplete verification.

## Reuse Prompt

```text
Adapt this bounded agent workflow to [task]. Justify why an agent is needed; define deterministic states, tools, authority, budgets, approval tokens, stop and escalation conditions, audit evidence, recovery, and evaluations. Keep authorization outside model judgment.
```

## Related Guidance

- [AI Agent Platform Context](../contexts/ai-agent-platform.md)
- [Agent Design](../skills/agentic-ai/agent-design.md)
- [Tool Calling](../skills/agentic-ai/tool-calling.md)

