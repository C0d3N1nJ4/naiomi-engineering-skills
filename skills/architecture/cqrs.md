# CQRS Skill

## Purpose

Help humans and AI assistants separate models that change state from models optimized to answer queries.

## When To Use This

Use this skill when read and write needs differ substantially, complex commands require strong invariant handling, or multiple projections serve distinct query patterns.

## When Not To Use This

Do not use it for ordinary CRUD, when immediate read-after-write consistency is mandatory everywhere, or solely to improve slow queries before measuring simpler options.

## Core Principles

- Commands express intent and may change state; queries do not.
- Write models protect invariants.
- Read models are purpose-built and disposable when rebuildable.

## Trade-Offs

CQRS enables independent model optimization and clearer intent. It adds projection code, synchronization lag, more storage, and harder consistency and recovery reasoning. It does not require separate services or event sourcing.

## Recommended Practices

- Start with logical separation in one deployment.
- Define consistency expectations for every user journey.
- Make projection handlers idempotent and checkpointed.
- Expose command acceptance separately from eventual completion where appropriate.

```mermaid
flowchart LR
  C[Client] --> CMD[Command model]
  CMD --> W[(Write store)]
  W --> E[Change/event]
  E --> P[Projector]
  P --> R[(Read model)]
  C --> Q[Query model]
  Q --> R
```

## Common Mistakes

- Duplicating every model without a concrete need.
- Hiding projection lag from users.
- Allowing queries to mutate state.

## Anti-Patterns

- One microservice for every command and query.
- Read models treated as authoritative for invariants.
- Unrecoverable projections with no checkpoints or rebuild path.

## Example Implementation Guidance

For order search, keep order acceptance and invariants in the write model, then project searchable fields into a query store. Define acceptable lag, show pending state after submission, and make projection rebuilds safe.

## Testing Implications

Unit-test command decisions and query behavior separately. Test projection idempotency, ordering, checkpoints, rebuilds, and lag-sensitive UI behavior. Integration-test both stores and the propagation mechanism.

## Security Implications

Authorize commands and queries independently; read models may combine data with different disclosure rules. Prevent projections from copying restricted fields broadly and apply tenant boundaries during both projection and query.

## Operational Implications

Monitor projection lag, failures, checkpoint age, rebuild duration, and storage growth. Provide replay or backfill tooling, version projections safely, and plan capacity independently only when necessary.

## Example Prompts For AI Assistants

```md
Use the CQRS Skill to assess whether separate models are justified. Define commands, queries, consistency UX, projections, tests, access controls, and recovery.
```

```md
Review this CQRS design for accidental complexity, authoritative read models, projection leaks, and missing rebuild procedures.
```

## Review Checklist

- [ ] Read/write separation solves a measured need.
- [ ] Write models own invariants.
- [ ] Consistency and user experience are explicit.
- [ ] Projections are secure, observable, idempotent, and rebuildable.
- [ ] Deployment remains as simple as requirements allow.

## Related Skills

- [Event Sourcing Skill](event-sourcing.md)
- [Event-Driven Architecture Skill](event-driven-architecture.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Performance Basics Skill](../software-engineering/performance-basics.md)

