# Skill Writing Standard

This standard defines how every skill document in `naiomi-engineering-skills` must be written so that it is useful for humans and AI coding assistants.

Skills are reusable instruction packs for recurring engineering tasks. A good skill helps an assistant know when to act, how to act, what to avoid, and how to present useful results to a human.

## Scope

This standard applies to documents stored in `skills/` and to any skill-like templates or adapter outputs derived from them.

It does not replace:

- repository-specific engineering standards
- tool-specific adapter rules
- project-level instructions
- human judgment during high-risk work

## Required Structure

Every skill document must include these sections in this order:

1. Title
2. Purpose
3. When to use this
4. When not to use this
5. Core principles
6. Recommended practices
7. Common mistakes
8. Anti-patterns
9. Example implementation guidance
10. Example prompts for AI assistants
11. Review checklist
12. Related skills
13. References

Use [templates/skill-template.md](../templates/skill-template.md) as the starting point for new skills.

## Writing Requirements

Skill documents must be:

- task-oriented
- explicit about scope
- readable by humans without tool-specific context
- actionable for AI coding assistants
- concise enough to load into assistant context when needed
- clear about what must not be inferred
- grounded in engineering outcomes, not vague preferences

Avoid writing skills as essays. A skill should behave like an operating guide.

## Section Guidance

### Title

The title must name the task or capability directly.

Good examples:

- Code Review Skill
- Dependency Upgrade Skill
- Test Planning Skill

Avoid clever, ambiguous, or tool-specific names.

### Purpose

The purpose must explain:

- what the skill helps accomplish
- who or what should use it
- the expected result

Do not use the purpose section for background history or broad philosophy.

### When To Use This

This section must list concrete triggers.

Good triggers include:

- task type
- user intent
- repository state
- artifact being created
- risk being evaluated

The assistant should be able to decide whether the skill applies from this section alone.

### When Not To Use This

This section must define boundaries.

Include cases where:

- another skill is more appropriate
- missing context would make the skill unsafe
- the task requires human decision-making first
- the skill could produce misleading output

This section is required because assistants need clear stop conditions.

### Core Principles

Core principles must describe durable judgment.

They should explain how to make tradeoffs, not just list activities.

Example:

```md
- Prefer narrow, reversible changes when the current behavior is uncertain.
```

### Recommended Practices

Recommended practices must be concrete actions that usually improve the task outcome.

Use verbs. Avoid vague statements such as "be careful" unless followed by a specific behavior.

### Common Mistakes

Common mistakes are errors that well-intentioned users or assistants often make.

Each mistake should explain why it matters.

Example:

```md
- Reviewing only the changed lines and missing behavior that depends on nearby call sites.
```

### Anti-Patterns

Anti-patterns are recurring approaches that should generally be avoided.

They should be distinct from common mistakes. A mistake can be accidental; an anti-pattern is a flawed method or habit.

Example:

```md
- Treating a generated plan as approved implementation scope.
```

### Example Implementation Guidance

This section must show how the skill affects real work.

Good guidance includes:

- input assumptions
- recommended sequence of actions
- expected outputs
- validation method
- risk handling

Examples must be labeled as examples and must not be presented as universal rules.

### Example Prompts For AI Assistants

Prompts must help humans invoke the skill clearly.

Good prompts:

- name the skill
- define the task
- define the scope
- state expected output
- preserve human control over risky decisions

Prompts must not encourage assistants to bypass review, hide uncertainty, or make irreversible changes without approval.

### Review Checklist

The checklist must help maintainers verify that the skill is ready to use.

Checklist items should be objective where possible.

### Related Skills

Related skills must point to skills that commonly complement or constrain this one.

Do not list every nearby topic. Keep links useful.

### References

References should link to supporting standards, checklists, playbooks, templates, examples, or external materials.

Prefer repository-local references when possible.

## Assistant Compatibility

Skills must be useful across GitHub Copilot, Claude, Cursor, Codex, Spec Kit, MCP clients, and future tools.

To preserve portability:

- keep shared skills tool-neutral
- put tool-specific behavior in `adapters/`
- avoid relying on hidden assistant memory
- avoid requiring a specific chat interface
- describe required inputs explicitly
- separate required behavior from examples

## Human Control And Safety

Skills must make human decision points visible.

A skill should tell an assistant when to:

- ask for missing context
- stop before making high-risk changes
- surface assumptions
- report uncertainty
- recommend review
- prefer a reversible path

Skills must not ask assistants to:

- ignore repository instructions
- bypass tests or review
- invent policy
- conceal uncertainty
- use secrets or credentials
- make destructive changes without explicit approval

## Metadata Guidance

Plain Markdown remains the source of truth. The [machine-readable registry](../skills/registry.json) is generated from each skill's title and required metadata sections.

The registry uses schema version 1. Each entry contains:

- `id`: stable category/filename slug without the Markdown extension, for example `architecture/domain-driven-design`.
- `category`: the skill's top-level folder.
- `path`: repository-relative Markdown source path.
- `title`: the level-one heading.
- `description`: the Purpose section.
- `when_to_use` and `when_not_to_use`: the original usage boundaries as Markdown text.

Keep IDs stable; renaming or moving a skill changes its ID and requires a migration note for consumers. Metadata must remain meaningful and concise. Regenerate with `python scripts/generate_skill_registry.py` and commit the output; CI rejects stale registries. A schema version identifies the registry format, not a version of individual skills. Do not invent owners, review dates, or compatibility claims.

Native Agent Skills packages are derived with `python scripts/generate_agent_skills.py`. Package names use the `naiomi-` prefix and the skill ID with slashes replaced by hyphens; names are checked for collisions and format limits. Exported instructions retain the source Markdown and usage boundaries. Do not edit generated packages; change the canonical skill instead.

## Quality Bar

A skill is ready to publish when:

- a human can understand when to use it
- an assistant can apply it without guessing the scope
- the non-use cases are clear
- examples are realistic
- prompts are safe and reviewable
- related materials are linked
- the skill does not duplicate another skill
- the skill improves a recurring engineering workflow

## Maintenance

Skills should be reviewed when:

- related standards change
- assistant behavior expectations change
- examples become stale
- new tools require adapter updates
- repeated misuse reveals unclear instructions

When changing an established skill, document any behavior change that affects downstream adapters, MCP resources, templates, or examples.
