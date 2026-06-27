# Technical Design: [System or Change]

| Field | Value |
| --- | --- |
| Status | Draft / In Review / Approved / Implemented |
| Authors | [Names] |
| Reviewers | [Architecture, security, operations, domain] |
| Related spec/RFC/ADR | [Links] |
| Last updated | YYYY-MM-DD |

## Executive Summary

[Summarize the design, principal decision, and expected outcome.]

## Context and Requirements

[Describe current state, business context, constraints, functional requirements, quality attributes, and expected scale.]

## Goals and Non-Goals

### Goals

- [Goal]

### Non-Goals

- [Non-goal]

## Proposed Design

[Explain components, responsibilities, boundaries, and interactions.]

```mermaid
flowchart LR
  A[Caller] --> B[Component]
  B --> C[(Data store)]
  B --> D[Dependency]
```

## Interfaces and Contracts

[Document APIs, events, schemas, compatibility, errors, idempotency, and ownership.]

## Data Design

[Models, ownership, consistency, transactions, migrations, retention, backup, and deletion.]

## Security and Privacy

[Assets, identities, trust boundaries, authorization, secrets, threats, controls, audit, and required approvals.]

## Reliability and Failure Modes

| Failure | Effect | Detection | Recovery |
| --- | --- | --- | --- |
| [Failure] | [Impact] | [Signal] | [Action] |

## Performance and Capacity

[Traffic model, latency budget, bottlenecks, resource estimates, load tests, and scaling triggers.]

## Observability and Operations

[SLOs, metrics, logs, traces, dashboards, alerts, runbooks, deployment, and ownership.]

## Testing Strategy

[Unit, integration, contract, end-to-end, migration, resilience, security, and performance tests.]

## Alternatives and Trade-Offs

| Option | Benefits | Costs | Decision |
| --- | --- | --- | --- |
| [Option] | [Benefits] | [Costs] | [Reason] |

## Delivery and Migration

[Phases, dependencies, compatibility window, validation, canary, rollback, and cleanup.]

## Risks and Open Questions

- Risk: [Risk] — Mitigation: [Action], owner: [Name]
- Question: [Question] — Owner: [Name], due: YYYY-MM-DD
## Related Guidance

- [Templates catalog](README.md)
- [Implementation Plan Guidance](../skills/spec-kit/implementation-plan-guidance.md)
