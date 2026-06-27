# API Security Skill

## Purpose

Help humans and AI assistants threat-model and apply layered security controls to API contracts and implementations.

## When To Use This

Use this skill for new endpoints, authentication or authorization changes, sensitive data, partner APIs, webhooks, and security reviews.

## When Not To Use This

Do not replace organization policy, specialist review, or compliance validation for high-risk systems.

## Core Principles

- Deny by default and authorize every operation and object.
- Treat all inputs, identities, networks, and downstream data as trust-boundary concerns.
- Minimize data and privilege throughout the lifecycle.

## Recommended Practices

- Use approved OAuth/OIDC, workload identity, or signed-request mechanisms.
- Validate issuer, audience, expiry, signature, scopes, and tenant context.
- Allow-list fields, constrain payload and query complexity, and prevent mass assignment.
- Encrypt transport, rotate secrets, rate-limit abuse, and create privacy-aware audit trails.
- Verify webhook signatures, freshness, and replay protection.

## Common Mistakes

- Checking authentication but not object ownership.
- Trusting internal network location.
- Logging tokens or sensitive request bodies.

## Anti-Patterns

- API keys in URLs.
- Custom cryptography or token formats.
- Authorization implemented only by clients or gateways.

## Example Implementation Guidance

Request:

```http
GET /accounts/a-123 HTTP/1.1
Authorization: Bearer eyJ...
```

Safe denial:

```http
HTTP/1.1 404 Not Found
Content-Type: application/problem+json

{"code":"RESOURCE_NOT_FOUND","title":"Resource not found","status":404}
```

Use non-disclosing responses when policy requires hiding resource existence.

## Security Considerations

Threat-model broken object/function authorization, injection, resource exhaustion, data exposure, SSRF, unsafe consumption, inventory drift, and credential abuse. Record ownership and residual risk.

## Versioning Guidance

Security fixes may override normal compatibility expectations, but require explicit communication and migration when feasible. Apply controls consistently across every supported version.

## Testing Guidance

Test anonymous, malformed, expired, wrong-audience, underprivileged, cross-tenant, enumeration, injection, replay, rate-limit, oversized-request, and audit/redaction behavior.

## Example Prompts For AI Assistants

```md
Apply the API Security Skill to threat-model this contract and implementation. Rank concrete findings, identify trust boundaries, and propose controls and abuse-case tests.
```

## Review Checklist

- [ ] Identity, object, function, and tenant authorization are enforced.
- [ ] Inputs, outputs, resources, and secrets are constrained.
- [ ] Supported versions share required controls.
- [ ] Abuse cases and audit behavior are tested.

## Related Skills

- [Error Response Design Skill](error-response-design.md)
- [Spring Boot Security Guidelines Skill](../spring-boot/security-guidelines.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Logging Skill](../software-engineering/logging.md)

