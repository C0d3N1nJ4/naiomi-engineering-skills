# Python Skill

## Purpose

Develop maintainable Python services, libraries and AI tooling with explicit packaging, type annotations, resource management and deliberate synchronous or asyncio execution.

## When To Use This

- Implementing Python packages, services, scripts and reusable library APIs.
- Reviewing Python typing, virtual environments, dependency packaging and asyncio task lifecycle.
- Building testable Python adapters around external systems.

## When Not To Use This

- A short throwaway script has no durable packaging or service requirements.
- A repository requires a different supported language.

## Core Principles

- Make interfaces and side effects clear.
- Type annotations assist analysis but do not validate untrusted runtime data.
- Choose concurrency based on workload and dependency capabilities.

## Recommended Practices

- Use pyproject.toml and the repository-approved package/dependency manager; lock application dependencies as appropriate.
- Type public boundaries; validate incoming JSON or other external data with explicit checks or a supported validator.
- Use context managers for files, connections and other resources.
- Avoid mutable default arguments, implicit globals and silent exception swallowing.
- Use asyncio only when dependencies support nonblocking I/O; scope concurrent tasks, timeouts and cancellation.
- Test public behavior using isolated fixtures and deterministic dependencies; run linting and static checks in CI.

## Common Mistakes

- Using time.sleep inside an async function blocks the event loop.
- Assuming type hints enforce a schema at runtime permits invalid inputs.
- Mixing interpreter and dependency environments causes nonreproducible builds.

## Anti-Patterns

- Installing dependencies globally to fix project setup.
- Using bare except to conceal unexpected errors.

## Example Implementation Guidance

Example: define an annotated protocol for a document repository and a typed result model; validate network payloads before constructing the domain object. Use an injected HTTP client with bounded timeouts and an async context manager. Test malformed payloads, cancellation and dependency failure without requiring external credentials.

## Example Prompts For AI Assistants

- Review this Python package for typing, pyproject configuration, dependency isolation, resource cleanup and asyncio cancellation.
- Design a Python adapter with explicit runtime validation, typed interfaces and isolated tests.

## Review Checklist

- [ ] Supported Python version and dependencies are reproducible.
- [ ] External inputs are validated at runtime.
- [ ] Resource and task lifetimes are controlled.
- [ ] Linting, type checking and regression tests cover boundaries.

## Related Skills

- [Clean Code](../software-engineering/clean-code.md)
- [Error Handling](../software-engineering/error-handling.md)

## References

- [Python typing](https://docs.python.org/3/library/typing.html)
- [Python asyncio tasks](https://docs.python.org/3/library/asyncio-task.html)
- [Python packaging](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/)
