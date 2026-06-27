# Model Context Protocol Skill

## Purpose

Help humans and AI assistants build interoperable MCP hosts, clients, and servers that expose focused tools, resources, and prompts safely.

## When To Use This

Use MCP when multiple AI hosts need a standardized connection to reusable context or capabilities.

## When Not To Use This

Do not add MCP for one private in-process function, or treat protocol support as authorization and product design.

## Core Principles

- The host controls user consent, context aggregation, and security boundaries.
- Servers expose focused capabilities and receive only necessary context.
- Negotiate and honor protocol versions and declared capabilities.

## Recommended Practices

- Pin a supported specification version and test compatibility before upgrades.
- Prefer narrow tool schemas and read-only resources for passive context.
- Keep server connections isolated; validate all messages and results.
- For remote servers, use approved authentication, encrypted transport, audience-bound tokens, and least privilege.
- Bound payloads, execution time, subscriptions, and logging.

```mermaid
flowchart LR
  U[User] --> H[MCP host]
  H --> C1[MCP client]
  H --> C2[MCP client]
  C1 --> S1[Focused server]
  C2 --> S2[Focused server]
```

## Common Mistakes

- Giving a server full conversation history.
- Treating tool descriptions as security policy.
- Assuming different specification versions interoperate automatically.

## Anti-Patterns

- A single server exposing every privileged system.
- Secrets embedded in arguments or logs.
- Silent execution of high-impact tools.

## Example Implementation Guidance

Start with one read-only capability. Document host/client/server responsibilities, negotiate only implemented features, validate schemas, add consent for sensitive context, and conformance-test both success and protocol failures.

## Example Prompts For AI Assistants

```md
Apply the MCP Skill to design this integration. Specify protocol version, capabilities, boundaries, auth, consent, schemas, timeouts, observability, and conformance tests.
```

## Review Checklist

- [ ] MCP provides real interoperability value.
- [ ] Version and capabilities are explicit.
- [ ] Context and server connections are isolated.
- [ ] Authorization, consent, errors, and conformance are tested.

## Related Skills

- [Tool Calling Skill](tool-calling.md)
- [Context Engineering Skill](../ai-engineering/context-engineering.md)

## References

- [MCP Specification 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25)
- [Skill Writing Standard](../../standards/skill-writing-standard.md)

