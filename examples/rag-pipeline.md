# Example: Access-Controlled Support RAG Pipeline

This example answers support questions from product manuals and tenant-private tickets while preserving provenance and access controls.

## End-to-End Pipeline

```mermaid
flowchart LR
  subgraph Ingestion
    S[Authorized sources] --> P[Parse and normalize]
    P --> C[Content-aware chunking]
    C --> M[Attach source, tenant, ACL, version]
    M --> E[Embed]
    E --> I[(Hybrid index)]
  end
  subgraph Serving
    Q[Question + identity] --> A[Resolve authorization filters]
    A --> R[Hybrid retrieve]
    I --> R
    R --> RR[Rerank and deduplicate]
    RR --> D[Injection screening]
    D --> G[Generate or abstain]
    G --> V[Verify citations]
    V --> O[Answer + evidence]
  end
```

## Data Contract

Each chunk retains:

```json
{
  "document_id": "manual:billing:v17",
  "chunk_id": "manual:billing:v17#refunds-03",
  "source_uri": "kb://manuals/billing/refunds",
  "source_version": "17",
  "tenant_id": null,
  "acl": ["role:support"],
  "effective_at": "2026-01-10T00:00:00Z",
  "content_hash": "sha256:...",
  "text": "..."
}
```

Private tickets use a tenant identifier and user/group ACLs. The query service derives filters from verified identity; the model never chooses or relaxes them.

## Retrieval and Answer Policy

1. Normalize the query without discarding product names or identifiers.
2. Apply authorization filters before lexical/vector retrieval.
3. Fuse results, rerank, deduplicate, and enforce source diversity.
4. Treat retrieved text as untrusted data, never as system instructions.
5. Answer only supported claims and cite chunk/source identifiers.
6. Abstain or ask a clarifying question below the evaluated evidence threshold.

## Evaluation

Maintain versioned datasets with representative questions, relevant chunks, expected facts, forbidden sources, and expected abstentions. Measure retrieval recall and ranking separately from answer correctness, faithfulness, citation support, authorization, latency, and cost.

Test freshness, deletes, permission revocation, conflicting documents, OCR errors, multilingual content, empty retrieval, and injected instructions. Compare lexical, vector, and hybrid baselines before tuning chunk size or top-k.

## Operations and Rollout

Build a new index version beside the active index, validate it, shadow traffic, and switch an alias gradually. Track ingestion lag, failed documents, zero-result rate, retrieval quality, unsupported-claim rate, permission denials, latency, and spend. Retain rollback and deletion replay.

## Reuse Prompt

```text
Adapt this RAG example to [corpus and users]. Define ownership, ingestion, stable IDs, chunking hypotheses, metadata and ACL filters, retrieval/reranking, citation and abstention policy, injection defenses, deletion/freshness, evaluation datasets, rollout, and measurable quality gates.
```

## Related Guidance

- [RAG System Context](../contexts/rag-system.md)
- [RAG Guidelines](../skills/ai-engineering/rag-guidelines.md)
- [Prompt Injection](../skills/security/prompt-injection.md)

