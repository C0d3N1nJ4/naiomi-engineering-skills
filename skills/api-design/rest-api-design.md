# REST API Design Skill

## Purpose

Help humans and AI assistants design predictable HTTP APIs around consumer tasks and stable domain concepts.

## When To Use This

Use this skill for resource-oriented request/response APIs, public contracts, and REST API reviews.

## When Not To Use This

Do not force REST onto streaming, event distribution, or low-latency RPC workloads better served by another protocol.

## Core Principles

- Model resources and workflows, not database tables.
- Apply HTTP method, status, caching, and conditional-request semantics consistently.
- Make errors, limits, and compatibility part of the contract.

## Recommended Practices

- Use nouns for resources and subresources; use action endpoints only for genuine domain operations.
- Separate transport models from persistence models.
- Define validation, pagination, idempotency, and concurrency behavior explicitly.
- Prefer additive evolution and tolerant readers.

## Common Mistakes

- Returning `200 OK` for every result.
- Exposing ORM entities or internal identifiers unintentionally.
- Using `PUT` and `PATCH` interchangeably.

## Anti-Patterns

- One endpoint with an arbitrary `action` property.
- Deeply nested resource paths that encode implementation structure.
- Side effects in `GET` requests.

## Example Implementation Guidance

Request:

```http
POST /orders HTTP/1.1
Content-Type: application/json
Idempotency-Key: 8e92...

{"customerId":"c-123","items":[{"sku":"A1","quantity":2}]}
```

Response:

```http
HTTP/1.1 201 Created
Location: /orders/o-456

{"id":"o-456","status":"pending"}
```

## Security Considerations

Authenticate according to the client model, authorize every operation and object, validate allow-listed fields, constrain body sizes, and avoid sensitive data in URLs and errors.

## Versioning Guidance

Evolve additively where possible. Publish compatibility rules, deprecation dates, and migration guidance; introduce a new major contract only for unavoidable breaking semantics.

## Testing Guidance

Test method/status semantics, validation, serialization, authorization, conditional requests, idempotency, compatibility, quotas, and stable error responses. Add consumer or schema contract tests.

## Example Prompts For AI Assistants

```md
Apply the REST API Design Skill to these consumer scenarios. Propose resources, examples, errors, security, compatibility, and contract tests.
```

## Review Checklist

- [ ] Resources and HTTP semantics match consumer tasks.
- [ ] Requests, responses, failures, and limits are explicit.
- [ ] Security and compatibility are designed.
- [ ] Contract behavior is tested.

## Related Skills

- [OpenAPI Guidelines Skill](openapi-guidelines.md)
- [API-First Design Skill](../architecture/api-first-design.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Spring Boot REST API Guidelines Skill](../spring-boot/rest-api-guidelines.md)

