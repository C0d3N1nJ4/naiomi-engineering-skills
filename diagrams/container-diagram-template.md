# Mermaid Container Diagram Template

Use this C4-style template to show deployable/runtime containers, actors, data stores, protocols, ownership, and trust boundaries.

```mermaid
flowchart LR
  Actor([Actor: [user/system]])

  subgraph Boundary["System boundary: [system name]"]
    Web["[Web/mobile client]<br/>[technology]<br/>[responsibility]"]
    API["[API service]<br/>[technology]<br/>[responsibility]"]
    Worker["[Worker]<br/>[technology]<br/>[responsibility]"]
    DB[("[Database]<br/>[technology]<br/>[owned data]")]
    Queue[("[Message broker]<br/>[technology]<br/>[purpose]")]
  end

  External["External system<br/>[owner]"]

  Actor -->|HTTPS| Web
  Web -->|HTTPS / [auth]| API
  API -->|[protocol]| DB
  API -->|publish [event]| Queue
  Queue -->|consume [event]| Worker
  Worker -->|HTTPS / [workload identity]| External
```

Show logical containers, not every pod or class. Label technology only when it helps explain constraints. Add system owner, data classification, and trust-boundary notes for review.
## Related Guidance

- [Architecture skills](../skills/architecture/)
- [Root index](../INDEX.md)
