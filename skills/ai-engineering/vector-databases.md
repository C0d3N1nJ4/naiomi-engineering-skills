# Vector Databases Skill

## Purpose

Help humans and AI assistants select and operate vector search storage for production AI workloads.

## When To Use This

Use a vector database when approximate similarity search, metadata filtering, and corpus scale justify specialized indexing.

## When Not To Use This

Do not add one when an existing database extension or exact small-corpus search meets measured requirements.

## Core Principles

- Choose storage from workload and SLO evidence.
- Metadata filtering and tenant isolation are correctness features.
- Index settings trade recall, latency, memory, and build cost.

## Recommended Practices

- Benchmark with production-like vector counts, dimensions, filters, and churn.
- Store source IDs, versions, timestamps, and authorization metadata.
- Define consistency for writes, deletes, and index refresh.
- Back up recoverable metadata and retain a re-indexable source of truth.
- Monitor recall proxies, latency, saturation, index age, and failed ingestion.

## Common Mistakes

- Benchmarking without metadata filters.
- Assuming deletion is immediately reflected everywhere.
- Using vector storage as the only copy of source content.

## Anti-Patterns

- One shared unfiltered collection for all tenants.
- Vendor selection based only on headline query speed.
- Index tuning without a labeled relevance set.

## Example Implementation Guidance

Run a bake-off using real filters and a labeled query set. Measure recall at k, p95 latency, ingestion freshness, delete propagation, failure recovery, and total cost before committing.

## Example Prompts For AI Assistants

```md
Use the Vector Databases Skill to compare these options against scale, filters, tenancy, freshness, recall, latency, operations, migration, and cost.
```

## Review Checklist

- [ ] Specialized storage is justified.
- [ ] Filters and tenant boundaries are enforced.
- [ ] Recall/latency trade-offs are measured.
- [ ] Backup, deletion, migration, and monitoring exist.

## Related Skills

- [Embeddings Skill](embeddings.md)
- [RAG Guidelines Skill](rag-guidelines.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)

