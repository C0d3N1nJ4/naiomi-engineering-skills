# SvelteKit Skill

## Purpose

Build SvelteKit applications using file-based routing, server and universal load functions, server-only boundaries, form actions and deployment adapters.

## When To Use This

- Implementing SvelteKit routes, server load functions or form actions.
- Reviewing SvelteKit SSR, hydration and client/server data boundaries.
- Deploying SvelteKit with the appropriate adapter and environment configuration.

## When Not To Use This

- A plain Svelte component library without SvelteKit routing is the task.
- A repository uses another frontend framework and does not need migration.

## Core Principles

- Keep server-only resources and secrets on the server.
- Use route loading and mutations according to the framework version.
- Prefer accessible HTML and progressive enhancement where practical.

## Recommended Practices

- Choose server load functions for privileged or private data; use universal load only for data safe in the client execution environment.
- Validate and authorize every server action or endpoint independently; never trust client validation.
- Use form actions and progressive enhancement for conventional forms where supported, preserving errors and entered values.
- Avoid per-request state in shared server module variables; scope user state to the request or appropriate client component.
- Use the repository-supported Svelte reactivity conventions and avoid unnecessary migrations.
- Select adapter and rendering mode per route and host; test SSR, hydration, redirects, authorization and direct navigation.

## Common Mistakes

- Returning a secret from a server load can expose it to the browser.
- Accessing browser globals during SSR can break route rendering.
- Relying only on protected layouts for mutation authorization misses direct requests.

## Anti-Patterns

- Storing session-specific data in global server stores.
- Using client-side redirects as the only access-control mechanism.

## Example Implementation Guidance

Example: define an authenticated portfolio editing route with a server load that returns only fields the current user may see. A server form action parses inputs, checks ownership and updates the record; on invalid input it returns field errors. The form works without client JavaScript and can be progressively enhanced. Test direct unauthorized POSTs and SSR.

## Example Prompts For AI Assistants

- Design SvelteKit routes with server load, form actions, authorization, error states and deployment adapter selection.
- Review this SvelteKit feature for SSR hazards, accidental secret exposure and shared server state.

## Review Checklist

- [ ] Server and client boundaries are explicit.
- [ ] Every privileged action validates authorization and inputs.
- [ ] SSR and no-JavaScript form behavior work where intended.
- [ ] Adapter and deployment configuration match the target.

## Related Skills

- [TypeScript](../programming-languages/typescript.md)
- [Web Accessibility](web-accessibility.md)
- [Frontend Architecture](frontend-architecture.md)

## References

- [SvelteKit load](https://svelte.dev/docs/kit/load)
- [SvelteKit form actions](https://svelte.dev/docs/kit/form-actions)
