# Spring Boot Data Access Guidelines Skill

## Purpose

Help humans and AI assistants implement reliable, efficient Spring Boot persistence with clear ownership and transaction boundaries.

## When To Use This

Use this skill for repositories, JPA/JDBC mappings, migrations, transactions, queries, locking, and database integration.

## When Not To Use This

Do not adopt an ORM for every workload or infer data consistency and retention requirements without domain and operational input.

## Core Principles

- The application owns transaction boundaries; the database protects durable constraints.
- Persistence models must not dictate API or domain design.
- Query count, locking, and data volume are correctness concerns.

## Recommended Practices

- Keep `@Transactional` on application services and transactions short.
- Use schema migration tooling and forward-compatible changes.
- Prevent N+1 access with explicit fetch plans, projections, or purpose-built queries.
- Add database constraints and indexes based on invariants and measured access.
- Use optimistic locking where concurrent updates can conflict.

## Common Mistakes

- Relying on lazy loading during serialization.
- Performing remote calls inside long transactions.
- Using `save()` calls as a substitute for understanding persistence-context behavior.

## Anti-Patterns

- Controllers using repositories directly.
- Automatic schema mutation in production.
- Generic repositories that conceal expensive queries.

## Example Implementation Guidance

```java
@Transactional
public OrderId place(PlaceOrder command) {
    var order = Order.place(command.customerId(), command.lines());
    repository.add(order);
    return order.id();
}
```

Keep outbound publication consistent with commits through an outbox when required.

## Testing Advice

Integration-test mappings, constraints, migrations, queries, locking, and rollback against the real database engine, commonly via containers. Test query counts for sensitive paths and avoid relying only on in-memory database substitutes.

## Example Prompts For AI Assistants

```md
Apply the Spring Boot Data Access Guidelines Skill to review this persistence change for transaction scope, query behavior, constraints, concurrency, migrations, and integration tests.
```

## Review Checklist

- [ ] Transactions and data ownership are explicit.
- [ ] Migrations are safe and reversible operationally.
- [ ] Query and locking behavior is understood.
- [ ] Real-database tests cover persistence risks.

## Related Skills

- [Testing Guidelines Skill](testing-guidelines.md)
- [Event-Driven Architecture Skill](../architecture/event-driven-architecture.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Performance Basics Skill](../software-engineering/performance-basics.md)

