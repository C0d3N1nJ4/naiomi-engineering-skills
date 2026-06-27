# Code Smells Skill

## Purpose

Help humans and AI coding assistants identify code patterns that suggest deeper design, readability, testing, or maintainability problems.

Code smells are signals for investigation. They are not automatic proof that code is wrong.

## When To Use This

Use this skill when:

- reviewing code for maintainability risks
- deciding where refactoring would help
- explaining why code feels hard to change
- assessing assistant-generated implementations
- preparing technical debt notes
- planning incremental improvements

## When Not To Use This

Do not use this skill when:

- the goal is to enforce formatting only
- code is generated, vendored, or intentionally mechanical
- a smell is already accepted as a tradeoff with documented rationale
- identifying smells would distract from an urgent correctness or security issue

## Core Principles

- A code smell is a prompt to inspect, not a verdict.
- Prioritize smells that increase change risk or hide defects.
- Understand the local context before refactoring.
- Prefer small improvements tied to current work.
- Some duplication or awkwardness is acceptable during migrations.
- Smell removal should make code easier to reason about.

## Recommended Practices

- Look for large classes, long methods, long parameter lists, duplicate logic, feature envy, primitive obsession, shotgun surgery, and inappropriate intimacy.
- In Java, inspect service classes that mix validation, persistence, mapping, authorization, and orchestration.
- Check whether tests are hard to write because dependencies or responsibilities are tangled.
- Trace how many files must change for a small behavior update.
- Ask whether names match domain concepts.
- Connect each smell to a concrete risk or maintenance cost.
- Recommend a refactor only when the benefit is clear.

## Common Mistakes

- Treating every smell as a mandatory fix.
- Reporting smells without explaining impact.
- Refactoring smells in unrelated code while implementing a feature.
- Confusing unfamiliar style with poor design.
- Ignoring tests when changing smelly code.
- Applying pattern names instead of describing the actual issue.

## Anti-Patterns

- God classes that own unrelated workflows and data.
- Long methods with multiple levels of abstraction.
- Primitive obsession such as passing raw strings for ids, statuses, or money.
- Flag arguments that switch between unrelated behaviors.
- Data clumps repeatedly passed together instead of modeled as a concept.
- Shotgun surgery where one small rule change requires edits across many classes.
- Speculative generality where unused extension points obscure simple behavior.

## Example Implementation Guidance

When reviewing Java code, turn a smell into a specific risk.

Example:

```java
public void update(String id, String status, String currency, BigDecimal amount) {
    // validation, authorization, persistence, notifications, and audit logging
}
```

Potential smells:

- primitive obsession: `id`, `status`, and `currency` may need domain types
- long method: multiple responsibilities may be hidden
- data clump: `currency` and `amount` may belong in a `Money` value object

For AI coding assistants:

- report smells with impact and suggested next step
- avoid large refactors unless requested
- distinguish high-risk smells from taste preferences
- recommend tests before changing complex smelly code
- connect smell findings to related skills such as refactoring or clean code

## Example Prompts For AI Assistants

```md
Use the Code Smells Skill to review this Java package. Prioritize smells that create correctness, testability, or change-risk problems.
```

```md
Apply the Code Smells Skill to identify the top three maintainability risks in this class and suggest minimal refactors.
```

```md
Use the Code Smells Skill to review this assistant-generated code before I accept it.
```

## Review Checklist

Before acting on smell findings, confirm:

- [ ] Each smell is tied to a concrete risk.
- [ ] The local context has been inspected.
- [ ] Suggested fixes are proportional.
- [ ] Behavior-changing refactors are called out.
- [ ] Tests or characterization steps are recommended for risky code.
- [ ] Generated or intentionally mechanical code is not over-reviewed.
- [ ] Findings distinguish maintainability issues from style preferences.
- [ ] Related skills are used for actual remediation.

## Related Skills

- [Refactoring Skill](refactoring.md)
- [Clean Code Skill](clean-code.md)
- [SOLID Principles Skill](solid-principles.md)
- [DRY, KISS, YAGNI Skill](dry-kiss-yagni.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Skill Template](../../templates/skill-template.md)
