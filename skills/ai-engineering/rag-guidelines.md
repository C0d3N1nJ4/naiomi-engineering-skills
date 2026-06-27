# Retrieval-Augmented Generation Guidelines Skill

## Purpose

Help humans and AI assistants build retrieval-augmented generation systems that ground outputs in authorized evidence.

## When To Use This

Use RAG when answers depend on private, changing, large, or source-citable knowledge not reliably present in the model.

## When Not To Use This

Do not use RAG for deterministic lookups better served by a database/API, or when no trustworthy corpus exists.

## Core Principles

- Retrieval quality bounds generation quality.
- Access control applies before and after retrieval.
- Answers must distinguish evidence from inference.

## Recommended Practices

- Define corpus ownership, ingestion, chunking, metadata, and deletion.
- Combine lexical and semantic retrieval when evaluations justify it.
- Filter by tenant and authorization before ranking.
- Rerank, deduplicate, cite sources, and abstain when evidence is insufficient.
- Evaluate ingestion, retrieval, and generation separately.

```mermaid
flowchart LR
  D[Authorized sources] --> I[Parse and index]
  Q[User query] --> R[Retrieve and rerank]
  I --> R
  R --> C[Grounded context]
  C --> G[Generate with citations]
```

## Common Mistakes

- Tuning prompts while retrieval misses the answer.
- Chunking every content type identically.
- Allowing retrieved prompt injection to override policy.

## Anti-Patterns

- Top-k vector search as the entire architecture.
- Indexes with no deletion or freshness path.
- Claims presented without supporting evidence.

## Example Implementation Guidance

Create a labeled query set with relevant passages and expected abstentions. Baseline lexical, semantic, and hybrid retrieval before selecting chunk size, top-k, and reranking.

## Example Prompts For AI Assistants

```md
Use the RAG Guidelines Skill to design this pipeline. Include ingestion, authorization, retrieval evaluation, citations, injection defense, freshness, and failure handling.
```

## Review Checklist

- [ ] Sources are trustworthy, current, and access-controlled.
- [ ] Retrieval and answer quality have separate metrics.
- [ ] Citations support claims.
- [ ] Injection, deletion, and abstention paths are tested.

## Related Skills

- [Embeddings Skill](embeddings.md)
- [Vector Databases Skill](vector-databases.md)
- [Evaluation Skill](evaluation.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)

