# Technical Strategy Skill

## Purpose

Develop a technical strategy connecting business objectives, system constraints, capability gaps, prioritized bets and measurable outcomes to an achievable engineering roadmap.

## When To Use This

- Creating a technical strategy or modernization roadmap spanning teams.
- Prioritizing architectural investments, capability gaps and sequencing.
- Evaluating trade-offs among competing technical directions.

## When Not To Use This

- The user needs a narrow task breakdown for an already agreed approach.
- Business objectives and decision authority remain materially undefined; first clarify them.

## Core Principles

- Start with desired outcomes and evidence, not preferred technologies.
- Choose a direction, explain what not to do and keep decisions reversible where possible.
- Translate strategy into funded, owned increments and feedback loops.

## Recommended Practices

- Map stakeholders, constraints, existing capabilities, pain points and measurable baseline.
- Describe target outcomes, architectural principles and critical non-goals.
- Compare options using value, risk, feasibility, operating cost and organizational capacity.
- Sequence work by dependency and uncertainty; use milestones and experiments rather than speculative deadlines.
- Assign decision owners and success measures; identify assumptions and review triggers.
- Publish a concise narrative, roadmap and trade-offs; gather feedback from affected teams.

## Common Mistakes

- A technology shopping list is not a strategy.
- An aspirational roadmap without capacity or dependencies is not executable.
- Ignoring current strengths creates unnecessary re-platforming.

## Anti-Patterns

- Mandating an enterprise rewrite without outcome evidence.
- Promising dates or savings with no baseline or stakeholder commitment.

## Example Implementation Guidance

Example: a payment platform has long lead times and frequent integration failures. Establish baseline delivery and failure measures; compare improving modular boundaries, contract testing and selective extraction against wholesale microservice migration. Choose staged improvements with owners and checkpoints, and revisit extraction only if independent deployment needs remain.

## Example Prompts For AI Assistants

- Draft a technical strategy from the business objectives and observed constraints; include options, decisions, non-goals, milestones, measures and dependencies.
- Challenge this modernization roadmap for untested assumptions, organizational constraints and alternatives with lower cost or risk.

## Review Checklist

- [ ] Outcome, baseline and decision owner are explicit.
- [ ] Alternatives and non-goals are documented.
- [ ] Roadmap is sequenced by risk, dependency and capacity.
- [ ] Success measures and review triggers are agreed.

## Related Skills

- [Architecture Governance](architecture-governance.md)
- [Technical Debt Management](technical-debt-management.md)
- [Engineering Metrics and DORA](engineering-metrics-dora.md)

## References

- [Staff Engineer guides](https://staffeng.com/guides/)
