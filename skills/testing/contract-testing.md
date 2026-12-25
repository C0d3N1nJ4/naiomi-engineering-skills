# Contract Testing Skill

## Purpose

Use consumer-driven contract testing and provider verification to detect incompatible service interactions before deployment, including Pact workflows and message contracts.

## When To Use This

- Implementing consumer-driven Pact contract testing and provider verification.
- Checking HTTP or asynchronous consumer expectations before independent deployments.
- Managing contract versions and deployment compatibility.

## When Not To Use This

- Verifying business rules not represented in an interaction contract.
- Testing real infrastructure, performance or a complete system journey.

## Core Principles

- Contract tests validate agreed interactions, not every provider behavior.
- Consumer expectations should be minimal, meaningful and versioned.
- Provider verification must run against authentic provider behavior with deterministic states.

## Recommended Practices

- Generate contracts from consumer tests and publish immutable versions linked to builds.
- Set up provider states with controlled fixtures; avoid hardcoded success responses.
- Match meaningful fields and types without accidentally over-constraining volatile values.
- Verify active consumer versions and check deployment compatibility using the contract broker or an equivalent explicit policy.
- Test event schemas and semantics separately where appropriate.

## Common Mistakes

- Treating OpenAPI schema validation as proof of all consumer expectations.
- Verifying only the latest consumer contract misses still-deployed consumers.
- Using overly broad matchers can hide breaking semantic changes.

## Anti-Patterns

- Editing generated contracts by hand to bypass failures.
- Making provider verification pass using a stub of the behavior being verified.

## Example Implementation Guidance

Example: a payment consumer expects a successful response with a payment identifier and status. Generate a contract from its actual client behavior; verify the provider using a controlled payment state. Publish verification for the provider build and gate deployment against currently deployed consumer versions. Separately test rejected payments and database failure behavior.

## Example Prompts For AI Assistants

- Create Pact consumer and provider verification for this interaction. Identify provider states, matchers, versions and deployment compatibility checks.
- Review contract failures and distinguish genuine compatibility breaks from unjustified expectations.

## Review Checklist

- [ ] Consumer contract comes from real consumer code.
- [ ] Provider states are deterministic.
- [ ] Relevant deployed versions are verified before release.
- [ ] Business and infrastructure tests remain separate.

## Related Skills

- [OpenAPI Guidelines](../api-design/openapi-guidelines.md)
- [API Versioning](../api-design/api-versioning.md)

## References

- [Pact provider verification](https://docs.pact.io/getting_started/provider_verification)
- [Pact Broker](https://docs.pact.io/pact_broker)
