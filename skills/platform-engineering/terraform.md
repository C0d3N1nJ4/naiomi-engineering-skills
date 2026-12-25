# Terraform Skill

## Purpose

Design Terraform infrastructure as code with reusable modules, protected remote state, locking, reviewed plans and controlled applies.

## When To Use This

- Creating Terraform modules, provider configuration or infrastructure plans.
- Managing Terraform state, imports, drift, replacement and environment boundaries.
- Reviewing infrastructure changes before deployment.

## When Not To Use This

- Managing application source or runtime service configuration only.
- An existing supported infrastructure controller owns the same resources.

## Core Principles

- Declare ownership clearly; avoid competing controllers for one resource.
- State and plan artifacts are sensitive operational records.
- Review destructive changes explicitly and separate plan from authorized apply.

## Recommended Practices

- Pin Terraform/provider compatibility and commit the dependency lockfile for root configurations.
- Use scoped modules, typed inputs and meaningful outputs; keep environment differences explicit.
- Use an approved encrypted remote backend with access control, recovery and locking where supported.
- Use short-lived credentials and constrain infrastructure permissions.
- Run fmt, validate, policy checks and reviewed plans; apply the approved plan in the authorized context.
- Use imports or moved declarations for controlled adoption and refactoring; test backups and recovery before destructive migrations.

## Common Mistakes

- Marking a value sensitive hides display but does not guarantee omission from state.
- Sharing one state across unrelated environments increases blast radius.
- Blindly applying a stale or unreviewed plan risks replacing resources.

## Anti-Patterns

- Committing terraform.tfstate or plan artifacts to Git.
- Running force-unlock or destroy without validating ownership, state and authorization.

## Example Implementation Guidance

Example: provision a development Cloud Run service and its runtime identity from a reusable module. Store state in a protected backend scoped to the environment. CI validates configuration and produces a secured plan; an authorized deployment job applies the reviewed change. For production database replacement, require a separate migration and recovery decision rather than accepting a routine infrastructure diff.

## Example Prompts For AI Assistants

- Review this Terraform plan for replacement risk, sensitive state, IAM scope, module boundaries and migration safety.
- Design a Terraform module and pipeline with environment isolation, protected state and reviewed applies.

## Review Checklist

- [ ] State backend, locking and access controls are defined.
- [ ] Provider versions and dependency lockfile are maintained.
- [ ] Plans are reviewed and destructive changes require explicit decisions.
- [ ] Drift, import and recovery procedures have owners.

## Related Skills

- [Google Cloud](google-cloud.md)
- [GitHub Actions](github-actions.md)
- [Secrets Management](../security/secrets-management.md)

## References

- [Terraform sensitive data](https://developer.hashicorp.com/terraform/language/manage-sensitive-data)
- [Terraform state](https://developer.hashicorp.com/terraform/language/state)
