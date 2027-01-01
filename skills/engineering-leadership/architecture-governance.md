# Architecture Governance Skill

## Purpose

Establish architecture governance through decision rights, architecture decision records (ADRs), risk-proportionate review, fitness checks and time-bound exceptions.

## When To Use This

- Creating an architecture review and decision ownership process.
- Defining ADRs, architecture fitness checks and exceptions across teams.
- Reviewing compliance with engineering guardrails without blocking routine delivery.

## When Not To Use This

- A local implementation decision is within established team guardrails and has no wider impact.
- The task concerns statutory certification that requires authorized specialist assessment.

## Core Principles

- Delegate reversible decisions to owning teams; escalate based on material risk.
- Distinguish binding decisions and recommendations.
- Record rationale and evidence so decisions can evolve.

## Recommended Practices

- Define decision scope, owner, affected teams and explicit escalation criteria.
- Use ADRs for significant choices, including alternatives, consequences and review triggers.
- Translate durable standards into automated guardrails where practical; validate false-positive rates and override paths.
- Distinguish mandatory security, compatibility or resilience controls from preferred patterns.
- Grant exceptions through a named owner, rationale, mitigation, expiration and review date.
- Review outcomes periodically; remove obsolete policies and publish decisions accessibly.

## Common Mistakes

- Reviewing every change centrally delays delivery without necessarily reducing risk.
- Treating a preferred framework as a mandatory policy creates unnecessary migrations.
- An exception without expiry becomes an undocumented standard.

## Anti-Patterns

- Architecture boards acting as approval queues for trivial changes.
- Mandating design choices without recording trade-offs or operational evidence.

## Example Implementation Guidance

Example: establish a policy that API changes preserve declared compatibility or explicitly coordinate consumers. Teams can approve additive changes through automated contract checks. Breaking changes require an ADR and impacted consumer agreement. An exception for a legacy dependency has a named owner, mitigation and expiry; review the outcome after migration.

## Example Prompts For AI Assistants

- Design a risk-proportionate architecture governance process with decision rights, ADR criteria, fitness checks, exception and escalation paths.
- Review this architecture proposal against applicable standards; distinguish binding violations, trade-offs and optional recommendations.

## Review Checklist

- [ ] Decision authority and risk thresholds are documented.
- [ ] Significant decisions record evidence and alternatives.
- [ ] Guardrails are testable and exceptions have owners and expiry.
- [ ] Teams can deliver routine changes independently.

## Related Skills

- [Technical Strategy](technical-strategy.md)
- [Technical Leadership](technical-leadership.md)
- [Threat Modeling](../security/threat-modeling.md)

## References

- [AWS architectural decision record process](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html)
