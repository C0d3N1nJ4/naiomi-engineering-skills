# PostgreSQL Skill

## Purpose

Design and operate PostgreSQL persistence with explicit constraints, MVCC transaction isolation, connection management, backup and recovery.

## When To Use This

- Implementing PostgreSQL database persistence, isolation or concurrency controls.
- Reviewing PostgreSQL connection pools, locks, autovacuum and recovery readiness.
- Selecting data types, integrity constraints and database roles.

## When Not To Use This

- The main task is query plan tuning; use SQL Optimization.
- Managing cross-resource transactions; use Distributed Transactions.
- A repository must use another database engine.

## Core Principles

- Enforce durable invariants in the database as well as application code.
- Treat concurrent transactions and failure recovery as part of correctness.
- Size connections and resources against measured workload.

## Recommended Practices

- Choose primary keys, foreign keys, uniqueness, NOT NULL and CHECK constraints to match real invariants.
- Use parameterized SQL and separate runtime, migration and administration roles.
- Select isolation level from required invariants; retry entire transactions on retryable serialization errors with bounded backoff.
- Keep transactions short and consistent in lock ordering; use atomic updates or appropriate locking for concurrent changes.
- Monitor connection saturation, long-running transactions, dead tuples, replication lag and storage.
- Define backup retention, point-in-time recovery objectives and restore exercises; replicas are not substitutes for backups.

## Common Mistakes

- Read-then-write logic without concurrency protection loses updates.
- Excessive connections consume resources and reduce throughput.
- Copying a live database directory is not a generally safe backup procedure.

## Anti-Patterns

- Turning off integrity constraints to simplify writes.
- Granting application identities unrestricted administrative access.

## Example Implementation Guidance

Example: store payment records with a unique idempotency key and constrained amount and currency fields. Use a short local transaction and an atomic database operation for duplicate requests. Test concurrent writers and retry behavior with a real PostgreSQL container. Set the pool size against database capacity and verify a recovery exercise meets the documented RPO and RTO.

## Example Prompts For AI Assistants

- Review PostgreSQL transaction isolation, constraints, locking, pooling and backup recovery for this service.
- Design a PostgreSQL persistence change with concurrency tests and least-privilege roles.

## Review Checklist

- [ ] Database constraints and data types enforce required invariants.
- [ ] Isolation and retry behavior are tested under concurrency.
- [ ] Connections, vacuum and storage have measurable limits.
- [ ] Backup restore and recovery objectives are verified.

## Related Skills

- [SQL Optimization](sql-optimization.md)
- [Database Migrations](database-migrations.md)
- [Testcontainers](../testing/testcontainers.md)

## References

- [PostgreSQL constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
- [Transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html)
- [Backup and restore](https://www.postgresql.org/docs/current/backup.html)
