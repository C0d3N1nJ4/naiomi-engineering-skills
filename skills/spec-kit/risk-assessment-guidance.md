# Risk Assessment Guidance Skill

## Purpose

Help humans and AI assistants identify, evaluate, mitigate, and monitor uncertainties that could prevent a specification or implementation from achieving its intended outcome.

## When To Use This

Use this during specification, architecture, planning, test design, rollout preparation, and any material change to scope or assumptions.

## When Not To Use This

Do not use it to make formal compliance acceptance decisions without authorized reviewers, manufacture precise probabilities without evidence, or replace specialist threat and safety analysis.

## Core Principles

- Describe risk as a cause, uncertain event, and consequence.
- Evaluate likelihood and impact using an agreed scale.
- Prioritize residual risk after controls, not only inherent risk.
- Assign ownership and concrete triggers.
- Escalate decisions beyond the assistant’s authority.

## Recommended Practices

- Consider product, user, technical, architecture, delivery, security, privacy, compliance, accessibility, data, operational, dependency, and adoption risks.
- Maintain stable risk IDs with cause, event, consequence, likelihood, impact, evidence, mitigation, contingency, owner, trigger, status, and residual rating.
- Use repository or organizational scoring conventions; define any local qualitative scale.
- Link risks to affected requirements, decisions, tasks, tests, and rollout gates.
- Prefer preventive mitigations and measurable leading indicators.
- Reassess after architecture decisions, test findings, incidents, and scope changes.
- Distinguish risks from current issues and assumptions needing validation.

## Common Mistakes

- Listing vague concerns such as “security risk” with no scenario.
- Scoring every risk high to force attention.
- Naming mitigation without an owner, task, test, or trigger.
- Closing a risk because implementation finished rather than because evidence changed.

## Anti-Patterns

- Risk matrices used as false mathematical precision.
- Treating compliance or security review as a checkbox.
- Hiding schedule pressure by lowering risk ratings.
- Accepting residual risk on behalf of an accountable human.

## Example Implementation Guidance

```text
RISK-004
Cause: saved carts retain product identifiers after catalog changes.
Event: a customer restores a cart containing unavailable products.
Consequence: checkout fails or displays misleading availability.
Likelihood/impact: Medium/High under the agreed scale.
Mitigation: revalidate availability on restore; define partial-restore policy.
Evidence: integration tests linked to REQ-014 and AC-REQ-014-02.
Contingency/trigger: disable restore if dependency error rate exceeds the agreed threshold.
Owner/status/residual risk: assign and approve during planning.
```

Do not choose the partial-restore policy or accept residual risk without the appropriate owner.

## Example Prompts For AI Assistants

### GitHub Copilot Spec Kit

```text
Assess risks in this Spec Kit specification and plan. Create stable RISK-nnn entries using cause-event-consequence statements. Cover product, technical, security, privacy, accessibility, data, delivery, dependency, and operational risks. Use the supplied scoring model, link mitigations to tasks and tests, identify triggers and contingencies, and leave owners or acceptance decisions unassigned when unknown.
```

```text
Reassess the risk register after these architecture and test changes. Separate risks, active issues, and assumptions; show changed evidence, inherent and residual ratings, missing controls, and decisions requiring an accountable human.
```

## Review Checklist

- [ ] Risks use clear cause-event-consequence statements.
- [ ] Likelihood and impact use a defined, evidence-aware scale.
- [ ] Risks are distinguished from issues, assumptions, and decisions.
- [ ] Mitigations, contingencies, triggers, owners, and status are visible.
- [ ] Risks link to affected requirements, tasks, tests, and rollout gates.
- [ ] Residual risk and required acceptance authority are explicit.
- [ ] The register has a reassessment point.

## Related Skills

- [Specification Guidance Skill](specification-guidance.md)
- [Implementation Plan Guidance Skill](implementation-plan-guidance.md)
- [Testing Strategy Guidance Skill](testing-strategy-guidance.md)
- [Definition of Done Skill](definition-of-done.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Threat Modeling Skill](../security/threat-modeling.md)

