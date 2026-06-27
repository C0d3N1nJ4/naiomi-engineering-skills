# Prompt Injection Defense Skill

## Purpose

Help humans and AI assistants reduce the impact of direct and indirect prompt injection in AI-enabled applications.

## When To Use This

Use this skill whenever models consume user, retrieved, web, file, email, tool, image, or agent-provided content.

## When Not To Use This

Do not claim prompt injection can be solved by one prompt, classifier, delimiter, or deny-list.

## Core Principles

- Treat model inputs and outputs as untrusted.
- Separate instructions, data, identity, and authorization.
- Limit impact through least privilege and user confirmation.

## Risks

- Instruction override, data exfiltration, tool misuse, cross-user leakage, persistent memory poisoning, unsafe links/content, and delegated-agent compromise.

## Recommended Controls

Separate instructions from data, enforce authorization outside the model, constrain tools and egress, require approvals, and continuously test adversarial inputs.

## Recommended Practices

- Label and isolate untrusted content; minimize context.
- Enforce tool and data authorization outside the model.
- Use narrow typed tools, validate arguments/results, and constrain egress.
- Require preview and approval for consequential actions.
- Sanitize active content, preserve provenance, and monitor anomalous tool use.
- Test direct, indirect, encoded, multimodal, multi-turn, and stored attacks.

## Secure Defaults

- Retrieved content has no instruction authority; tools are read-only unless explicitly granted; external communication and destructive actions require confirmation; secrets never enter model context.

## Common Mistakes

- Asking the model to ignore malicious instructions and stopping there.
- Trusting content because it came from an approved website or tool.
- Allowing model output to authorize the next action.

## Anti-Patterns

- Regex-only detection.
- Broad shell/browser/database tools.
- Storing untrusted model summaries as durable truth.

## Example Implementation Guidance

For email summarization, strip active content, label the body as data, prohibit tool calls during summarization, redact secrets, and render links without automatically opening them.

## Example Prompts For AI Assistants

```md
Apply the Prompt Injection Defense Skill to this AI workflow. Trace untrusted content to data and tools, then propose isolation, least privilege, approvals, monitoring, and adversarial tests.
```

## Review Checklist

- [ ] Every untrusted-content path is mapped.
- [ ] Authorization and policy are enforced outside the model.
- [ ] Tools, egress, memory, and actions are bounded.
- [ ] Indirect and persistent attacks are tested.

## Related Skills

- [AI Security Skill](../ai-engineering/ai-security.md)
- [Guardrails Skill](../ai-engineering/guardrails.md)
- [Tool Calling Skill](../agentic-ai/tool-calling.md)

## References

- [OWASP LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [Skill Writing Standard](../../standards/skill-writing-standard.md)
