# AI Guardrails Skill

## Purpose

Help humans and AI assistants build layered controls around AI inputs, outputs, tools, data, and actions.

## When To Use This

Use this skill whenever model behavior can affect users, sensitive data, external systems, or regulated decisions.

## When Not To Use This

Do not present guardrails as guarantees or use output filtering instead of fixing excessive permissions.

## Core Principles

- Enforce deterministic policy outside the model.
- Match controls to a threat model and consequence.
- Fail safely, preserve user agency, and make escalation possible.

## Recommended Practices

- Validate input and structured output against schemas.
- Classify and redact sensitive content at appropriate boundaries.
- Allow-list tools and arguments; require confirmation for consequential actions.
- Constrain resources, rates, recursion, and spend.
- Log decisions safely and test bypasses continuously.

## Common Mistakes

- Using one moderation call as the entire safety design.
- Blocking benign users without appeal or recovery.
- Allowing model text to authorize its own actions.

## Anti-Patterns

- Regex-only prompt-injection defense.
- Silent policy failure when a guard service is unavailable.
- Safety prompts containing secrets or exploitable policy details.

## Example Implementation Guidance

For an email agent, separate draft and send permissions, validate recipients and attachments, scan sensitive data, show a final preview, and require user confirmation before sending.

## Example Prompts For AI Assistants

```md
Apply the AI Guardrails Skill to this workflow. Map hazards to preventive, detective, and recovery controls, then propose adversarial tests and safe fallbacks.
```

## Review Checklist

- [ ] Controls map to explicit hazards.
- [ ] Deterministic systems enforce permissions and limits.
- [ ] High-impact actions require appropriate approval.
- [ ] Bypass, outage, and recovery paths are tested.

## Related Skills

- [AI Security Skill](ai-security.md)
- [Tool Calling Skill](../agentic-ai/tool-calling.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)

