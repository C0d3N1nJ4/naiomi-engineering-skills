# TypeScript Skill

## Purpose

Use strict TypeScript to model domain and API boundaries with discriminated unions, narrowing, generics and explicit runtime validation of untrusted data.

## When To Use This

- Writing TypeScript interfaces, data models and typed modules.
- Reviewing strict compiler options, discriminated unions and unsafe casts.
- Defining reusable frontend or Node.js APIs with type-safe boundaries.

## When Not To Use This

- Working in a plain JavaScript repository without a migration requirement.
- Runtime validation alone is the task; static types are not a substitute.

## Core Principles

- Treat types as an executable design aid at compile time.
- Treat external payloads as unknown until runtime checks establish their shape.
- Prefer precise types to unnecessary abstractions.

## Recommended Practices

- Enable strict checking for new projects and migrate legacy projects incrementally.
- Represent finite states with tagged unions and exhaustive handling; distinguish optional from nullable properties.
- Use unknown for untrusted values and narrow or parse them before use; avoid any and unchecked assertions.
- Keep type-only imports distinct where required by build settings; align module resolution with runtime and bundler.
- Use generics for meaningful type relationships, not to disguise dynamic data.
- Run type checking separately if the bundler only transpiles; test runtime validation independently.

## Common Mistakes

- Casting JSON as a domain type bypasses runtime validation.
- Overuse of non-null assertions obscures real data states.
- Duplicating generated API types creates drift.

## Anti-Patterns

- Disabling strict mode to avoid a localized typing issue.
- Using as any to force compatibility instead of addressing the boundary.

## Example Implementation Guidance

Example: parse an API response from unknown into a validated order model. Represent fetching state as idle, loading, success with data, or error with a message. Narrow by the discriminant when rendering so loading states cannot access nonexistent results. Run the compiler and test malformed responses.

## Example Prompts For AI Assistants

- Review TypeScript for strictness, unknown-to-domain validation, tagged unions and unsafe assertions.
- Implement a typed response parser and exhaustive UI state handling with runtime tests.

## Review Checklist

- [ ] Compiler settings align with runtime and project constraints.
- [ ] Untrusted values are validated before narrowing.
- [ ] Impossible states are excluded by types where practical.
- [ ] Type checking and runtime tests both run in CI.

## Related Skills

- [JavaScript](javascript.md)
- [Frontend Architecture](../frontend-engineering/frontend-architecture.md)

## References

- [TypeScript narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html)
- [TypeScript strict](https://www.typescriptlang.org/tsconfig/strict.html)
