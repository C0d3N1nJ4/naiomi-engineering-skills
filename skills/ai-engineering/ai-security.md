# AI Security Skill

## Purpose

Help humans and AI assistants threat-model and secure AI applications across data, models, retrieval, tools, users, and supply chains.

## When To Use This

Use this skill for AI design reviews, RAG, agents, model integrations, fine-tuning, sensitive workflows, and incident preparation.

## When Not To Use This

Do not replace specialist security review or claim model behavior is fully controllable.

## Core Principles

- Model output is untrusted data.
- Prompt injection is an authorization and isolation problem, not only a prompt problem.
- Minimize privileges, data, retention, and blast radius.

## Recommended Practices

- Map assets, actors, trust boundaries, abuse cases, and consequences.
- Isolate tenants and enforce retrieval/tool authorization outside the model.
- Validate tool arguments and outputs; sandbox code and file processing.
- Pin and scan dependencies, models, datasets, and adapters.
- Red-team injection, extraction, poisoning, denial-of-wallet, and unsafe action paths.

## Common Mistakes

- Trusting retrieved or tool-returned text.
- Giving agents broad credentials “for convenience.”
- Retaining sensitive prompts indefinitely.

## Anti-Patterns

- Secrets in system prompts.
- Model self-approval for privileged actions.
- Security controls evaluated only with known attack strings.

## Example Implementation Guidance

For document Q&A, enforce tenant filters in the retrieval service, strip active content, label retrieved text as untrusted, limit citations to authorized sources, and audit access without logging document contents.

## Example Prompts For AI Assistants

```md
Use the AI Security Skill to threat-model this architecture. Rank assets, trust boundaries, abuse paths, controls, residual risks, and concrete security tests.
```

## Review Checklist

- [ ] Inputs and model outputs are treated as untrusted.
- [ ] Data and action permissions are externally enforced.
- [ ] Supply chain, privacy, cost abuse, and incident response are covered.
- [ ] Adversarial tests reflect realistic attackers.

## Related Skills

- [Guardrails Skill](guardrails.md)
- [RAG Guidelines Skill](rag-guidelines.md)
- [Agent Design Skill](../agentic-ai/agent-design.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
