# Mermaid Component Diagram Template

Use this template to explain components inside one deployable container and the direction of dependencies.

```mermaid
flowchart LR
  subgraph Container["[Container name]"]
    AdapterIn["Inbound adapter<br/>[HTTP/event/job]"]
    PortIn["Inbound port<br/>[use case]"]
    App["Application service<br/>[orchestration]"]
    Domain["Domain model<br/>[rules/invariants]"]
    PortOut["Outbound port<br/>[required capability]"]
    AdapterOut["Outbound adapter<br/>[provider/persistence]"]

    AdapterIn --> PortIn
    PortIn --> App
    App --> Domain
    App --> PortOut
    AdapterOut -. implements .-> PortOut
  end

  Caller["[Caller]"] --> AdapterIn
  AdapterOut --> Dependency["[External dependency]"]
```

Keep interfaces owned by the inner component. Add data mappings and failure semantics at adapters. If the diagram becomes a class diagram, raise the abstraction level.
## Related Guidance

- [Hexagonal Architecture Example](../examples/hexagonal-architecture-service.md)
- [Hexagonal Architecture](../skills/architecture/hexagonal-architecture.md)
