# Production Readiness Checklist

Complete before exposing a new or materially changed production workload.

## Ownership and Service Definition

- [ ] Service owner, on-call route, repository, dependencies, and criticality are recorded.
- [ ] SLOs/SLIs and user-impact measures are defined.
- [ ] Support, incident severity, and escalation paths are understood.

## Reliability

- [ ] Timeouts, retries, idempotency, circuit breaking, and backpressure have explicit owners.
- [ ] Health checks distinguish liveness and readiness.
- [ ] Partial failure, dependency outage, degradation, and recovery are tested.
- [ ] Backups and restoration meet RPO/RTO and have recent evidence.

## Capacity and Performance

- [ ] Load model, quotas, limits, and scaling triggers are documented.
- [ ] Performance tests represent expected and peak traffic.
- [ ] Resource exhaustion and downstream saturation are bounded.
- [ ] Cost estimate and budget alerts exist.

## Security and Data

- [ ] Threat/security/privacy reviews are complete.
- [ ] Identities, authorization, secrets, encryption, retention, and audit are production-ready.
- [ ] Migrations and data repair/reconciliation procedures are safe.

## Observability

- [ ] Dashboards cover traffic, errors, latency, saturation, dependencies, and business outcomes.
- [ ] Alerts are actionable, routed, and tested.
- [ ] Logs/traces correlate requests without exposing sensitive data.

## Delivery and Operations

- [ ] CI/CD, artifact provenance, configuration validation, and environment parity are established.
- [ ] Deployment is staged and backward-compatible where required.
- [ ] Rollback triggers and procedure are tested.
- [ ] Runbooks cover common failures and privileged procedures.
- [ ] Launch monitoring, change communication, and post-launch review are scheduled.

## Approval

- Launch owner: [Name]
- Decision/date: [Go / Conditional go / No-go, YYYY-MM-DD]
- Conditions: [Links]

## Related Guidance

- [Checklists catalog](README.md)
- [Observability](../skills/software-engineering/observability.md)
