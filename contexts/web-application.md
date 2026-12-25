# Web Application Project Context

## Scope

Use this context for a browser-facing web application built with a supported frontend framework such as SvelteKit or React. The repository's framework, version, rendering model and deployment constraints remain authoritative.

## Recommended Architecture

- Organize user capabilities into feature modules with clear routing, UI and API boundaries.
- Separate local interaction state, navigational URL state, remote cached state and durable server state.
- Keep shared components focused on reusable accessible primitives and design tokens.
- Select SSR, static rendering or client rendering per route and hosting requirements.
- Keep authorization, authoritative validation and business invariants on the server.

## Folder Structure

```text
src/
  routes/ or app/
  features/<capability>/{components,services,state,tests}
  shared/{ui,api,validation,styles}
tests/e2e/
```

Adapt this structure to the framework's routing and server-only conventions rather than introducing unnecessary parallel folders.

## Preferred Technologies

- TypeScript with strict checking and runtime boundary validation
- Repository-supported SvelteKit or React tooling; use the established package manager and lockfile
- Semantic HTML, responsive CSS and accessible design-system primitives
- OpenAPI or reviewed API types; use the framework-supported data loading and mutation mechanisms
- Unit/component tests and Playwright for important browser journeys

## Coding Standards

- Keep rendering pure or framework-appropriate and avoid duplicated state.
- Model loading, empty, success, error and retry behavior explicitly.
- Use accessible names, native controls, keyboard behavior and deliberate focus management.
- Keep server-only dependencies, configuration and secrets out of the browser bundle.
- Avoid unnecessary dependencies; measure bundle and interaction performance before optimization.

## Testing Strategy

- Unit-test pure domain presentation rules and validation.
- Component-test observable behavior and keyboard interaction.
- Verify API contracts, unauthorized access, stale requests, retry and error behavior.
- Run critical browser journeys using isolated fixtures and accessible locators.
- Test SSR and hydration when applicable; supplement automated accessibility checks with keyboard and assistive-technology testing.

## Security Considerations

- Treat client input and client-side authorization claims as untrusted.
- Authorize every privileged server operation; protect authentication cookies and CSRF-sensitive requests as appropriate.
- Use safe output rendering, validate destinations and avoid untrusted HTML or dynamic code execution.
- Never ship private API keys, session secrets or server-only database credentials to browsers.
- Minimize telemetry and test artifacts that contain personal data.

## Deployment Approach

Build with the locked dependency set and supported runtime. Select the framework adapter or hosting strategy deliberately; verify routing, caching, runtime configuration, authentication and asset delivery in a production-like environment. Promote immutable artifacts with smoke tests and a compatible rollback plan.

## Useful Skills To Consult

- [Frontend Architecture](../skills/frontend-engineering/frontend-architecture.md)
- [SvelteKit](../skills/frontend-engineering/sveltekit.md)
- [React](../skills/frontend-engineering/react.md)
- [Web Accessibility](../skills/frontend-engineering/web-accessibility.md)
- [TypeScript](../skills/programming-languages/typescript.md)
- [JavaScript](../skills/programming-languages/javascript.md)
- [Playwright](../skills/testing/playwright.md)
- [API Security](../skills/api-design/api-security.md)

## AI Assistant Prompts

```text
Apply the Web Application context. Inspect the existing framework and routing conventions first. Design feature boundaries, rendering and state ownership, server authorization, API validation, accessible interactions, failure states and focused tests. Do not introduce a new framework without a documented reason.
```

```text
Review this web feature for duplicated state, server-to-browser secret leakage, stale requests, inaccessible controls, missing authorization, hydration hazards, unmeasured performance changes and regression coverage. Cite concrete files and distinguish defects from optional improvements.
```
