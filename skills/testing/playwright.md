# Playwright Skill

## Purpose

Use Playwright browser and API testing to validate critical user journeys and service contracts through observable behavior, with isolated fixtures and diagnostic traces.

## When To Use This

- Building Playwright browser and API tests with the request fixture and role locators.
- Diagnosing flaky Playwright tests using trace viewer and auto-waiting.
- Designing cross-browser critical path coverage.

## When Not To Use This

- Testing pure business logic or a narrow service boundary more cheaply.
- Performance benchmarking or exhaustive accessibility certification is the primary objective.

## Core Principles

- Prefer user-visible behavior and web-first assertions.
- Isolate browser contexts and mutable server state.
- Test critical journeys rather than every UI permutation.

## Recommended Practices

- Use role, label or deliberate test-ID locators; avoid DOM structure coupling.
- Use awaited assertions rather than fixed sleeps.
- Create deterministic test data with API setup and cleanup; isolate accounts across workers.
- Use request fixtures for HTTP checks without unnecessary browser sessions.
- Configure bounded retries for diagnosis, trace on first retry, and restrict artifact access because traces may contain sensitive data.
- Pin dependencies and install matching browser binaries in CI.

## Common Mistakes

- A retry can conceal an intermittent defect.
- Shared accounts cause interference in parallel jobs.
- Using screenshots as the sole assertion misses business outcomes.

## Anti-Patterns

- Replacing every unit test with an end-to-end journey.
- Disabling assertions or increasing timeouts indiscriminately to make CI green.

## Example Implementation Guidance

Example: create an order via an API fixture, navigate to the order page using an isolated browser context, locate the order by its accessible name, assert the visible status, cancel it and confirm the API reflects the change. Clean up the fixture even after failure. Record traces only under an appropriate data-retention policy.

## Example Prompts For AI Assistants

- Design Playwright tests for the checkout journey using role locators, isolated fixtures, API setup, web-first assertions and trace diagnostics.
- Review flaky tests and identify the actual synchronization or data isolation defect before modifying timeout settings.

## Review Checklist

- [ ] Critical journeys and API assertions are explicit.
- [ ] Locators are stable and assertions await real conditions.
- [ ] Parallel state is isolated.
- [ ] CI installs browsers and retains appropriate diagnostics.

## Related Skills

- [Testing Pyramid](../software-engineering/testing-pyramid.md)
- [Testing Strategy](../spec-kit/testing-strategy-guidance.md)

## References

- [Playwright best practices](https://playwright.dev/docs/best-practices)
- [API testing](https://playwright.dev/docs/api-testing)
