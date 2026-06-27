# Example: Hardened Kubernetes API Deployment

This example shows the core controls for a stateless API. Values are illustrative and require workload measurements.

## Runtime Topology

```mermaid
flowchart TB
  Ingress[Ingress / Gateway] --> Service[ClusterIP Service]
  Service --> P1[API Pod]
  Service --> P2[API Pod]
  P1 --> DB[(Managed database)]
  P2 --> DB
  Config[ConfigMap] --> P1
  Config --> P2
  Identity[Workload identity] --> P1
  Identity --> P2
  Telemetry[Telemetry collector] <-->|OTLP| P1
  Telemetry <-->|OTLP| P2
```

## Deployment Excerpt

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: orders-api
spec:
  replicas: 2
  strategy:
    rollingUpdate: { maxUnavailable: 0, maxSurge: 1 }
  selector:
    matchLabels: { app: orders-api }
  template:
    metadata:
      labels: { app: orders-api }
    spec:
      serviceAccountName: orders-api
      automountServiceAccountToken: false
      securityContext:
        runAsNonRoot: true
        seccompProfile: { type: RuntimeDefault }
      containers:
        - name: api
          image: registry.example/orders-api@sha256:<digest>
          ports: [{ name: http, containerPort: 8080 }]
          securityContext:
            allowPrivilegeEscalation: false
            readOnlyRootFilesystem: true
            capabilities: { drop: ["ALL"] }
          resources:
            requests: { cpu: 250m, memory: 256Mi }
            limits: { memory: 512Mi }
          startupProbe:
            httpGet: { path: /health/startup, port: http }
            failureThreshold: 30
          readinessProbe:
            httpGet: { path: /health/readiness, port: http }
          livenessProbe:
            httpGet: { path: /health/liveness, port: http }
          volumeMounts:
            - { name: tmp, mountPath: /tmp }
      volumes:
        - name: tmp
          emptyDir: { sizeLimit: 64Mi }
```

Add a Service, NetworkPolicy, PodDisruptionBudget, autoscaling policy, topology spread constraints, external secret integration, and monitoring rules appropriate to the platform.

## Delivery and Validation

Promote the same image digest through environments. Apply backward-compatible migrations separately, roll out progressively, watch SLO/error-budget signals, and retain automated rollback.

Validate schema and admission policies, server-side dry run, startup/shutdown, probes, resource pressure, disruption, network denial, secret rotation, autoscaling, and rollback. Do not use liveness probes for dependency health.

## Reuse Prompt

```text
Adapt this Kubernetes deployment to [service]. Derive resources and probes from measured behavior; add least-privilege identity, network policy, disruption and topology controls, secret handling, telemetry, progressive delivery, rollback, and manifest/runtime tests.
```

## Related Guidance

- [Kubernetes Microservice Context](../contexts/kubernetes-microservice.md)
- [Zero Trust](../skills/security/zero-trust.md)

