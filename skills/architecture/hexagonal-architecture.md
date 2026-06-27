# Hexagonal Architecture Skill

## Purpose

Help humans and AI assistants isolate application behavior from delivery mechanisms and external systems through ports and adapters.

## When To Use This

Use this skill when business logic must survive framework changes, a capability has multiple entry points or integrations, or boundary testing matters.

## When Not To Use This

Do not use it for tiny scripts, short-lived prototypes, or simple CRUD where port abstractions would exceed the likely change.

## Core Principles

- The application core owns its ports.
- Inbound adapters invoke use cases; outbound adapters implement required capabilities.
- Domain behavior does not depend on frameworks or infrastructure.

## Trade-Offs

Ports improve replaceability and fast testing, but introduce interfaces, mappings, and more design choices. Poorly chosen ports merely mirror vendor APIs and preserve coupling behind extra files.

## Recommended Practices

- Name ports in domain language and keep them narrow.
- Separate inbound use-case ports from outbound dependency ports.
- Map external errors and data at adapter boundaries.
- Choose adapters in the composition root.

```mermaid
flowchart LR
  HTTP[HTTP adapter] --> IN[Inbound port]
  JOB[Job adapter] --> IN
  IN --> CORE[Application and domain]
  CORE --> OUT[Outbound port]
  DB[Database adapter] --> OUT
  API[Provider adapter] --> OUT
```

## Common Mistakes

- Defining ports around technical operations rather than application needs.
- Letting adapter models leak into the core.
- Mocking the core instead of testing it directly.

## Anti-Patterns

- An interface for every class.
- A generic repository port with unbounded responsibilities.
- Framework annotations embedded throughout domain objects.

## Example Implementation Guidance

For payment authorization, expose an `AuthorizePayment` inbound port and require a `PaymentGateway` outbound port. Keep decline rules in the core, translate HTTP in an inbound adapter, and translate provider responses in an outbound adapter.

## Testing Implications

Test the core using in-memory outbound-port fakes. Contract-test every adapter against its port semantics, integration-test external mappings, and use a few end-to-end tests to verify composition.

## Security Implications

Adapters authenticate callers and sanitize external data; use cases authorize actions. Treat every adapter as a trust boundary, prevent sensitive provider payloads from entering logs, and make security context an explicit input where needed.

## Operational Implications

Instrument adapters for dependency latency and failures and trace inbound requests through ports. Adapter replacement is safer when health checks, retries, timeouts, and fallback behavior are part of the adapter contract.

## Example Prompts For AI Assistants

```md
Use the Hexagonal Architecture Skill to identify ports and adapters for this capability. Include contracts, mappings, tests, trust boundaries, and telemetry.
```

```md
Review these interfaces and flag ports that mirror infrastructure instead of expressing application needs.
```

## Review Checklist

- [ ] The core owns domain-oriented ports.
- [ ] Adapter types do not leak into the core.
- [ ] Adapter contracts cover failure semantics.
- [ ] Trust boundaries and operational controls are explicit.
- [ ] Core, contract, integration, and composition tests are balanced.

## Related Skills

- [Clean Architecture Skill](clean-architecture.md)
- [API-First Design Skill](api-first-design.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Error Handling Skill](../software-engineering/error-handling.md)

