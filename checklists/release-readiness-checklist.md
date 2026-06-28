# Release Readiness Checklist

Use for the specific release scope; record links rather than duplicating evidence.

## Scope and Quality

- [ ] Release contents, owners, target environments, and schedule are fixed and communicated.
- [ ] Acceptance criteria and required automated/manual tests pass.
- [ ] Known defects are triaged with explicit risk acceptance.
- [ ] Compatibility and supported client/dependency versions are verified.

## Data and Configuration

- [ ] Schema/data migrations are backward-compatible, rehearsed, and observable.
- [ ] Configuration and feature flags have validated defaults and owners.
- [ ] Secrets and certificates are available, scoped, and not near expiry.
- [ ] Backup or repair procedures exist for affected data.

## Security and Compliance

- [ ] Security, privacy, dependency, artifact, and license checks pass.
- [ ] New permissions, endpoints, data flows, and exceptions are approved.
- [ ] Release artifacts are immutable and traceable to reviewed source.

## Operations

- [ ] Dashboards, alerts, logs, traces, and health checks cover changed behavior.
- [ ] Capacity and downstream dependencies can support rollout.
- [ ] Runbooks, support documentation, and on-call briefing are current.
- [ ] Maintenance window and stakeholder/customer communication are prepared if needed.

## Deployment and Rollback

- [ ] Deployment order, canary/cohort, verification, and stop conditions are explicit.
- [ ] Rollback is compatible with migrations and has been tested proportionately.
- [ ] Decision maker and communication channel are identified.
- [ ] Post-release monitoring duration and owner are assigned.

## Go/No-Go

- Decision: Go / Conditional go / No-go
- Decision owner/date: [Name, YYYY-MM-DD]
- Conditions or blockers: [Links]
- Post-release review: [Date/link]

## Related Guidance

- [Checklists catalog](README.md)
- [Definition of Done](../skills/spec-kit/definition-of-done.md)
