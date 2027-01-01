# Data Modelling Skill

## Purpose

Model relational and analytical data with explicit grain, keys, relationships, invariants, business semantics and dimensional design where appropriate.

## When To Use This

- Designing entity relationships, relational schemas or dimensional models.
- Defining fact-table grain, dimensions, cardinality and historical changes.
- Reviewing ownership, identifiers and normalization versus denormalization.

## When Not To Use This

- Optimizing a specific existing SQL query without a modelling change.
- Choosing a storage engine without clear data requirements.

## Core Principles

- Start from business meanings, access patterns and invariants.
- Specify the grain of each dataset before selecting attributes.
- Separate operational source-of-truth models from analytical projections.

## Recommended Practices

- Identify entities, stable keys, cardinalities, optionality and lifecycle; enforce relational constraints where supported.
- Normalize operational data to avoid update anomalies; denormalize only against documented access patterns and consistency requirements.
- For analytics, define fact grain, measures, dimensions, history rules and aggregation semantics.
- Specify timestamp/time-zone, currency/precision, null, deletion and retention policies.
- Version public schemas and maintain lineage, ownership and data classification.
- Validate using realistic examples, contradictory inputs, reconciliation and representative queries.

## Common Mistakes

- Mixing grains in one fact table causes double counting.
- Using mutable descriptions as identifiers breaks references.
- Assuming null, zero and unknown mean the same thing corrupts interpretation.

## Anti-Patterns

- One enterprise-wide canonical schema for every unrelated domain.
- Copying sensitive operational fields into every analytical dataset by default.

## Example Implementation Guidance

Example: separate an operational order and its line items from an analytical fact table at order-line grain. Keep stable order and product identifiers, store quantity and currency-aware amounts, and define how historical product category changes are represented. Test totals against source transactions and specify when measures can be aggregated.

## Example Prompts For AI Assistants

- Design a data model with entity relationships, constraints, grain, ownership, retention and example queries.
- Review this dimensional model for grain mismatch, double counting, keys and historical semantics.

## Review Checklist

- [ ] Grain, relationships and business definitions are documented.
- [ ] Constraints and identifier lifecycle are deliberate.
- [ ] Privacy, lineage and historical changes are handled.
- [ ] Reconciliation and query scenarios validate semantics.

## Related Skills

- [PostgreSQL](postgresql.md)
- [Data Quality](data-quality.md)
- [Domain-Driven Design](../architecture/domain-driven-design.md)

## References

- [PostgreSQL constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
- [dbt data tests](https://docs.getdbt.com/docs/build/data-tests)
