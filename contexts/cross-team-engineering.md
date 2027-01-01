# Cross-Team Engineering Project Context

## Scope

Use this context for a staff-level technical initiative spanning teams, architecture decisions, modernization, developer experience or engineering AI adoption. Apply the organization’s decision authority, policies, delivery commitments and established project contexts first.

## Recommended Architecture

- Establish the business outcome, current constraints, affected systems and capability ownership.
- Define decision boundaries and record significant choices with alternatives and consequences.
- Prefer staged, independently verifiable improvements and preserve compatibility across teams.
- Make security, privacy, reliability, accessibility and operational concerns explicit where applicable.
- Treat AI-enabled workflows as systems with defined intended use, risk, data boundaries and accountable owners.

## Folder Structure

```text
docs/
  strategy/
  decisions/
  initiatives/
  risk-register/
  metrics/
  runbooks/
```

Use existing repository or organization documentation locations; avoid creating duplicate governance records.

## Preferred Technologies

- Version-controlled ADRs, RFCs and implementation plans
- Existing delivery and observability tools, with agreed service-level measurement definitions
- Automated architecture fitness checks and release gates where justified
- Approved AI providers and evaluation tooling for bounded adoption experiments

## Coding Standards

- Keep implementation changes in reviewable increments with explicit ownership.
- Maintain contracts and document migration, rollback and compatibility requirements.
- Record exceptions with rationale, mitigation, owner and expiry.
- Prefer existing standards unless evidence justifies an exception or change.
- Preserve human review and least-privilege tool access for AI-assisted changes.

## Testing Strategy

- Establish a baseline and measurable acceptance criteria before changing an initiative.
- Use relevant regression, contract, integration and operational recovery tests.
- Validate architecture guardrails and capture evidence of both expected and rejected behavior.
- For AI adoption, evaluate representative tasks against a baseline and document limitations.
- Review outcomes rather than treating activity or adoption counts as proof of impact.

## Security Considerations

- Classify affected data, systems and consumers; involve authorized owners for material risks.
- Restrict credentials, protected data and privileged automation according to established controls.
- Avoid individual productivity surveillance and protect private feedback.
- Review AI data flows, model/provider approvals, tool permissions and incident pathways.
- Do not claim regulatory compliance solely from technical evidence.

## Deployment Approach

Sequence work by dependency, risk and capacity; agree ownership, release gates, communication, migration and recovery before rollout. Use progressive adoption where appropriate and monitor measurable outcomes. Reassess accepted exceptions and stop or adjust initiatives when evidence contradicts assumptions.

## Useful Skills To Consult

- [Architecture Governance](../skills/engineering-leadership/architecture-governance.md)
- [Technical Strategy](../skills/engineering-leadership/technical-strategy.md)
- [Technical Debt Management](../skills/engineering-leadership/technical-debt-management.md)
- [Engineering Metrics and DORA](../skills/engineering-leadership/engineering-metrics-dora.md)
- [Technical Leadership](../skills/engineering-leadership/technical-leadership.md)
- [Developer Experience](../skills/engineering-leadership/developer-experience.md)
- [AI Adoption Strategy](../skills/engineering-leadership/ai-adoption-strategy.md)
- [AI Governance](../skills/engineering-leadership/ai-governance.md)

## AI Assistant Prompts

```text
Apply the Cross-Team Engineering context. Identify outcomes, current constraints, stakeholders, decision rights, alternatives, risk, incremental delivery, measurable evidence and dependencies. Distinguish assumptions from agreed commitments; do not make decisions on behalf of owners.
```

```text
Review this technical initiative for unclear ownership, unsupported value claims, unmeasured risk, governance bottlenecks, incompatible changes, missing validation and weak operational readiness. Rank findings by impact and propose concrete next actions.
```
