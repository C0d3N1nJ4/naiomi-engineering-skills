# Tool Calling Skill

## Purpose

Help humans and AI assistants expose and invoke tools safely, predictably, and observably.

## When To Use This

Use this skill when a model must read external state, compute with trusted code, or request controlled actions.

## When Not To Use This

Do not expose a tool when plain context is sufficient or when its authority cannot be safely constrained.

## Core Principles

- Tool descriptions and schemas are executable interface design.
- The application validates identity, permission, arguments, and results.
- Read, write, destructive, and external-communication tools require different controls.

## Recommended Practices

- Make tools narrow, typed, idempotent where possible, and explicit about side effects.
- Return structured results with stable errors and bounded payloads.
- Use allow-lists, tenant scoping, timeouts, rate limits, and audit records.
- Preview and confirm consequential actions.
- Treat tool output as untrusted content.

## Common Mistakes

- Exposing generic shell, SQL, or HTTP tools.
- Relying on the model to validate permissions.
- Retrying non-idempotent calls automatically.

## Anti-Patterns

- Credentials passed through model context.
- Tool errors converted into misleading success text.
- Hidden side effects in read-sounding tools.

## Example Implementation Guidance

```json
{
  "name": "get_order",
  "description": "Read one order visible to the current tenant; no side effects.",
  "inputSchema": {
    "type": "object",
    "properties": {"orderId": {"type": "string"}},
    "required": ["orderId"],
    "additionalProperties": false
  }
}
```

Resolve tenant identity server-side rather than accepting it from the model.

## Example Prompts For AI Assistants

```md
Use the Tool Calling Skill to review these tools for scope, schema clarity, permissions, idempotency, confirmation, error semantics, and adversarial tests.
```

## Review Checklist

- [ ] Tool scope and side effects are unambiguous.
- [ ] Permissions and arguments are enforced outside the model.
- [ ] Outputs, errors, retries, and timeouts are bounded.
- [ ] Consequential actions have approval and audit controls.

## Related Skills

- [Agent Design Skill](agent-design.md)
- [MCP Skill](mcp.md)
- [Guardrails Skill](../ai-engineering/guardrails.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)

