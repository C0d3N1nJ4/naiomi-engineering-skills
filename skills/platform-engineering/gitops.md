# GitOps Skill

## Purpose

Use GitOps to manage declarative, versioned deployment state with an automated pull-based reconciliation controller, auditable promotion and drift detection.

## When To Use This

- Designing GitOps reconciliation with Argo CD or Flux.
- Managing desired state, environment promotion and configuration drift.
- Planning rollback and emergency changes in a reconciled environment.

## When Not To Use This

- A small application uses a simpler approved release pipeline without reconciliation needs.
- Managing imperative database migrations without a safe declarative lifecycle.

## Core Principles

- A versioned desired-state source is authoritative for managed resources.
- Controllers pull and continuously reconcile desired state.
- Changes and drift must be observable and recoverable.

## Recommended Practices

- Separate source builds from deployment declarations; promote immutable image digests.
- Protect desired-state repositories and enforce environment review policies.
- Use narrowly scoped controller identities; keep plaintext secrets out of Git.
- Define reconciliation health, dependency ordering, pruning and deletion policies.
- Use a documented break-glass process with time limits and reconciliation back to reviewed state.
- Treat application rollback and data rollback separately; verify compatibility of prior artifacts.

## Common Mistakes

- Running kubectl apply from CI plus a controller creates competing ownership.
- Enabling automatic pruning without understanding shared resources risks deletion.
- Reverting Git does not undo irreversible schema changes.

## Anti-Patterns

- Changing production resources manually and leaving the drift unmanaged.
- Giving a central controller unrestricted access to every cluster and namespace.

## Example Implementation Guidance

Example: CI publishes the tested API image digest. A promotion PR changes the development overlay, and the controller observes the merged desired state and reconciles it. Health checks verify the deployment. Production promotion uses the same digest with review. If the rollout fails, revert the declaration after checking migration compatibility and confirm convergence.

## Example Prompts For AI Assistants

- Design GitOps promotion and reconciliation for this service, including ownership, image digests, drift monitoring, pruning and rollback.
- Review Argo CD or Flux configuration for controller scope, secret handling and emergency change recovery.

## Review Checklist

- [ ] Desired state and managed resource ownership are explicit.
- [ ] Promotion is auditable and uses immutable artifacts.
- [ ] Reconciliation health and drift are monitored.
- [ ] Rollback and deletion risks are handled.

## Related Skills

- [Kubernetes](kubernetes.md)
- [GitHub Actions](github-actions.md)
- [Terraform](terraform.md)

## References

- [OpenGitOps principles](https://opengitops.dev/)
