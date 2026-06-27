# GraphQL Guidelines Skill

## Purpose

Help humans and AI assistants design evolvable GraphQL schemas with efficient resolvers and bounded execution.

## When To Use This

Use this skill when clients need flexible graph-shaped reads, multiple views over connected domain data, or schema-driven collaboration.

## When Not To Use This

Do not choose GraphQL for simple fixed APIs, unbounded public querying without operational controls, file transfer, or event streaming.

## Core Principles

- The schema is a consumer-facing product, not a database mirror.
- Nullability, errors, and authorization are deliberate field-level semantics.
- Flexible queries require explicit cost and performance controls.

## Recommended Practices

- Model domain concepts, stable global identifiers, and cohesive mutations.
- Use batching/data loaders to prevent N+1 access.
- Apply pagination to collections and define query depth, complexity, timeout, and size limits.
- Deprecate fields with reasons and migration paths rather than creating versioned endpoints.

## Common Mistakes

- Returning nullable fields without defining failure meaning.
- Authorizing only the top-level resolver.
- Letting clients request unbounded nested collections.

## Anti-Patterns

- A schema generated directly from database tables.
- Generic mutations accepting arbitrary key/value input.
- Resolvers performing repeated remote calls per item.

## Example Implementation Guidance

Request:

```graphql
query Order($id: ID!) {
  order(id: $id) { id status items(first: 20) { nodes { sku quantity } } }
}
```

Response:

```json
{"data":{"order":{"id":"o-456","status":"OPEN","items":{"nodes":[{"sku":"A1","quantity":2}]}}}}
```

## Security Considerations

Authorize every object and field, cap complexity, prevent alias/batch abuse, restrict introspection only when justified, redact errors, and avoid sensitive schema descriptions and persisted-query leakage.

## Versioning Guidance

Prefer additive schema evolution and `@deprecated` fields. Treat nullability tightening, enum additions, argument changes, and semantic changes as compatibility-sensitive; measure field usage before removal.

## Testing Guidance

Test schema compatibility, validation, null/error propagation, resolver authorization, batching, query cost limits, pagination, persisted queries, and query-count performance.

## Example Prompts For AI Assistants

```md
Use the GraphQL Guidelines Skill to review this schema and resolver plan for consumer semantics, N+1 behavior, authorization, complexity, evolution, and tests.
```

## Review Checklist

- [ ] Schema design is domain- and consumer-oriented.
- [ ] Resolver access and query cost are bounded.
- [ ] Evolution avoids breaking consumers.
- [ ] Security, performance, and error semantics are tested.

## Related Skills

- [Pagination, Filtering, and Sorting Skill](pagination-filtering-sorting.md)
- [API Security Skill](api-security.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [API-First Design Skill](../architecture/api-first-design.md)

