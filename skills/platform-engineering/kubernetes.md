# Kubernetes Skill

## Purpose

Design and review Kubernetes workloads, including deployments, readiness/liveness/startup probes, resource sizing, scheduling, rolling updates and workload security.

## When To Use This

- Creating a Kubernetes Deployment, Service, workload manifest or Helm values.
- Debugging pod readiness, resource requests, rollout and restart behavior.
- Designing resilient workload placement and scoped access.

## When Not To Use This

- A managed container service can satisfy requirements with less operational burden.
- Building container image layers rather than orchestrating workloads.

## Core Principles

- Declare desired state and use controllers to reconcile it.
- Treat pods as replaceable and design storage intentionally.
- Separate process liveness, traffic readiness and initialization.

## Recommended Practices

- Choose Deployment, StatefulSet, Job or CronJob for the workload semantics.
- Set resource requests from measured demand and limits where appropriate; consider CPU throttling and memory pressure.
- Configure probes for their distinct functions; avoid liveness checks that restart healthy processes during dependency outages.
- Use scoped service accounts, restricted security contexts, NetworkPolicies where enforced, and protected secrets.
- Choose rollout strategy, disruption tolerance and topology spread with capacity and availability objectives in mind.
- Test graceful termination, traffic draining, node loss, rollback and compatible data migrations.

## Common Mistakes

- Using readiness and liveness interchangeably can cause restart storms.
- Setting CPU and memory values by guesswork can starve workloads.
- A PodDisruptionBudget does not protect against every involuntary failure.

## Anti-Patterns

- Giving workloads cluster-admin to resolve permissions.
- Using mutable image tags plus manual pod deletion as a release strategy.

## Example Implementation Guidance

Example: deploy a stateless API using a Deployment and Service. Use an immutable image, measured resource requests, startup probe for slow initialization, readiness to control traffic, and a process-level liveness probe. Verify two replicas can roll forward with available capacity; drain requests on termination and validate rollback against schema compatibility.

## Example Prompts For AI Assistants

- Review Kubernetes manifests for workload kind, probes, resource sizing, least privilege and rollout risks.
- Diagnose an unhealthy deployment using events, pod status, logs and metrics; propose the smallest safe change.

## Review Checklist

- [ ] Workload type, resource requirements and health semantics are justified.
- [ ] Workload permissions and network boundaries are scoped.
- [ ] Rollout, disruption and graceful termination behavior are tested.
- [ ] Manifest validation matches the target Kubernetes version.

## Related Skills

- [Docker](docker.md)
- [GitOps](gitops.md)
- [Kubernetes Microservice Context](../../contexts/kubernetes-microservice.md)

## References

- [Kubernetes probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/)
- [Kubernetes resource management](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/)
