# Architecture Review Checklist

Record evidence and decisions in the related RFC/ADR. Mark `N/A` with a reason.

## Problem and Fit

- [ ] User/business problem, scope, constraints, and success measures are clear.
- [ ] Current-state evidence and expected scale are documented.
- [ ] Alternatives include a simpler option and explain trade-offs.
- [ ] Reversible decisions remain reversible.

## Boundaries and Contracts

- [ ] Components align with ownership and business capabilities.
- [ ] Dependencies, APIs/events, errors, idempotency, and versioning are explicit.
- [ ] Data ownership, consistency, transactions, retention, and migrations are defined.
- [ ] Coupling, failure propagation, and vendor lock-in are understood.

## Quality Attributes

- [ ] Reliability, availability, latency, throughput, durability, and cost targets are measurable.
- [ ] Capacity assumptions and bottlenecks have evidence.
- [ ] Accessibility, maintainability, and portability needs are addressed.

## Security and Privacy

- [ ] Assets, identities, trust boundaries, and abuse paths are modeled.
- [ ] Least privilege, tenant isolation, secrets, encryption, and audit are designed.
- [ ] Personal/sensitive data is minimized and lifecycle-managed.
- [ ] Residual risks have authorized owners.

## Operations and Delivery

- [ ] SLOs, telemetry, health, alerts, runbooks, and on-call ownership are defined.
- [ ] Partial failure, backup, restoration, and disaster recovery are covered.
- [ ] Migration, compatibility, staged rollout, rollback, and cleanup are feasible.
- [ ] Teams have the skills and capacity to operate the design.

## Validation and Decision

- [ ] Test strategy covers contracts, resilience, security, performance, and migrations.
- [ ] Prototypes/benchmarks answer important uncertainties.
- [ ] Open questions have owners and deadlines.
- Decision: Approved / Approved with conditions / Rework required
- Conditions and ADR: [Links]

## Related Guidance

- [Checklists catalog](README.md)
- [Architecture skills](../skills/architecture/)
