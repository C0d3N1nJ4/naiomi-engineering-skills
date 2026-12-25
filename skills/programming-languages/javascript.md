# JavaScript Skill

## Purpose

Write modern JavaScript with predictable ECMAScript modules, Promise handling, event-loop awareness and safe browser or Node.js API use.

## When To Use This

- Implementing JavaScript ES modules, async functions and Promise workflows.
- Diagnosing stale requests, unhandled rejections and asynchronous ordering problems.
- Reviewing runtime behavior or browser/Node compatibility in JavaScript.

## When Not To Use This

- Static type modelling dominates the task; TypeScript may be a better fit.
- A framework-specific rendering lifecycle is the main concern.

## Core Principles

- Use explicit module and runtime boundaries.
- Make asynchronous failures and cancellation observable.
- Prefer understandable built-in constructs and avoid hidden mutation.

## Recommended Practices

- Use const by default and let for necessary reassignment; use descriptive names and explicit equality.
- Align module format with the target runtime, package configuration and build tools.
- Check HTTP response status and parse external data safely; handle rejection paths and cleanup.
- Use AbortController for supported cancellable operations and guard against stale results.
- Choose sequential or concurrent Promise execution deliberately; bound concurrency for large collections.
- Avoid injecting untrusted HTML or dynamic code; use safe DOM APIs and test browser/runtime compatibility.

## Common Mistakes

- Fetch may resolve for HTTP error statuses.
- Promise.all rejects early but does not automatically cancel other work.
- Async functions can still block the event loop with heavy synchronous computation.

## Anti-Patterns

- Using eval for data transformation.
- Adding global mutable state to coordinate unrelated asynchronous tasks.

## Example Implementation Guidance

Example: implement a search field that starts a request for the current term and aborts the previous request when the term changes. Check response status, validate its shape and ignore results from stale request generations. Handle network errors separately from intentional cancellation; test out-of-order responses.

## Example Prompts For AI Assistants

- Review JavaScript Promise flows for missing awaits, rejected promises, stale results and cleanup.
- Implement an abortable request helper using supported runtime APIs; test failure, cancellation and response ordering.

## Review Checklist

- [ ] Module format and supported environments are explicit.
- [ ] Network and Promise errors are handled.
- [ ] Async work does not update stale state.
- [ ] Untrusted values and DOM output are safe.

## Related Skills

- [TypeScript](typescript.md)
- [Secure Coding](../security/secure-coding.md)

## References

- [MDN JavaScript guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide)
- [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController)
