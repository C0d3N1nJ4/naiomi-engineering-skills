# Cloud Readiness Checklist

Apply to the target provider and organization platform standards.

## Architecture and Ownership

- [ ] Workload, data, dependencies, regions, environments, and owners are inventoried.
- [ ] Managed services and portability choices reflect requirements and exit risks.
- [ ] Availability zones/regions match continuity requirements.

## Identity, Network, and Security

- [ ] Human and workload access uses centralized identity and least privilege.
- [ ] Static credentials are eliminated or centrally managed and rotated.
- [ ] Network ingress/egress, private connectivity, DNS, certificates, and firewall policy are explicit.
- [ ] Encryption, key ownership, audit logging, and threat review are complete.

## Reliability and Data

- [ ] SLOs, failure domains, timeouts, retries, idempotency, and quotas are defined.
- [ ] Backup, restore, replication, retention, deletion, RPO, and RTO are tested.
- [ ] Provider/region dependency failures have degradation or recovery plans.

## Scalability and Cost

- [ ] Capacity model, autoscaling signals, service limits, and load evidence exist.
- [ ] Resource requests/limits prevent noisy-neighbor failures.
- [ ] Cost allocation, forecasts, budgets, anomaly alerts, and lifecycle policies are configured.

## Delivery and Operations

- [ ] Infrastructure and policy are version-controlled and reviewed.
- [ ] Environments, configuration, artifact promotion, and drift detection are controlled.
- [ ] Metrics, logs, traces, health, dashboards, and alerts are centralized appropriately.
- [ ] Runbooks, on-call access, break-glass procedures, and disaster recovery exercises are ready.

## Governance and Exit

- [ ] Data residency, privacy, compliance, vendor, and support requirements are approved.
- [ ] Resource tagging, ownership, patching, decommissioning, and orphan cleanup are defined.
- [ ] Migration/rollback and material provider-exit constraints are documented.

## Outcome

- Decision: Ready / Conditional / Not ready
- Conditions and evidence: [Links]

## Related Guidance

- [Checklists catalog](README.md)
- [Kubernetes Microservice Context](../contexts/kubernetes-microservice.md)
