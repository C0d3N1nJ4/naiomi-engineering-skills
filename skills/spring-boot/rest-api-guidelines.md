# Spring Boot REST API Guidelines Skill

## Purpose

Help humans and AI assistants build stable, secure, consumer-oriented Spring Boot REST APIs.

## When To Use This

Use this skill for HTTP API design, controllers, validation, error handling, compatibility, and API review.

## When Not To Use This

Do not use REST by default for streaming, asynchronous integration, or internal calls better served by another established protocol.

## Core Principles

- Design contracts around consumer tasks and domain language.
- Keep controllers thin and transport models separate from persistence models.
- Treat errors, compatibility, idempotency, and limits as contract behavior.

## Recommended Practices

- Use explicit request/response DTOs, Bean Validation, and consistent `ProblemDetail` responses.
- Choose HTTP methods and status codes by semantics.
- Define pagination ceilings, request-size limits, timeouts, and idempotency for retried writes.
- Publish and test an OpenAPI contract where the project supports it.

## Common Mistakes

- Exposing JPA entities directly.
- Returning `200 OK` for every outcome.
- Breaking clients by renaming or removing fields without a migration.

## Anti-Patterns

- Business logic in controllers.
- One endpoint with an arbitrary `action` field.
- Leaking stack traces or internal exception messages.

## Example Implementation Guidance

```java
@PostMapping
ResponseEntity<OrderResponse> create(@Valid @RequestBody CreateOrderRequest request) {
    var order = createOrder.handle(mapper.toCommand(request));
    return ResponseEntity.created(URI.create("/orders/" + order.id()))
            .body(mapper.toResponse(order));
}
```

Map exceptions centrally and keep authorization in the use-case path, not only the URL layer.

## Testing Advice

Unit-test mapping and use cases, use MVC slice tests for validation/status/error contracts, integration-test security and serialization, and run API compatibility or contract tests in CI.

## Example Prompts For AI Assistants

```md
Apply the Spring Boot REST API Guidelines Skill to design this endpoint. Include DTOs, validation, errors, authorization, idempotency, compatibility, and tests.
```

## Review Checklist

- [ ] The contract serves consumer scenarios.
- [ ] Entities and internal errors do not leak.
- [ ] Validation, authorization, compatibility, and limits are explicit.
- [ ] Contract behavior is tested.

## Related Skills

- [Spring Boot Security Guidelines Skill](security-guidelines.md)
- [API-First Design Skill](../architecture/api-first-design.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Error Handling Skill](../software-engineering/error-handling.md)

