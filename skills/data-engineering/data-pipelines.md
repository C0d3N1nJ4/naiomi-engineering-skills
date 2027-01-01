# Data Pipelines Skill

## Purpose

Design batch and streaming data pipelines with ingestion boundaries, checkpointing, idempotent sinks, windows, data lineage and reproducible backfills.

## When To Use This

- Implementing ETL or ELT ingestion, transformation and publication.
- Designing batch checkpoints or streaming event-time windows and watermarks.
- Planning replay, backfill, late data and pipeline orchestration.

## When Not To Use This

- A simple synchronous transactional request does not need a data pipeline.
- A narrow data assertion or quality rule is the primary task; use Data Quality.

## Core Principles

- Make each stage observable and repeatable.
- Explicitly define event-time versus processing-time behavior.
- Design retries and backfills so logical outputs are not duplicated.

## Recommended Practices

- Identify source contracts, freshness goals, ownership, destination grain and transformation versions.
- Choose batch, microbatch or streaming from latency and cost requirements; avoid streaming by default.
- Persist checkpoints or source positions only after destination effects are safely handled; use idempotent writes or atomic publication.
- For streaming, define event-time windows, watermark assumptions, allowed lateness and correction policy.
- Quarantine invalid data with controlled access; retain sufficient lineage for replay and auditing.
- Use bounded retries, dependency orchestration, completeness checks and monitored lag; rehearse restart and backfill at realistic volumes.

## Common Mistakes

- Rerunning append-only writes duplicates records.
- Ignoring late or out-of-order events skews time-window aggregates.
- Publishing partial output as complete misleads consumers.

## Anti-Patterns

- Manually repairing output without capturing lineage and repeatable correction.
- Relying on a scheduler success flag as evidence that business data is correct.

## Example Implementation Guidance

Example: ingest transaction events into an analytical dataset partitioned by business date. Write into a staging partition, validate source counts and totals, then publish the complete version atomically when the destination supports it. For streaming updates, define late-arrival corrections and idempotent upserts. Restart mid-run and verify identical logical results.

## Example Prompts For AI Assistants

- Design a resilient ETL/ELT pipeline with source contracts, checkpointing, idempotency, watermark policy, lineage and backfill tests.
- Review this batch or streaming pipeline for duplicate writes, partial publication, late data and recovery.

## Review Checklist

- [ ] Source and destination contracts and freshness goals are defined.
- [ ] Checkpoint and write semantics survive restart.
- [ ] Late data, backfill and quarantine policies are tested.
- [ ] Lineage, monitoring and ownership are explicit.

## Related Skills

- [Apache Kafka](apache-kafka.md)
- [Data Quality](data-quality.md)
- [Data Modelling](data-modelling.md)

## References

- [Apache Beam programming guide](https://beam.apache.org/documentation/programming-guide/)
