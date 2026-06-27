# Retrieval-Augmented Generation System Project Context

## Scope

Use this context for systems that ingest knowledge, retrieve evidence, and generate answers grounded in authorized sources.

## Recommended Architecture

- Separate source connectors, parsing, normalization, chunking, enrichment, indexing, retrieval, reranking, generation, and evaluation.
- Preserve source identity, version, timestamps, permissions, and lineage through every stage.
- Enforce access control before retrieval results enter model context.
- Support incremental indexing, deletion propagation, and reproducible index versions.
- Return citations and calibrated fallback behavior when evidence is insufficient.

## Folder Structure

```text
services/{ingestion,retrieval,answering}
packages/{connectors,parsing,chunking,embeddings,ranking,citations}
pipelines/{ingest,index,evaluate}
evals/{datasets,judges,reports}
config/
deploy/
tests/{unit,integration,retrieval,e2e,security}
```

## Preferred Technologies

- Durable object storage for originals and normalized artifacts
- Metadata store with a vector-capable search engine selected from measured needs
- Versioned embedding and reranking models
- Queue/workflow tooling for ingestion
- Structured generation with citation metadata
- OpenTelemetry-compatible telemetry and a repeatable RAG evaluation harness

## Coding Standards

- Make chunking, embedding, filters, ranking, prompts, and model versions explicit.
- Use stable document and chunk identifiers and idempotent ingestion.
- Keep retrieval filters mandatory and independently testable.
- Separate retrieved text from instructions and label provenance.
- Avoid logging source content, queries, or answers without a retention and privacy basis.

## Testing Strategy

- Unit-test parsing, chunking, filters, citations, and deletion semantics.
- Integration-test connectors, index updates, authorization, and model/provider boundaries.
- Evaluate retrieval recall/precision, ranking, answer correctness, faithfulness, citation quality, abstention, latency, and cost on representative datasets.
- Include stale data, conflicting sources, multilingual content, OCR failures, prompt injection, permission changes, and no-answer cases.

## Security Considerations

- Apply document-level or finer authorization at query time and prevent filter bypass.
- Treat documents as untrusted prompt-injection carriers.
- Isolate tenants and protect embedding, cache, trace, and evaluation stores.
- Honor source retention, residency, legal hold, and deletion requirements.
- Redact sensitive data where required and control connector credentials with least privilege.

## Deployment Approach

Version and deploy ingestion and serving independently. Build new indexes beside active ones, validate them, then switch aliases gradually. Monitor freshness, retrieval quality, authorization failures, latency, and cost; support index rollback and deletion replay.

## Useful Skills To Consult

- [RAG Guidelines](../skills/ai-engineering/rag-guidelines.md)
- [Embeddings](../skills/ai-engineering/embeddings.md)
- [Vector Databases](../skills/ai-engineering/vector-databases.md)
- [Evaluation](../skills/ai-engineering/evaluation.md)
- [Context Engineering](../skills/ai-engineering/context-engineering.md)
- [Prompt Injection](../skills/security/prompt-injection.md)
- [PII and GDPR](../skills/security/pii-gdpr.md)

## AI Assistant Prompts

```text
Apply the RAG System context to this corpus and use case. Propose ingestion, chunking, metadata, authorization filters, retrieval, reranking, citation, abstention, freshness, deletion, and evaluation designs. State hypotheses and define measurements before choosing a vector store or model.
```

```text
Review this RAG pipeline for permission leakage, injection through documents, weak provenance, stale or undeletable content, unsupported citations, poor no-answer behavior, evaluation blind spots, and index rollout risk. Propose tests and telemetry for each material finding.
```

