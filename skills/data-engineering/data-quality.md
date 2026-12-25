# Data Quality Skill

## Purpose

Implement data quality controls for completeness, uniqueness, validity, consistency, freshness and reconciliation, with explicit ownership and actionable failure policy.

## When To Use This

- Defining dataset quality assertions and acceptance thresholds.
- Implementing uniqueness, null, referential integrity and freshness checks.
- Reconciling pipeline outputs against source counts and business totals.

## When Not To Use This

- Testing UI interaction or isolated application logic rather than datasets.
- A dataset has no agreed grain or semantics; first clarify its data model.

## Core Principles

- Base quality rules on consumer needs and business meaning.
- Measure and expose failures without silently discarding data.
- Differentiate structural validity from semantic correctness.

## Recommended Practices

- Define dataset grain, owner, quality dimensions, measurable thresholds and exception policy.
- Check uniqueness, required fields, allowed domains, relationships, time validity and freshness at appropriate stages.
- Reconcile totals and counts across sources and destinations using documented windows and rounding rules.
- Separate blocking violations from warnings; quarantine invalid records with reason, lineage and privacy controls.
- Track quality metrics and trend changes; alert owners on actionable breaches.
- Use representative known-good and known-bad fixtures, including nulls, duplicates, late data and schema drift.

## Common Mistakes

- A schema-valid value can still be semantically incorrect.
- Checking row count alone misses duplication or value corruption.
- Turning a blocking check into a warning without approval hides regression.

## Anti-Patterns

- Silently dropping bad records to make a quality dashboard green.
- Logging raw protected data in failure evidence.

## Example Implementation Guidance

Example: validate a daily payments dataset for unique transaction IDs, non-null currency and valid amounts. Reconcile totals by currency against the authoritative ledger within a defined reporting window, then publish only if blocking controls pass. Quarantine failures with restricted access, report rule counts, and rerun after remediation using a reproducible process.

## Example Prompts For AI Assistants

- Design dataset quality controls and reconciliation with thresholds, severity, ownership, quarantine and test fixtures.
- Review this quality report for incomplete coverage, misleading metrics and missing remediation evidence.

## Review Checklist

- [ ] Quality rules reflect documented business semantics.
- [ ] Thresholds and blocking/warning treatment are approved.
- [ ] Reconciliation and negative fixtures are reproducible.
- [ ] Failures have owners, protected evidence and safe reprocessing.

## Related Skills

- [Data Modelling](data-modelling.md)
- [Data Pipelines](data-pipelines.md)
- [PII and GDPR](../security/pii-gdpr.md)

## References

- [dbt data tests](https://docs.getdbt.com/docs/build/data-tests)
- [PostgreSQL constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
