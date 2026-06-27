# API Versioning Skill

## Purpose

Help humans and AI assistants evolve APIs without surprising consumers or multiplying versions unnecessarily.

## When To Use This

Use this skill when changing a published contract, defining compatibility policy, or planning deprecation and migration.

## When Not To Use This

Do not create a new version for every additive change or use versioning to avoid understanding consumer impact.

## Core Principles

- Compatibility is defined from the consumer’s perspective.
- Prefer additive, optional changes with stable semantics.
- Deprecation is a managed lifecycle, not a header alone.

## Recommended Practices

- Inventory consumers and define what counts as breaking.
- Use one consistent major-version mechanism: path, header, media type, package, or service definition.
- Publish dates, migration examples, ownership, and sunset policy.
- Measure remaining use before retirement.

## Common Mistakes

- Assuming adding an enum value is safe for every client.
- Changing validation or field meaning without changing shape.
- Maintaining old versions indefinitely.

## Anti-Patterns

- Mixing version mechanisms.
- Copying an entire implementation per version.
- Silent behavioral changes under an unchanged contract.

## Example Implementation Guidance

Request:

```http
GET /v2/customers/c-123 HTTP/1.1
```

Response during migration:

```http
HTTP/1.1 200 OK
Deprecation: true
Sunset: Wed, 30 Sep 2026 23:59:59 GMT
Link: </migration/v2>; rel="deprecation"
```

Use real dates approved by API owners rather than copying this example.

## Security Considerations

Patch security defects across supported versions, prevent retired versions from bypassing newer controls, and avoid revealing consumer identities in public migration telemetry.

## Versioning Guidance

Classify changes as compatible, conditionally compatible, or breaking for the protocol and client ecosystems involved. Keep shared domain behavior behind version adapters where practical.

## Testing Guidance

Run compatibility diffing, contract tests for every supported version, migration tests, and authorization tests across versions. Verify deprecation signals and retirement routing.

## Example Prompts For AI Assistants

```md
Apply the API Versioning Skill to classify this change, identify affected consumers, and propose compatibility, migration, security patching, tests, and retirement steps.
```

## Review Checklist

- [ ] Consumer impact is known.
- [ ] The least disruptive evolution path is used.
- [ ] Migration and sunset are owned and observable.
- [ ] Every supported version remains secure and tested.

## Related Skills

- [OpenAPI Guidelines Skill](openapi-guidelines.md)
- [gRPC Guidelines Skill](grpc-guidelines.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [API-First Design Skill](../architecture/api-first-design.md)

