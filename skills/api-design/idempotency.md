# API Idempotency Skill

## Purpose

Help humans and AI assistants make retried API operations safe and behaviorally predictable.

## When To Use This

Use this skill for create, payment, job-submission, webhook, message-consumption, and other operations that clients or infrastructure may retry.

## When Not To Use This

Do not add idempotency storage to naturally safe reads or pretend an operation is idempotent when downstream side effects are not controlled.

## Core Principles

- The same scoped key and equivalent request produce one logical outcome.
- Concurrent duplicates must be handled atomically.
- Idempotency has explicit scope, retention, and failure semantics.

## Recommended Practices

- Scope keys by tenant, caller, and operation.
- Store a canonical request fingerprint and stable result.
- Reject reuse with a different request.
- Coordinate persistence and side effects transactionally or with an outbox.

## Common Mistakes

- Checking then inserting without a uniqueness constraint.
- Caching only successful responses without documenting failure retries.
- Trusting client keys globally.

## Anti-Patterns

- Using idempotency keys as authentication.
- Keeping keys forever without retention controls.
- Returning different resource identifiers for duplicate requests.

## Example Implementation Guidance

Request:

```http
POST /payments HTTP/1.1
Idempotency-Key: 4f1c...

{"orderId":"o-456","amount":"19.99","currency":"USD"}
```

Duplicate response:

```http
HTTP/1.1 201 Created
Idempotency-Replayed: true

{"id":"p-789","status":"accepted"}
```

## Security Considerations

Use unguessable keys, bind them to authenticated scope, prevent cross-tenant replay, avoid sensitive request bodies in idempotency storage, and limit key rate and retention.

## Versioning Guidance

Include operation/version semantics in key scope. Preserve replay behavior during compatible evolution and do not replay a stored response into an incompatible representation.

## Testing Guidance

Test sequential and concurrent duplicates, mismatched payloads, failures before/after commit, timeouts, downstream retries, expiry, tenant isolation, and stable response replay.

## Example Prompts For AI Assistants

```md
Apply the API Idempotency Skill to this operation. Define key scope, atomic storage, payload matching, side-effect consistency, security, expiry, responses, and concurrency tests.
```

## Review Checklist

- [ ] Duplicate handling is atomic.
- [ ] Scope, fingerprint, outcome, and retention are defined.
- [ ] Side effects cannot duplicate silently.
- [ ] Concurrency and isolation are tested.

## Related Skills

- [REST API Design Skill](rest-api-design.md)
- [Event-Driven Architecture Skill](../architecture/event-driven-architecture.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Error Handling Skill](../software-engineering/error-handling.md)

