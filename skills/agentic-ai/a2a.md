# Agent-to-Agent Protocol Skill

## Purpose

Help humans and AI assistants integrate independent agent systems through the A2A protocol without exposing their internal reasoning, memory, or tools.

## When To Use This

Use A2A when independently deployed agents need discovery, delegated tasks, artifacts, streaming, or long-running collaboration across frameworks or owners.

## When Not To Use This

Do not use A2A for ordinary tool calls, in-process subcomponents, or workflows that need simple synchronous APIs.

## Core Principles

- Collaborate through declared capabilities and task contracts, not hidden internals.
- Treat remote agents as external services with independent trust and failure domains.
- Persist task identity and lifecycle for asynchronous recovery.

## Recommended Practices

- Publish minimal, accurate Agent Cards and verify discovered endpoints.
- Pin the supported A2A version and transport profiles.
- Authenticate both parties, authorize each task, and minimize shared context.
- Validate messages, parts, artifacts, callbacks, and extension data.
- Design cancellation, input-required, timeout, resubscription, and duplicate handling.

```mermaid
sequenceDiagram
  participant C as Client agent
  participant R as Remote agent
  C->>R: Discover Agent Card
  C->>R: Submit authorized message/task
  R-->>C: Status updates
  R-->>C: Validated artifact or failure
```

## Common Mistakes

- Trusting self-declared capabilities without policy.
- Losing task state when a stream disconnects.
- Confusing A2A peer collaboration with MCP tool integration.

## Anti-Patterns

- Sharing chain-of-thought as a coordination contract.
- Accepting arbitrary push-notification URLs.
- Delegation loops without budgets or provenance.

## Example Implementation Guidance

Integrate one bounded skill first. Cache cards cautiously, validate signatures where used, bind task ownership to identity, persist lifecycle transitions, and test polling, streaming, cancellation, and callback failure.

## Example Prompts For AI Assistants

```md
Use the A2A Skill to design this delegation. Include Agent Card fields, protocol version, task lifecycle, auth, artifacts, callbacks, budgets, recovery, and compliance tests.
```

## Review Checklist

- [ ] Peer-agent interoperability is justified.
- [ ] Discovery and capabilities are verified.
- [ ] Tasks, identities, context, and artifacts are bounded.
- [ ] Async failure, cancellation, and protocol compliance are tested.

## Related Skills

- [Multi-Agent Systems Skill](multi-agent-systems.md)
- [MCP Skill](mcp.md)

## References

- [A2A Protocol Specification 0.3.0](https://a2a-protocol.org/v0.3.0/specification/)
- [Skill Writing Standard](../../standards/skill-writing-standard.md)

