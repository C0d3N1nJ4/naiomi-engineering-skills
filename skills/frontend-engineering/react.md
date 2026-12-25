# React Skill

## Purpose

Design React components and hooks with explicit state ownership, pure rendering, effects for external synchronization and predictable component composition.

## When To Use This

- Building React components, hooks, state and effect logic.
- Reviewing unnecessary effects, stale closures and list keys.
- Designing React data loading within the repository-supported framework.

## When Not To Use This

- A project uses SvelteKit or another framework and no React integration is needed.
- The request concerns backend APIs without a UI component.

## Core Principles

- Render from props and state without side effects.
- Keep state at the smallest common owner that needs it.
- Use effects to synchronize outside React rather than derive ordinary render data.

## Recommended Practices

- Keep props and state immutable; use functional updates when depending on previous state.
- Derive filtered and computed values during render when appropriate; memoize only for measured costs.
- Follow hook rules, declare dependencies accurately and clean subscriptions or pending asynchronous work.
- Use stable keys tied to domain identity; avoid positional keys for reorderable lists.
- Use the project framework or query cache for server data, error and loading states; avoid duplicate sources of truth.
- Test observable behavior with accessible roles and meaningful user actions.

## Common Mistakes

- Copying props into state causes synchronization bugs.
- Omitting dependencies to prevent effect reruns creates stale closures.
- Effects that initiate mutations on mount can duplicate unintended operations.

## Anti-Patterns

- Mutating state arrays in place.
- Using a global state library for every local input.

## Example Implementation Guidance

Example: implement an order list with a search input stored locally and filtered results derived during render. Let the query layer own remote order state. Use stable order IDs as keys and handle selection in event callbacks. For an external subscription, register an effect with complete dependencies and cleanup; test changing selection and unmounting.

## Example Prompts For AI Assistants

- Review React components for state ownership, unnecessary effects, hook dependencies and stable keys.
- Design this React feature with accessible composition, explicit loading/error states and focused user-facing tests.

## Review Checklist

- [ ] Rendering is pure and derived state is not duplicated.
- [ ] Effects synchronize external systems and clean up.
- [ ] State ownership and list identity are meaningful.
- [ ] Tests cover user behavior and failure states.

## Related Skills

- [TypeScript](../programming-languages/typescript.md)
- [Frontend Architecture](frontend-architecture.md)
- [Web Accessibility](web-accessibility.md)

## References

- [React: you might not need an effect](https://react.dev/learn/you-might-not-need-an-effect)
- [React: choosing state structure](https://react.dev/learn/choosing-the-state-structure)
