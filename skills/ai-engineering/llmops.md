# LLMOps Skill

## Purpose

Help humans and AI assistants deploy, observe, evaluate, and evolve AI applications safely in production.

## When To Use This

Use this skill for model gateways, prompt releases, evaluation gates, tracing, cost controls, incident response, and rollback.

## When Not To Use This

Do not create a heavy platform before workload, ownership, and service objectives are understood.

## Core Principles

- Version the complete behavior bundle: model, prompt, tools, retrieval, policy, and configuration.
- AI telemetry must support diagnosis without retaining unsafe content.
- Every release needs measurable gates and rollback.

## Recommended Practices

- Use staged rollout, shadowing, or canaries for material changes.
- Capture trace IDs, component latency, token/cost usage, tool outcomes, and evaluation signals.
- Define provider timeouts, rate limits, fallbacks, and budget alarms.
- Maintain redacted reproducibility records and incident runbooks.
- Monitor quality drift by important user and risk segment.

```mermaid
flowchart LR
  V[Versioned bundle] --> E[Offline evaluation]
  E --> C[Canary]
  C --> P[Production]
  P --> M[Quality, safety, cost telemetry]
  M --> R[Rollback or improve]
```

## Common Mistakes

- Logging raw prompts and outputs indiscriminately.
- Updating a hosted model alias without regression tests.
- Monitoring infrastructure but not answer quality.

## Anti-Patterns

- Manual prompt edits directly in production.
- Provider fallback with different safety behavior left untested.
- Unlimited token, tool, or retry spend.

## Example Implementation Guidance

Create a release manifest containing immutable component versions and evaluation results. Canary by a stable cohort, compare quality/cost/latency, and roll back automatically on hard safety or reliability thresholds.

## Example Prompts For AI Assistants

```md
Use the LLMOps Skill to design release and operations controls for this AI feature. Include versioning, evaluations, rollout, telemetry, privacy, budgets, incidents, and rollback.
```

## Review Checklist

- [ ] The complete behavior bundle is versioned.
- [ ] Quality, safety, latency, and cost have gates.
- [ ] Telemetry is diagnostic and privacy-aware.
- [ ] Rollback and provider-failure paths are tested.

## Related Skills

- [Evaluation Skill](evaluation.md)
- [AI Security Skill](ai-security.md)
- [Observability Skill](../software-engineering/observability.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)

