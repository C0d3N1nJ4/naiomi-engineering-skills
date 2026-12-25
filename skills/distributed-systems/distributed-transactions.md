# Distributed Transactions Skill

## Purpose

Evaluate distributed transactions including XA two-phase commit, local transactions and alternative coordination strategies against explicit consistency requirements and failure recovery.

## When To Use This

- Choosing distributed transactions or XA two-phase commit across compatible resource managers.
- Reviewing prepared transaction recovery and coordinator failure.
- Selecting between local transactions, outbox, saga and atomic coordination.

## When Not To Use This

- All state changes can be handled in one local database transaction.
- A business workflow can tolerate eventual consistency and use compensation.

## Core Principles

- Start with the invariant and required visibility, not a transaction framework.
- Atomic commit requires participating resources and durable recovery state.
- Prepared transactions can retain locks and require recovery after coordinator failure.

## Recommended Practices

- Document consistency, availability, latency and isolation requirements.
- Verify actual resource-manager and coordinator support including recovery configuration.
- Keep transaction scope and lock duration bounded; do not include arbitrary HTTP calls in XA.
- Monitor prepared or in-doubt transactions and maintain an operator recovery procedure.
- Test coordinator and participant crash before and after the prepare and decision boundaries.

## Common Mistakes

- Assuming one framework annotation coordinates unrelated resources.
- Treating two-phase commit as a cure for all distributed consistency or isolation concerns.
- Forgetting prepared transaction recovery and resource locks.

## Anti-Patterns

- Using XA by default to avoid domain boundary decisions.
- Forcing heuristic commit or rollback without reconciliation and documented authority.

## Example Implementation Guidance

Example: compare a transfer within a single ledger database against independent resource managers. Prefer an atomic local ledger transaction when possible. If a strict atomic cross-resource invariant requires XA, verify both participants, coordinator recovery logs and timeout behavior; simulate a coordinator crash after prepare. If the business accepts intermediate states, evaluate saga or outbox alternatives instead.

## Example Prompts For AI Assistants

- Compare local transactions, outbox, saga and XA for this invariant. Provide an ADR with availability, failure recovery and operational cost trade-offs.
- Review prepared transaction recovery, blocking risk and coordinator crash tests.

## Review Checklist

- [ ] Required invariant and visibility are documented.
- [ ] Resources support the selected coordination mechanism.
- [ ] Recovery and reconciliation are tested.
- [ ] Alternatives and operating costs are explained.

## Related Skills

- [Saga Pattern](saga-pattern.md)
- [Transactional Outbox](transactional-outbox.md)
- [Data Access Guidelines](../spring-boot/data-access-guidelines.md)

## References

- [PostgreSQL two-phase transactions](https://www.postgresql.org/docs/current/two-phase.html)
