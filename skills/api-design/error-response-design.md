# API Error Response Design Skill

## Purpose

Help humans and AI assistants design stable, actionable, and safe API failure contracts.

## When To Use This

Use this skill for HTTP, GraphQL, or RPC error schemas, exception mapping, and client retry decisions.

## When Not To Use This

Do not expose internal exceptions directly or invent protocol-specific error behavior without considering its native conventions.

## Core Principles

- Errors are part of the public contract.
- Machines need stable codes; humans need safe, useful explanations.
- Status and retry semantics must reflect the actual failure.

## Recommended Practices

- Use one envelope per protocol, such as RFC-style problem details for HTTP.
- Include stable type/code, title, status, instance or correlation reference, and structured field violations where useful.
- Distinguish validation, authentication, authorization, conflict, rate, dependency, and server failures.
- Log internal detail server-side with correlation, not in client messages.

## Common Mistakes

- Returning `200` with an error body.
- Using exception class names as public codes.
- Telling clients to retry permanent failures.

## Anti-Patterns

- Stack traces and SQL details in responses.
- A different error shape per endpoint.
- Parsing human-readable messages for program flow.

## Example Implementation Guidance

Request:

```http
POST /orders HTTP/1.1

{"customerId":"","items":[]}
```

Response:

```http
HTTP/1.1 422 Unprocessable Content
Content-Type: application/problem+json

{"type":"https://api.example.test/problems/invalid-order","title":"Order is invalid","status":422,"code":"INVALID_ORDER","errors":[{"field":"items","code":"NOT_EMPTY"}]}
```

## Security Considerations

Do not reveal resource existence, credentials, policies, stack traces, dependency names, or personal data. Keep correlation identifiers opaque and rate-limit abusive failure paths.

## Versioning Guidance

Treat codes, field paths, status mappings, and retry meaning as contract. Add optional detail compatibly; retire codes through the same lifecycle as other API behavior.

## Testing Guidance

Test every documented failure category, field violations, localization boundaries, redaction, correlation, retry headers, authorization non-disclosure, and schema conformance.

## Example Prompts For AI Assistants

```md
Use the API Error Response Design Skill to map these failures into a stable contract. Include examples, retry semantics, information disclosure risks, compatibility, and tests.
```

## Review Checklist

- [ ] Codes and shapes are stable and consistent.
- [ ] Status and retry semantics are accurate.
- [ ] Responses are actionable without leaking internals.
- [ ] Failure contracts are tested.

## Related Skills

- [REST API Design Skill](rest-api-design.md)
- [API Security Skill](api-security.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Error Handling Skill](../software-engineering/error-handling.md)

