# AI Governance Skill

## Purpose

Establish lifecycle AI governance using system inventory, risk classification, accountability, evaluation evidence, change control, human oversight and incident response.

## When To Use This

- Designing AI governance controls for models, agents and AI-assisted workflows.
- Establishing AI system inventory, risk assessments and approval evidence.
- Reviewing model or agent changes for oversight, release and rollback readiness.

## When Not To Use This

- The request requires a binding legal determination; technical risk controls are not a legal compliance certificate.
- A narrow prompt design task has no broader governance decision.

## Core Principles

- Assign accountable owners throughout the AI lifecycle.
- Scale controls to use-case risks, data sensitivity and autonomy.
- Treat evaluation, monitoring and incident management as continuous activities.

## Recommended Practices

- Inventory systems, intended uses, model/provider dependencies, data flows, capabilities, limitations and owners.
- Use a recognized risk framework, such as NIST AI RMF, to identify, measure and manage risks; map applicable organization policies separately.
- Define approved data/provider boundaries, role-based tool permissions, human checkpoints and prohibited uses.
- Maintain representative evaluation evidence for safety, correctness, security, failure handling and affected-user risks; document limitations and thresholds.
- Require change review for material model, prompt, retrieval or tool-scope changes; version configurations and retain relevant safe audit evidence.
- Monitor incidents, drift, misuse and impacts; define escalation, containment, recovery, retirement and reassessment triggers.

## Common Mistakes

- A model vendor security statement does not establish system-level safety.
- A one-time assessment misses changes in data, models and tools.
- Logging full prompts may introduce sensitive-data exposure.

## Anti-Patterns

- Treating AI governance as a checkbox or blanket prohibition without risk analysis.
- Allowing autonomous privileged tool actions with no owner or escalation path.

## Example Implementation Guidance

Example: govern an agent that suggests documentation fixes. Record its repository read scope and proposed write capability; prohibit automatic protected-branch changes, sanitize context and require reviewed pull requests. Evaluate prompt injection, hallucinated changes and unsafe tool requests. Version the configuration, monitor failures and suspend the workflow if agreed thresholds are breached.

## Example Prompts For AI Assistants

- Create an AI governance plan with inventory, intended use, risk assessment, owners, evaluations, oversight, release gates, incident response and retirement.
- Review this agent’s data flows and tool permissions; identify evidence gaps, human checkpoints and residual risks without claiming legal certification.

## Review Checklist

- [ ] System inventory and accountable owners are maintained.
- [ ] Risk controls match data, autonomy and affected-user impact.
- [ ] Evaluation, change approval and monitoring have evidence.
- [ ] Incident containment and retirement paths are tested.

## Related Skills

- [AI Adoption Strategy](ai-adoption-strategy.md)
- [AI Security](../ai-engineering/ai-security.md)
- [Guardrails](../ai-engineering/guardrails.md)
- [Evaluation](../ai-engineering/evaluation.md)

## References

- [NIST AI Risk Management Framework](https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf)
