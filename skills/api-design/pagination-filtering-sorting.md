# Pagination, Filtering, and Sorting Skill

## Purpose

Help humans and AI assistants design bounded, stable collection queries that perform predictably as data grows.

## When To Use This

Use this skill for list, search, feed, and administrative APIs returning potentially large result sets.

## When Not To Use This

Do not paginate tiny fixed enumerations or expose arbitrary query capabilities without a controlled search model.

## Core Principles

- Every collection response has a bounded size and deterministic order.
- Query capabilities are allow-listed and backed by an execution plan.
- Cursors are opaque contracts, not client-editable database offsets.

## Recommended Practices

- Prefer cursor pagination for changing or large datasets; use offsets for stable, shallow administrative views.
- Add a unique tie-breaker to every sort.
- Define maximum page size, default sort, filter grammar, and null behavior.
- Return navigation metadata without expensive totals unless required.

## Common Mistakes

- Unbounded `size` parameters.
- Sorting on non-unique fields without a tie-breaker.
- Accepting arbitrary field or SQL fragments as filters.

## Anti-Patterns

- Encoding raw database keys or queries in cursors.
- Computing exact totals on every request by default.
- Offset pagination for rapidly changing deep feeds.

## Example Implementation Guidance

Request:

```http
GET /orders?status=open&sort=-createdAt,id&limit=50&cursor=eyJhZnRlciI6...
```

Response:

```json
{"items":[{"id":"o-456","status":"open"}],"nextCursor":"eyJhZnRlciI6...","hasMore":true}
```

## Security Considerations

Apply object and tenant authorization before pagination, allow-list fields and operators, cap complexity, and sign or encrypt cursors if tampering or disclosure is a concern.

## Versioning Guidance

Treat default ordering, cursor format semantics, filter operators, and field names as contract behavior. Keep cursors opaque so internals can evolve.

## Testing Guidance

Test empty, first, middle, and last pages; inserts/deletes between requests; duplicate sort values; invalid cursors; authorization boundaries; complexity limits; and query performance.

## Example Prompts For AI Assistants

```md
Use the Pagination, Filtering, and Sorting Skill to design this collection endpoint. Include stable ordering, cursor semantics, allowed filters, security, examples, and edge-case tests.
```

## Review Checklist

- [ ] Results are bounded and deterministically ordered.
- [ ] Filters and sorts are allow-listed.
- [ ] Cursor and compatibility semantics are explicit.
- [ ] Authorization and performance are tested.

## Related Skills

- [REST API Design Skill](rest-api-design.md)
- [GraphQL Guidelines Skill](graphql-guidelines.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Performance Basics Skill](../software-engineering/performance-basics.md)

