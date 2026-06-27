# Embeddings Skill

## Purpose

Help humans and AI assistants use embeddings responsibly for semantic retrieval, clustering, recommendations, and similarity.

## When To Use This

Use embeddings when semantic proximity is useful and can be measured against a labeled task.

## When Not To Use This

Do not use embeddings for exact identifiers, authorization decisions, or as proof that two items mean the same thing.

## Core Principles

- An embedding is model- and version-dependent.
- Similarity metrics and thresholds are application decisions.
- Semantic vectors can encode sensitive information and bias.

## Recommended Practices

- Match the model to language, modality, domain, latency, and cost.
- Normalize vectors only when the chosen metric requires it.
- Store model version and source identity with every vector.
- Benchmark retrieval or classification quality on representative data.
- Plan re-embedding and mixed-version migration.

## Common Mistakes

- Choosing thresholds from a few examples.
- Comparing vectors from incompatible models.
- Embedding boilerplate that overwhelms useful meaning.

## Anti-Patterns

- Treating cosine similarity as confidence.
- Using nearest neighbors as an authorization mechanism.
- Re-embedding a corpus without rollback or measurement.

## Example Implementation Guidance

For support search, build labeled query-document pairs, compare candidate models using recall at k and latency, inspect failures by language and category, then select thresholds from the required precision/recall trade-off.

## Example Prompts For AI Assistants

```md
Apply the Embeddings Skill to this use case. Define the benchmark, model/version metadata, similarity method, migration, privacy risks, and monitoring.
```

## Review Checklist

- [ ] Embeddings solve a measured semantic task.
- [ ] Model, metric, and thresholds are validated.
- [ ] Versioning and re-embedding are planned.
- [ ] Privacy and bias risks are reviewed.

## Related Skills

- [RAG Guidelines Skill](rag-guidelines.md)
- [Vector Databases Skill](vector-databases.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)

