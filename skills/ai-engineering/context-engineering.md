# Context Engineering Skill

## Purpose

Help humans and AI assistants select, structure, and manage the information an AI application needs for each decision.

## When To Use This

Use this skill for system instructions, retrieval, conversation state, tool results, examples, and token-budget design.

## When Not To Use This

Do not add more context when the task, model, permissions, or source quality is the real problem.

## Core Principles

- Context must be relevant, trustworthy, current, and attributable.
- More tokens are not automatically more useful.
- Instruction priority and provenance must remain visible.

## Recommended Practices

- Define required context per task and allocate a token budget.
- Rank and deduplicate sources; preserve citations and timestamps.
- Summarize old conversation state into explicit facts and unresolved decisions.
- Keep secrets and unauthorized tenant data out of model context.
- Record which context produced an output for debugging.

## Common Mistakes

- Sending entire documents or histories by default.
- Mixing instructions with retrieved content.
- Reusing stale summaries as truth.

## Anti-Patterns

- A single universal context packet.
- Silent truncation of the most important constraints.
- Cross-user context caches without isolation.

## Example Implementation Guidance

Build context in this order: policy, task, authorized user state, minimal retrieved evidence, recent relevant turns, and output schema. Reject or summarize content when the budget is exceeded.

## Example Prompts For AI Assistants

```md
Apply the Context Engineering Skill to this workflow. Define sources, trust levels, token allocation, ordering, freshness, isolation, and evaluation cases.
```

## Review Checklist

- [ ] Every context element has a purpose and provenance.
- [ ] Trust boundaries and instruction priority are explicit.
- [ ] Token limits and truncation behavior are safe.
- [ ] Freshness, privacy, and reproducibility are tested.

## Related Skills

- [Prompt Engineering Skill](prompt-engineering.md)
- [RAG Guidelines Skill](rag-guidelines.md)
- [Memory Skill](../agentic-ai/memory.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)

