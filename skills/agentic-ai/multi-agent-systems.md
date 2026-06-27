# Multi-Agent Systems Skill

## Purpose

Help humans and AI assistants design systems where multiple bounded agents collaborate with clear ownership and controlled communication.

## When To Use This

Use multiple agents when tasks have genuinely separable expertise, parallel work, independent trust domains, or peer systems requiring interoperability.

## When Not To Use This

Do not split one coherent task into agent roles for novelty, or add agents when ordinary modules and workflows suffice.

## Core Principles

- Every agent has a narrow role, authority, input, output, and owner.
- Coordination protocols must be more reliable than informal natural-language assumptions.
- Shared state, conflict resolution, and termination are explicit.

## Recommended Practices

- Start with one orchestrator and a few bounded workers.
- Use typed task/result envelopes and correlation identifiers.
- Minimize context sharing and enforce permissions per agent.
- Define delegation depth, concurrency, budgets, deadlines, and cancellation.
- Preserve provenance when synthesizing or resolving conflicting results.

```mermaid
flowchart TD
  U[User goal] --> O[Orchestrator]
  O --> A[Research agent]
  O --> B[Implementation agent]
  A --> V[Evidence-based verifier]
  B --> V
  V --> O
  O --> U
```

## Common Mistakes

- Adding agents without measuring quality or latency gains.
- Letting multiple agents mutate the same resource concurrently.
- Passing full context to every participant.

## Anti-Patterns

- Unbounded recursive delegation.
- Majority vote treated as truth.
- Agents sharing one overprivileged identity.

## Example Implementation Guidance

For a research workflow, separate collection from verification, require source-linked outputs, assign one synthesis owner, bound parallelism, and treat disagreement as a reason to gather evidence or escalate.

## Example Prompts For AI Assistants

```md
Apply the Multi-Agent Systems Skill to this workflow. Justify each agent, define contracts, authority, shared state, conflict handling, budgets, observability, and comparative evaluation.
```

## Review Checklist

- [ ] Multiple agents provide measured value.
- [ ] Roles, contracts, identities, and ownership are explicit.
- [ ] Coordination, conflicts, cancellation, and termination are bounded.
- [ ] The system is evaluated against a simpler baseline.

## Related Skills

- [A2A Skill](a2a.md)
- [Agent Design Skill](agent-design.md)
- [Tool Calling Skill](tool-calling.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
