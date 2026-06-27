# API-First Design Skill

## Purpose

Help humans and AI assistants design and review a consumer-oriented API contract before coupling consumers to an implementation.

## When To Use This

Use this skill for APIs shared across teams or organizations, public interfaces, parallel client/server work, generated tooling, or contracts requiring governed evolution.

## When Not To Use This

Do not use a heavy governance process for private, short-lived interfaces; do not freeze a contract before user needs and domain semantics are understood.

## Core Principles

- Design from consumer tasks and domain language.
- Treat the contract as a tested, versioned product.
- Compatibility, errors, and non-functional behavior are part of the API.

## Trade-Offs

API-first work enables early feedback, parallel development, mocks, and reliable tooling. It requires design effort and governance, while generated code can create false confidence in semantics or security.

## Recommended Practices

- Write scenarios before an OpenAPI, AsyncAPI, GraphQL, or protobuf contract.
- Define resources/messages, validation, errors, pagination, idempotency, and compatibility.
- Review the contract with consumers and security owners.
- Generate artifacts where useful, but keep the specification authoritative.

```mermaid
flowchart LR
  N[Consumer needs] --> S[Contract specification]
  S --> R[Review and lint]
  S --> M[Mock]
  S --> C[Client]
  S --> I[Implementation]
  I --> T[Conformance tests]
```

## Common Mistakes

- Generating a contract from implementation annotations after coding.
- Exposing database structure as the public model.
- Returning inconsistent errors or breaking clients silently.

## Anti-Patterns

- Versioning every small change instead of evolving compatibly.
- One endpoint that accepts arbitrary action payloads.
- Assuming schema validation provides authorization.

## Example Implementation Guidance

For order creation, collect consumer scenarios, define request, response, errors, idempotency, authorization scopes, rate behavior, and examples in the contract. Review it, provide a mock, implement, and verify conformance in CI.

## Testing Implications

Lint and test examples in the specification, run provider conformance and consumer contract tests, and test compatibility, authorization, validation, rate limits, idempotency, and error semantics. Keep a few end-to-end consumer journeys.

## Security Implications

Specify authentication and authorization but enforce both server-side. Minimize fields, use allow-list validation, constrain payloads, avoid sensitive error detail, and threat-model enumeration, mass assignment, injection, abuse, and webhook verification.

## Operational Implications

Define SLOs, timeouts, quotas, rate limits, pagination ceilings, deprecation, ownership, and change communication. Monitor latency, errors, saturation, usage by contract version, and abuse without high-cardinality or sensitive labels.

## Example Prompts For AI Assistants

```md
Use the API-First Design Skill to draft a contract from these consumer scenarios. Include examples, errors, compatibility, security, tests, limits, observability, and open decisions.
```

```md
Review this API specification for consumer usability, breaking changes, unsafe fields, missing failure semantics, and operational ambiguity.
```

## Review Checklist

- [ ] Consumer scenarios and domain language drive the contract.
- [ ] Errors, compatibility, idempotency, and limits are specified.
- [ ] Authentication, authorization, validation, and abuse controls are designed.
- [ ] Conformance and contract tests run automatically.
- [ ] Ownership, SLOs, deprecation, and monitoring are explicit.

## Related Skills

- [Hexagonal Architecture Skill](hexagonal-architecture.md)
- [Microservices Architecture Skill](microservices.md)
- [Event-Driven Architecture Skill](event-driven-architecture.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Testing Pyramid Skill](../software-engineering/testing-pyramid.md)
- [Error Handling Skill](../software-engineering/error-handling.md)
