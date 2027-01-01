# Data Platform Project Context

## Scope

Use this context for governed batch or streaming pipelines, operational data stores, analytical datasets and data products. Adapt to the repository's existing storage, orchestration, security and quality standards.

## Recommended Architecture

- Establish source ownership, dataset grain, schema and contract boundaries before implementation.
- Isolate ingestion, validation, transformation and publication; use staging when partial results would be unsafe.
- Keep operational transaction models separate from analytical projections where requirements differ.
- Choose batch or streaming according to freshness, volume, cost and recovery objectives.
- Preserve lineage, replay inputs and versioned transformations within retention and privacy constraints.

## Folder Structure

```text
data/
  contracts/
  ingestion/
  transformations/
  quality/
  orchestration/
  migrations/
tests/{unit,contract,integration,reconciliation}
docs/{catalog,lineage,runbooks}
```

Adapt this layout to the existing platform and framework; keep business transformations versioned and testable.

## Preferred Technologies

- PostgreSQL for appropriate transactional relational data; approved analytical stores for analytics
- Kafka or supported messaging for streaming where justified
- Python or SQL for transformations, using the repository's supported framework
- Versioned database migrations and schema contracts
- Orchestration, quality assertions, lineage and telemetry compatible with the target platform

## Coding Standards

- Define keys, grain, temporal semantics, currency and null treatment explicitly.
- Use deterministic transformations, bounded retries, checkpointed progress and idempotent outputs.
- Validate schemas and reconcile business totals before publishing critical datasets.
- Keep credentials externalized and parameterize SQL.
- Document resource limits, freshness objectives and controlled replay behavior.

## Testing Strategy

- Unit-test transformations and rule calculations using representative fixtures.
- Contract-test source and destination schemas and compatibility.
- Exercise real storage and messaging integrations, duplicate input, late events and partial failures.
- Verify restart and backfill behavior, reconciliation, freshness and quality thresholds.
- Test backup restoration and disaster recovery against agreed objectives.

## Security Considerations

- Classify datasets; enforce purpose limitation, minimization, retention, access and deletion controls.
- Separate runtime, migration, administration and consumer identities.
- Restrict raw and quarantined data; redact sensitive details from logs and quality reports.
- Encrypt data and manage credentials through approved mechanisms.
- Review lineage and downstream dissemination before copying protected data.

## Deployment Approach

Deliver versioned transformations, schema changes and pipeline definitions through CI. Validate representative test data, review destructive changes, promote compatible artifacts, and stage backfills. Monitor freshness, volume, failures, reconciliation and recovery. Maintain an authorized rollback or roll-forward plan.

## Useful Skills To Consult

- [Data Modelling](../skills/data-engineering/data-modelling.md)
- [Data Pipelines](../skills/data-engineering/data-pipelines.md)
- [Data Quality](../skills/data-engineering/data-quality.md)
- [PostgreSQL](../skills/data-engineering/postgresql.md)
- [SQL Optimization](../skills/data-engineering/sql-optimization.md)
- [Database Migrations](../skills/data-engineering/database-migrations.md)
- [Apache Kafka](../skills/data-engineering/apache-kafka.md)
- [Python](../skills/programming-languages/python.md)
- [PII and GDPR](../skills/security/pii-gdpr.md)

## AI Assistant Prompts

```text
Apply the Data Platform context. Inspect upstream contracts, dataset grain and ownership first. Propose deterministic transformations, checkpointing, validation, reconciliation, privacy controls, observable freshness, migration and restart tests. Explicitly identify assumptions and recovery decisions.
```

```text
Review this pipeline for grain mismatch, incompatible schema, duplicate writes, partial publication, failed reconciliation, stale data, unbounded resource usage, protected data exposure and unsafe replay. Provide findings with concrete evidence and proposed regression tests.
```
