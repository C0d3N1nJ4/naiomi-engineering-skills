# Mermaid Deployment Diagram Template

Use this template for runtime topology, network boundaries, workload placement, managed dependencies, and telemetry.

```mermaid
flowchart TB
  User([Users]) --> Edge["DNS / CDN / WAF"]

  subgraph Region["Region: [name]"]
    Edge --> Gateway["Load balancer / gateway"]
    subgraph Cluster["Cluster / compute boundary"]
      Gateway --> Service["Service"]
      Service --> PodA["Workload instance A"]
      Service --> PodB["Workload instance B"]
      Identity["Workload identity"] -.-> PodA
      Identity -.-> PodB
    end
    PodA --> DB[("Managed database<br/>multi-zone")]
    PodB --> DB
    PodA --> Cache[("Cache")]
    PodB --> Cache
    PodA --> Telemetry["Telemetry collector"]
    PodB --> Telemetry
  end

  Delivery["CI/CD or GitOps"] -->|signed immutable artifact| Cluster
  Secrets["External secret manager"] -.-> PodA
  Secrets -.-> PodB
```

Annotate zones, replica counts, protocols, encryption, failover, scaling, and data residency when material. Do not confuse a logical architecture diagram with actual deployment topology.
## Related Guidance

- [Kubernetes Deployment Example](../examples/kubernetes-deployment.md)
- [Kubernetes Microservice Context](../contexts/kubernetes-microservice.md)
