# Mermaid RAG Pipeline Template

Use this template to design ingestion and serving together, including authorization, provenance, deletion, evaluation, and abstention.

```mermaid
flowchart LR
  subgraph Ingestion
    Sources["[Authorized sources]"] --> Parse["Parse / normalize"]
    Parse --> Chunk["Content-aware chunking"]
    Chunk --> Metadata["Attach ACL, provenance,<br/>version, retention"]
    Metadata --> Embed["Embedding model [version]"]
    Embed --> Index[("Hybrid/vector index [version]")]
    Sources --> Delete["Change/delete feed"]
    Delete --> Index
  end

  subgraph Serving
    Query["Question + verified identity"] --> Policy["Resolve mandatory ACL filters"]
    Policy --> Retrieve["Lexical/vector retrieval"]
    Index --> Retrieve
    Retrieve --> Rerank["Rerank and deduplicate"]
    Rerank --> Screen["Treat content as untrusted"]
    Screen --> Evidence{Sufficient evidence?}
    Evidence -->|No| Abstain["Abstain / clarify"]
    Evidence -->|Yes| Generate["Generate constrained answer"]
    Generate --> Verify["Verify citation support"]
    Verify --> Answer["Answer + citations"]
  end

  Eval["Versioned evaluation set"] -.-> Retrieve
  Eval -.-> Verify
```

Label model, prompt, index, and dataset versions. Add metrics for ingestion health, retrieval quality, faithfulness, citations, authorization, freshness, latency, and cost.
## Related Guidance

- [RAG Pipeline Example](../examples/rag-pipeline.md)
- [RAG System Context](../contexts/rag-system.md)
