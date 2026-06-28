# AI Readiness Checklist

Use before releasing or materially changing an AI-enabled capability.

## Use Case and User Experience

- [ ] AI provides measured value over a deterministic or simpler baseline.
- [ ] Intended users, tasks, non-goals, limitations, and fallback are explicit.
- [ ] Users can identify AI output and correct, reject, or escalate it.
- [ ] High-impact actions have appropriate human approval.

## Data and Context

- [ ] Training, retrieval, prompt, memory, and evaluation data have authorized purposes.
- [ ] Provenance, tenant isolation, freshness, retention, and deletion are designed.
- [ ] Sensitive data and untrusted instructions are minimized and separated.

## Quality and Evaluation

- [ ] Representative, edge, adversarial, and holdout datasets exist.
- [ ] Task quality, grounding, safety, latency, and cost have release thresholds.
- [ ] Automated judges are calibrated with human review.
- [ ] Important user/risk segments are reported separately.

## Safety and Security

- [ ] Prompt injection, extraction, poisoning, unsafe output, and denial-of-wallet are threat-modeled.
- [ ] Model output is untrusted; tool/data permissions are externally enforced.
- [ ] Tools, egress, tokens, steps, retries, and spend are bounded.
- [ ] Guardrail outage, abstention, escalation, and incident paths are tested.

## Operations and Governance

- [ ] Model, prompt, context, tools, policies, and configuration are versioned together.
- [ ] Provider limits, fallback behavior, and data handling are reviewed.
- [ ] Production quality/safety drift and cost are observable.
- [ ] Canary, rollback, incident ownership, and feedback handling are ready.
- [ ] Legal, privacy, security, and domain reviews are complete where required.

## Approval

- Decision: Ready / Ready with conditions / Not ready
- Evidence, conditions, and owners: [Links]

## Related Guidance

- [Checklists catalog](README.md)
- [AI Agent Platform Context](../contexts/ai-agent-platform.md)
