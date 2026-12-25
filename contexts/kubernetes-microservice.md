# Kubernetes Microservice Project Context

## Scope

Use this context for an independently deployable service operated on Kubernetes. Confirm that independent ownership, scaling, failure isolation, or release cadence justifies the service boundary.

## Recommended Architecture

- Align the service with one bounded context and owner.
- Own data where practical; communicate through versioned APIs or events.
- Keep the service stateless except for explicitly managed state dependencies.
- Design for partial failure with timeouts, bounded retries, idempotency, backpressure, and graceful degradation.
- Expose health, readiness, metrics, traces, and structured logs as operational contracts.

## Folder Structure

```text
src/
tests/{unit,component,contract,integration}
api/{openapi,asyncapi,proto}
deploy/
  base/
  overlays/{dev,staging,production}
docs/{architecture,runbooks,slo}
scripts/
```

Use Helm, Kustomize, or the organization's deployment convention; avoid maintaining parallel sources of truth.

## Preferred Technologies

- OCI containers and Kubernetes primitives
- OpenAPI, AsyncAPI, or Protobuf for versioned contracts
- OpenTelemetry-compatible telemetry
- External secret management and workload identity
- GitOps or controlled CI/CD deployment
- Testcontainers and consumer/provider contract testing

Application language and framework should follow organizational support and service needs.

## Coding Standards

- Make timeouts, retry budgets, idempotency, rate limits, and shutdown behavior explicit.
- Do not assume request affinity or durable local disk.
- Propagate correlation and trace context without forwarding untrusted identity claims.
- Use structured configuration with startup validation.
- Keep API/event schemas backward compatible during staged deployments.

## Testing Strategy

- Unit-test business behavior and component-test the service with real infrastructure substitutes.
- Contract-test synchronous and asynchronous boundaries.
- Validate container startup, probes, configuration, migrations, shutdown, and resource behavior.
- Run a small number of end-to-end tests plus resilience, load, and rollback tests for critical paths.
- Verify manifests with policy and schema checks.

## Security Considerations

- Run non-root with a read-only filesystem and minimal image where feasible.
- Use least-privilege service accounts, RBAC, workload identity, network policies, and namespace boundaries.
- Keep secrets out of images, environment dumps, logs, and manifests.
- Scan and sign artifacts, maintain provenance, and patch dependencies and base images.
- Apply authentication, authorization, encryption, admission policy, and threat modeling at trust boundaries.

## Deployment Approach

Build once and promote the same immutable artifact. Define requests/limits, disruption budgets, topology spread, autoscaling, probes, and SLO alerts. Use compatible migrations, progressive delivery, automated health analysis, rollback, and runbooks.

## Useful Skills To Consult

- [Microservices](../skills/architecture/microservices.md)
- [API-First Design](../skills/architecture/api-first-design.md)
- [REST API Design](../skills/api-design/rest-api-design.md)
- [Idempotency](../skills/api-design/idempotency.md)
- [Observability](../skills/software-engineering/observability.md)
- [Zero Trust](../skills/security/zero-trust.md)
- [Secrets Management](../skills/security/secrets-management.md)
- [Kubernetes](../skills/platform-engineering/kubernetes.md)
- [Docker](../skills/platform-engineering/docker.md)
- [GitOps](../skills/platform-engineering/gitops.md)
- [OpenTelemetry](../skills/platform-engineering/opentelemetry.md)
- [Site Reliability Engineering](../skills/platform-engineering/site-reliability-engineering.md)

## AI Assistant Prompts

```text
Apply the Kubernetes Microservice context to this change. Inspect service contracts and deployment manifests. Cover failure semantics, compatibility, idempotency, telemetry, configuration, probes, resources, security context, migration, progressive rollout, rollback, and component/contract tests.
```

```text
Review this service and Kubernetes deployment for boundary coupling, retry storms, missing timeouts, unsafe migrations, probe misuse, weak workload identity or RBAC, secret exposure, unavailable rollback, missing SLO signals, and resource or disruption hazards.
```

