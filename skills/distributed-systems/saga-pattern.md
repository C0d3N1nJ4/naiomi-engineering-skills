# Saga Pattern Skill

## Purpose

Design a saga to coordinate a long-running business process across independently committed local transactions, using explicit state, compensation and recovery.

## When To Use This

- Designing saga orchestration or choreography with compensating transactions.
- Handling timeouts, duplicate messages and failed compensation in an order workflow.
- Identifying reversible operations, pivot and forward recovery.

## When Not To Use This

- A single local transaction can enforce the invariant.
- Strict atomicity across resources is non-negotiable and a saga cannot meet it.

## Core Principles

- A compensation is a new business action, not rollback of an already committed transaction.
- Intermediate states may be visible; define business invariants accordingly.
- Persist progress, retry idempotently and plan manual recovery.

## Recommended Practices

- Model steps, states, deadlines and transition invariants; choose orchestration or choreography deliberately.
- Identify compensatable actions and irreversible pivot points.
- Use stable saga and step IDs, correlation and idempotent handlers.
- Use durable messaging or an outbox for transitions that must survive crashes.
- Define compensating actions, their failure modes, retry limits and reconciliation.

## Common Mistakes

- Assuming cancellation always undoes a third-party action.
- Letting duplicate messages drive repeated compensation.
- Using choreography without clear ownership or observability.

## Anti-Patterns

- A distributed transaction disguised as synchronous calls with catch-and-rollback.
- Infinite compensation retries without escalation.

## Example Implementation Guidance

Example: reserve inventory, authorize payment, then confirm an order. If authorization fails, release inventory; if confirmation fails after authorization, follow the agreed payment reversal or forward-recovery policy. Persist each step and expected event, ignore duplicates, handle late replies and test coordinator restart. Do not promise reversibility if settlement is already final.

## Example Prompts For AI Assistants

- Design a saga state machine for this workflow with transition table, timeouts, compensation, pivot and recovery tests.
- Review ownership, idempotency and what happens if compensation itself fails.

## Review Checklist

- [ ] Local transactions and business invariants are explicit.
- [ ] Compensation and irreversible steps have agreed semantics.
- [ ] Durable progress survives restart.
- [ ] Recovery and reconciliation have owners.

## Related Skills

- [Transactional Outbox](transactional-outbox.md)
- [Distributed Transactions](distributed-transactions.md)

## References

- [Saga pattern](https://microservices.io/patterns/data/saga.html)
