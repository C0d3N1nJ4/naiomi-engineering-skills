# Google Cloud Skill

## Purpose

Design Google Cloud application deployments using Cloud Run, Artifact Registry, Cloud SQL, managed runtime identities and Secret Manager, selecting services based on cost, workload and security requirements.

## When To Use This

- Deploying a containerized service to Google Cloud Run with managed dependencies.
- Choosing between Cloud Run, GKE and other managed execution options.
- Planning cloud IAM, private connectivity, budgets and recovery.

## When Not To Use This

- Another provider is mandated by the project.
- A local or self-hosted application meets the constraints more simply.

## Core Principles

- Prefer the least operationally complex service that meets requirements.
- Separate runtime, deployment and administrative identities.
- Treat cost, data location, backup and recovery as design constraints.

## Recommended Practices

- Choose Cloud Run for supported stateless HTTP or job workloads; evaluate GKE when cluster-level control is required.
- Use separate environment projects as appropriate, scoped service accounts and workload identity federation for approved CI.
- Store images in Artifact Registry, promote digests, inject secrets from Secret Manager and avoid long-lived service account keys.
- Define ingress and egress, database connectivity, connection pool limits and scaling bounds.
- For Cloud SQL, model backups, recovery tests, high availability and capacity costs explicitly.
- Configure budgets and alerts, resource labels, log retention and realistic idle/peak cost estimates; budgets alone do not cap spending.

## Common Mistakes

- Unbounded instance scaling can overwhelm database connections or budgets.
- Public ingress is not equivalent to unrestricted application authorization.
- Assuming serverless makes managed database baseline cost disappear.

## Anti-Patterns

- Using project-owner service accounts to deploy or run workloads.
- Choosing GKE for a simple service without an operational need.

## Example Implementation Guidance

Example: deploy a Spring Boot API image to Cloud Run with a dedicated runtime service account and only required Secret Manager and database access. Scope ingress and authentication to intended callers, set instance bounds against Cloud SQL connection capacity, and confirm backup restoration. Compare development and production cost scenarios before enabling additional capacity.

## Example Prompts For AI Assistants

- Design a cost-conscious Google Cloud deployment for a containerized API and PostgreSQL database. Include Cloud Run, IAM, secrets, scaling, backups and cost assumptions.
- Review a Google Cloud service for excessive permissions, exposure, connection exhaustion and unbounded spend.

## Review Checklist

- [ ] Service choice and region follow requirements.
- [ ] Runtime and deployment identities are independently scoped.
- [ ] Database scaling and recovery are tested.
- [ ] Cost estimate, limits and monitoring are documented.

## Related Skills

- [Terraform](terraform.md)
- [Docker](docker.md)
- [Site Reliability Engineering](site-reliability-engineering.md)

## References

- [Cloud Run service identity](https://docs.cloud.google.com/run/docs/securing/service-identity)
- [Cloud Run documentation](https://docs.cloud.google.com/run/docs)
