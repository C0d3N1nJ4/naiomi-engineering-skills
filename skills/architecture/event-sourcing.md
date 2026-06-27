# Event Sourcing Skill

## Purpose

Help humans and AI assistants model current state as the result of an ordered history of domain events.

## When To Use This

Use this skill when complete decision history has enduring business value, temporal queries or corrections are central, and domain behavior naturally produces meaningful events.

## When Not To Use This

Do not use it as a default audit log, for simple CRUD, when event semantics cannot be maintained long term, or when the team cannot operate migrations and replay safely.

## Core Principles

- The event stream is the source of truth.
- Events are immutable and preserve historical meaning.
- Commands decide; events record accepted facts; folds reconstruct state.

## Trade-Offs

Event sourcing provides auditability, temporal reasoning, and rebuildable views. It makes schema evolution, privacy deletion, debugging, concurrency, storage, and operational recovery substantially harder.

## Recommended Practices

- Define aggregate stream boundaries and expected versions.
- Store event type, version, identity, time, and correlation metadata.
- Use optimistic concurrency and deterministic folds.
- Snapshot only after measuring replay cost; upcast old events without rewriting history casually.

```mermaid
sequenceDiagram
  participant C as Command
  participant A as Aggregate
  participant S as Event store
  C->>A: Execute intent
  A->>S: Append events at expected version
  S-->>A: New stream version
  S-->>P: Project events
```

## Common Mistakes

- Storing technical change records instead of domain facts.
- Mutating or deleting events to fix projections.
- Assuming event sourcing automatically provides integration events.

## Anti-Patterns

- Generic `EntityUpdated` events with before/after blobs.
- Business logic in projectors instead of command decisions.
- Replaying production streams without bounded resource controls.

## Example Implementation Guidance

For a financial ledger, define command invariants and domain events with accountants, append using expected stream versions, project balances, and prove that folds and migrations reproduce expected historical results.

## Testing Implications

Test aggregates as given-events/when-command/then-events, plus rejection paths and concurrency. Test deterministic replay, event upcasters, snapshots, projections, and restoration from realistic long streams.

## Security Implications

Immutable history conflicts with deletion and minimization requirements. Avoid secrets and unnecessary personal data, consider crypto-shredding or tokenization with legal review, restrict stream access, and make audit evidence tamper-evident.

## Operational Implications

Back up and verify the event store, monitor append latency, version conflicts, projection lag, and replay cost. Maintain tested disaster recovery, migration, quarantine, and controlled replay procedures.

## Example Prompts For AI Assistants

```md
Apply the Event Sourcing Skill to evaluate this aggregate. Include event semantics, concurrency, evolution, privacy, projections, tests, and disaster recovery.
```

```md
Review these events for technical deltas, unstable meaning, sensitive data, and replay hazards.
```

## Review Checklist

- [ ] Historical truth provides durable business value.
- [ ] Events have stable domain meaning and versioning.
- [ ] Concurrency and deterministic reconstruction are tested.
- [ ] Privacy and access constraints are feasible.
- [ ] Replay, migration, backup, and recovery are operationally proven.

## Related Skills

- [CQRS Skill](cqrs.md)
- [Event-Driven Architecture Skill](event-driven-architecture.md)
- [Domain-Driven Design Skill](domain-driven-design.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Error Handling Skill](../software-engineering/error-handling.md)

