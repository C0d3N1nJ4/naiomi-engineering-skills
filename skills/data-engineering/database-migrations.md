# Database Migrations Skill

## Purpose

Plan repeatable database schema and data migrations using versioned Flyway or Liquibase changes, expand-contract compatibility, controlled backfills and recovery.

## When To Use This

- Writing versioned database migrations using Flyway or Liquibase.
- Planning a backward-compatible expand-contract rollout and data backfill.
- Reviewing migration locks, checksums, rollback and schema compatibility.

## When Not To Use This

- A change affects only disposable isolated test fixtures.
- A query performance issue requires no schema migration.

## Core Principles

- Version migrations and treat applied production history as immutable.
- Separate expansion, application transition, backfill and contraction.
- Recovery must address data as well as application artifacts.

## Recommended Practices

- Use the existing migration tool and unique ordered identifiers; validate schema history and checksums.
- Test migration from a previous supported schema and from a fresh database.
- Add compatible columns or structures first, deploy compatible readers/writers, then backfill in bounded resumable batches.
- Measure lock duration, log volume and resource impact; verify database-specific DDL transaction semantics.
- Validate backfill completeness and constraints before removing old fields; coordinate all consumers.
- Authorize destructive changes explicitly and test recovery or roll-forward before deployment.

## Common Mistakes

- Editing an applied versioned migration creates history drift.
- A single long backfill can block traffic or exhaust resources.
- Dropping a column before all old consumers retire breaks rolling deployment.

## Anti-Patterns

- Running destructive schema changes automatically without review.
- Resetting production migration history to bypass validation.

## Example Implementation Guidance

Example: rename a customer field by adding the replacement column, deploying a compatibility version that safely writes both fields, and running a checkpointed backfill. Reconcile all rows and transition readers to the replacement. Remove old writes only after old deployments retire; remove the original column in a separately reviewed contraction migration. Validate backup and recovery before contraction.

## Example Prompts For AI Assistants

- Plan an expand-contract database migration with versioned changes, deployment order, bounded backfill, validation and recovery.
- Review Flyway or Liquibase changes for locks, checksum drift, incompatible DDL and data-loss risk.

## Review Checklist

- [ ] Migration history is versioned and validated.
- [ ] Old and new application versions coexist safely.
- [ ] Backfill is bounded, resumable and reconciled.
- [ ] Destructive steps and recovery have explicit authorization.

## Related Skills

- [PostgreSQL](postgresql.md)
- [SQL Optimization](sql-optimization.md)
- [Testcontainers](../testing/testcontainers.md)

## References

- [Flyway versioned migrations](https://documentation.red-gate.com/flyway/flyway-concepts/migrations/versioned-migrations)
- [Flyway validation](https://documentation.red-gate.com/flyway/reference/commands/validate)
