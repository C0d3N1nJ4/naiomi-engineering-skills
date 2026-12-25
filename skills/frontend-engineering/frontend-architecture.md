# Frontend Architecture Skill

## Purpose

Design frontend architecture around feature boundaries, reusable components, state ownership, API integration, rendering strategy and measured web performance.

## When To Use This

- Planning a frontend application structure and feature modules.
- Choosing SSR, static rendering or client rendering based on user and deployment constraints.
- Reviewing design-system boundaries, state ownership and frontend performance.

## When Not To Use This

- A pure server-side service has no web interface.
- A narrow framework-specific syntax question needs only the matching framework guide.

## Core Principles

- Organize by user capability and ownership rather than generic technical layers alone.
- Keep authoritative business rules and authorization on the server.
- Make user experience, maintainability and performance measurable.

## Recommended Practices

- Separate routes, feature UI, application state, API clients and shared design primitives.
- Distinguish local UI state, URL state, remote cached state and durable server state.
- Choose rendering strategy using content visibility, interaction, latency, caching and hosting requirements.
- Define API contracts, runtime validation, loading, empty, error, offline and retry states.
- Use shared accessible design tokens and components without forcing one universal abstraction.
- Measure real user performance and bundle impact; split code at meaningful boundaries and avoid premature optimizations.
- Test component behavior, contract integration and critical end-to-end flows.

## Common Mistakes

- Using one global store for unrelated local and remote state creates coupling.
- Duplicating backend authorization in the browser as the only enforcement is unsafe.
- Selecting microfrontends without independent team/deployment needs adds overhead.

## Anti-Patterns

- A shared components directory that owns business workflows for every feature.
- Changing framework or introducing microfrontends without a documented problem.

## Example Implementation Guidance

Example: structure a portfolio application around projects, profile and authentication features. Reuse shared accessible form and layout primitives, keep remote data in the selected request/query mechanism, and retain filtering in URL state when shareable. Choose SSR for routes that need initial content or authenticated server loading; keep authorization on APIs. Verify performance and key user journeys.

## Example Prompts For AI Assistants

- Propose a frontend architecture for this app with feature ownership, state categories, rendering, accessible components, API contracts and tests.
- Review this frontend design for coupling, duplicated state, inaccessible interactions, loading/error gaps and unmeasured performance assumptions.

## Review Checklist

- [ ] Feature boundaries and state ownership are explicit.
- [ ] Server authorization and API contracts remain authoritative.
- [ ] Rendering choice and performance objectives are justified.
- [ ] Accessibility and critical user journeys are verified.

## Related Skills

- [SvelteKit](sveltekit.md)
- [React](react.md)
- [Web Accessibility](web-accessibility.md)
- [REST API Design](../api-design/rest-api-design.md)

## References

- [MDN web performance](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance)
