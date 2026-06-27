# Specification Guidance Skill

## Purpose

Help humans and AI assistants turn a product idea into a reviewable, implementation-independent specification that aligns outcomes, users, scope, requirements, and success measures.

## When To Use This

Use this when starting or revising a feature specification, especially before architecture or implementation planning.

## When Not To Use This

Do not use it to invent product decisions, approve scope, or replace a short bug report whose behavior and fix are already unambiguous.

## Core Principles

- Describe the user problem and desired outcome before proposing a solution.
- Separate confirmed facts, assumptions, open questions, and decisions.
- Make scope boundaries and observable success explicit.
- Preserve traceability from goals to requirements, criteria, plans, tasks, and tests.
- Use domain language that stakeholders can review.

## Recommended Practices

- Identify users, stakeholders, current behavior, pain points, and desired outcomes.
- Include goals, non-goals, functional requirements, quality attributes, constraints, dependencies, risks, and open questions.
- Give requirements stable identifiers such as `REQ-001`.
- Define measurable success signals and relevant operational expectations.
- Resolve material ambiguities with stakeholders before planning.
- Keep architecture choices out of the specification unless they are genuine constraints.

## Common Mistakes

- Describing screens or components without explaining the user outcome.
- Using subjective terms such as “fast,” “secure,” or “intuitive” without measures.
- Hiding unresolved questions inside confident prose.
- Allowing scope to grow through examples that are not labeled non-normative.

## Anti-Patterns

- A specification that is an implementation plan in disguise.
- A feature catalog with no user problem or success measure.
- Treating generated content as stakeholder-approved.
- Declaring every conceivable edge case in scope.

## Example Implementation Guidance

Given “let customers save a cart,” first establish who can save it, how long it persists, what happens to price or availability changes, and how success is measured. Produce:

1. Problem statement and desired outcome.
2. Personas and primary journeys.
3. Goals and non-goals.
4. Numbered requirements and quality attributes.
5. Assumptions, dependencies, risks, and open questions.
6. Success measures and links to acceptance criteria.

Do not select storage technology in this artifact unless the repository or stakeholder has already imposed it.

## Example Prompts For AI Assistants

### GitHub Copilot Spec Kit

```text
/speckit.specify Add saved carts for signed-in retail customers. Create a technology-neutral specification with personas, user journeys, goals, non-goals, numbered requirements, measurable success criteria, assumptions, dependencies, edge cases, and open questions. Do not invent unresolved product policy; mark it NEEDS CLARIFICATION.
```

```text
Review this Spec Kit specification for ambiguous language, hidden implementation decisions, missing scope boundaries, untestable requirements, and contradictions. Return proposed edits plus a decision log; do not silently resolve product questions.
```

## Review Checklist

- [ ] The problem, users, and desired outcomes are clear.
- [ ] Goals, non-goals, and scope boundaries are explicit.
- [ ] Requirements are uniquely identified and testable.
- [ ] Quality attributes and success measures are measurable.
- [ ] Assumptions, dependencies, risks, and open questions are visible.
- [ ] The specification avoids unnecessary implementation choices.
- [ ] Stakeholder decisions are distinguishable from generated suggestions.

## Related Skills

- [Requirements Guidance Skill](requirements-guidance.md)
- [Acceptance Criteria Guidance Skill](acceptance-criteria-guidance.md)
- [Risk Assessment Guidance Skill](risk-assessment-guidance.md)
- [Implementation Plan Guidance Skill](implementation-plan-guidance.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Requirements Guidance Skill](requirements-guidance.md)

