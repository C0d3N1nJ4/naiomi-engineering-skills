# Agent Design Skill

## Purpose

Help humans and AI assistants design bounded agents that pursue goals through models, tools, state, and explicit control loops.

## When To Use This

Use agents when tasks require adaptive multi-step decisions and tool use that fixed workflows cannot reasonably enumerate.

## When Not To Use This

Do not use an agent for deterministic workflows, simple classification, or high-impact autonomy without reliable approval and recovery controls.

## Core Principles

- Grant the least autonomy, tools, data, time, and budget needed.
- Keep policy and authorization outside model judgment.
- Make progress, uncertainty, actions, and terminal conditions observable.

## Recommended Practices

- Define goals, non-goals, success criteria, stop conditions, and escalation.
- Separate reasoning/orchestration from tool execution.
- Bound steps, tokens, retries, elapsed time, and spend.
- Require confirmation for consequential or irreversible actions.
- Use deterministic workflow states around probabilistic decisions.

```mermaid
flowchart TD
  G[Goal and policy] --> O[Observe state]
  O --> D[Choose next action]
  D --> V[Validate permission]
  V --> T[Execute tool]
  T --> O
  O --> X[Complete, escalate, or stop]
```

## Common Mistakes

- Starting with a general agent instead of the narrow workflow.
- Confusing fluent narration with task progress.
- Omitting cancellation and partial-result handling.

## Anti-Patterns

- Unbounded autonomous loops.
- One agent holding every credential.
- Model-generated policy overriding application policy.

## Example Implementation Guidance

For incident triage, allow read-only telemetry tools first, require evidence-linked hypotheses, cap investigation steps, and require operator approval before any production mutation.

## Example Prompts For AI Assistants

```md
Apply the Agent Design Skill to this workflow. Define autonomy, state machine, tools, budgets, approvals, failure recovery, observability, and evaluations.
```

## Review Checklist

- [ ] An agent is justified over a deterministic workflow.
- [ ] Authority and resources are bounded.
- [ ] Stop, approval, cancellation, and recovery paths exist.
- [ ] Task success and unsafe behavior are evaluated.

## Related Skills

- [Tool Calling Skill](tool-calling.md)
- [Planning and Reflection Skill](planning-and-reflection.md)
- [AI Security Skill](../ai-engineering/ai-security.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)

