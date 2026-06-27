# gRPC Guidelines Skill

## Purpose

Help humans and AI assistants design efficient, evolvable gRPC services and Protocol Buffer contracts.

## When To Use This

Use this skill for typed service-to-service RPC, polyglot internal APIs, streaming, and latency-sensitive contracts with controlled consumers.

## When Not To Use This

Do not choose gRPC where browser reach, human readability, broad HTTP tooling, or asynchronous decoupling is the primary need.

## Core Principles

- Protobuf field numbers and wire semantics are durable contracts.
- Deadlines, cancellation, retries, and status details are part of every RPC.
- Service boundaries should express business capabilities, not internal classes.

## Recommended Practices

- Use clear request/response messages, well-known types, and explicit units.
- Reserve removed field names and numbers; never reuse them.
- Use bounded repeated fields and pagination for large results.
- Propagate deadlines and cancellation, and retry only safe/idempotent calls.
- Use streaming only with defined flow control and lifecycle ownership.

## Common Mistakes

- Changing a field type because generated source still compiles.
- Omitting deadlines.
- Returning every failure as `INTERNAL`.

## Anti-Patterns

- Large generic messages shared by unrelated RPCs.
- Unbounded streams without backpressure or cancellation.
- Embedding secrets in metadata or error details.

## Example Implementation Guidance

Request definition:

```proto
message GetOrderRequest {
  string order_id = 1;
}
```

Response definition:

```proto
message GetOrderResponse {
  Order order = 1;
}
```

Use structured status details for safe, machine-readable failures.

## Security Considerations

Use TLS and workload identity, authorize each RPC and resource, validate metadata and messages, limit sizes and rates, and avoid sensitive error details. Treat reflection as an operational exposure decision.

## Versioning Guidance

Prefer additive fields and methods, preserve field numbers, reserve removals, and test wire compatibility. Use new packages/services for incompatible major semantics rather than mutating deployed contracts.

## Testing Guidance

Run protobuf breaking-change checks, in-process behavior tests, real transport integration tests, authorization and deadline tests, retry/idempotency tests, and streaming cancellation/backpressure tests.

## Example Prompts For AI Assistants

```md
Apply the gRPC Guidelines Skill to design this service. Include proto examples, compatibility, deadlines, status mapping, security, streaming implications, and tests.
```

## Review Checklist

- [ ] Messages and RPCs express stable business intent.
- [ ] Field and wire compatibility are protected.
- [ ] Deadlines, cancellation, retry, and status behavior are explicit.
- [ ] Transport, security, and streaming behavior are tested.

## Related Skills

- [API Versioning Skill](api-versioning.md)
- [API Security Skill](api-security.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Microservices Architecture Skill](../architecture/microservices.md)
