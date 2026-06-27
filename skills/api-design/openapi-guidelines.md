# OpenAPI Guidelines Skill

## Purpose

Help humans and AI assistants create authoritative, reviewable OpenAPI contracts that support implementation, clients, documentation, and testing.

## When To Use This

Use this skill when designing or maintaining HTTP APIs described with OpenAPI.

## When Not To Use This

Do not treat generated specifications as API-first design, or use OpenAPI for protocols it cannot represent accurately.

## Core Principles

- The specification is a versioned contract, not decorative documentation.
- Reuse schemas deliberately without forcing unrelated operations into one model.
- Examples and failure responses are first-class.

## Recommended Practices

- Give operations stable `operationId` values.
- Define formats, bounds, required fields, auth schemes, and all expected responses.
- Use reusable components while keeping request and response intent clear.
- Lint, bundle, and validate the contract in CI.

## Common Mistakes

- Describing only successful responses.
- Using free-form objects where a bounded schema exists.
- Marking fields nullable or optional without semantic intent.

## Anti-Patterns

- Publishing implementation-generated specs without review.
- One schema reused for create, update, persistence, and response.
- Breaking component changes hidden behind the same version.

## Example Implementation Guidance

Request schema:

```yaml
CreateOrder:
  type: object
  additionalProperties: false
  required: [customerId]
  properties:
    customerId:
      type: string
      example: c-123
```

Response example:

```yaml
'201':
  description: Order created
  headers:
    Location:
      schema: { type: string, format: uri-reference }
```

## Security Considerations

Declare security schemes and operation requirements, but never assume the declaration enforces them. Avoid real secrets or personal data in examples and specify sensitive fields conservatively.

## Versioning Guidance

Version the specification in source control, detect breaking changes automatically, and preserve stable operation and schema identifiers. Coordinate contract versions with API lifecycle policy.

## Testing Guidance

Lint schemas, validate examples, run provider conformance and consumer contract tests, fuzz invalid inputs, and fail CI on unapproved breaking changes.

## Example Prompts For AI Assistants

```md
Use the OpenAPI Guidelines Skill to review this specification for ambiguity, missing errors, schema safety, security declarations, breaking changes, and testability.
```

## Review Checklist

- [ ] Operations, schemas, errors, and examples are complete.
- [ ] Security and constraints are explicit.
- [ ] Breaking changes are detected.
- [ ] Implementation conforms to the contract.

## Related Skills

- [REST API Design Skill](rest-api-design.md)
- [API Versioning Skill](api-versioning.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [API-First Design Skill](../architecture/api-first-design.md)

