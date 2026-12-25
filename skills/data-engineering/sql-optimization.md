# SQL Optimization Skill

## Purpose

Optimize SQL query execution using representative workloads, execution plans, estimated versus actual cardinality, indexing strategy and measured latency.

## When To Use This

- Diagnosing a slow SQL query using EXPLAIN or EXPLAIN ANALYZE.
- Choosing composite or partial indexes and evaluating join or pagination costs.
- Investigating cardinality estimates, scans, sorts and query latency.

## When Not To Use This

- Designing a database schema from business requirements without a measured performance issue.
- Tuning application CPU or network without database evidence.

## Core Principles

- Measure before and after against representative data and parameters.
- Preserve query semantics and transactional guarantees.
- Indexes trade read efficiency for write cost and storage.

## Recommended Practices

- Identify slow query fingerprints and frequency; inspect representative bind values without exposing personal data.
- Read the execution plan, compare actual and estimated rows and loops, and inspect buffers where supported.
- Use EXPLAIN ANALYZE only in an authorized safe environment: it executes the statement.
- Check statistics and data skew before adding indexes; choose index column order from actual predicates and ordering.
- Avoid unnecessary columns, N+1 queries and unbounded result sets; use keyset pagination when a stable order supports it.
- Compare latency percentiles, CPU, I/O, write overhead and concurrency under a comparable workload.

## Common Mistakes

- Assuming a sequential scan is always bad can introduce unnecessary indexes.
- A fast plan on tiny development data may be slow in production.
- Adding indexes without considering writes increases maintenance cost.

## Anti-Patterns

- Using production destructive statements with EXPLAIN ANALYZE for experiments.
- Forcing a plan without understanding statistics or selectivity.

## Example Implementation Guidance

Example: investigate recent orders for one customer ordered by creation time and ID. Capture a representative read plan and baseline. Evaluate an index aligned with equality predicates and ordering; compare result correctness and latency, including varying customer volumes. Validate write overhead and use a safe migration strategy before deploying.

## Example Prompts For AI Assistants

- Analyze this SQL query and execution plan; explain row estimates, expensive operations, index trade-offs and a reproducible before/after test.
- Review query optimization changes without altering result semantics or weakening database constraints.

## Review Checklist

- [ ] Baseline includes representative volume and parameters.
- [ ] Execution plan evidence supports the chosen change.
- [ ] Result semantics and concurrency are preserved.
- [ ] Read gains and write/storage costs are measured.

## Related Skills

- [PostgreSQL](postgresql.md)
- [Database Migrations](database-migrations.md)
- [Performance Basics](../software-engineering/performance-basics.md)

## References

- [PostgreSQL EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html)
- [PostgreSQL indexes](https://www.postgresql.org/docs/current/indexes.html)
