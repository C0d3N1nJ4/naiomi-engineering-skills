# Kotlin Skill

## Purpose

Write maintainable Kotlin applications using null safety, idiomatic domain types, structured coroutine concurrency and clear Java interoperability boundaries.

## When To Use This

- Implementing Kotlin domain models, service classes or Android code.
- Reviewing null safety, coroutine cancellation and Flow usage.
- Integrating Kotlin and Java APIs in a JVM project.

## When Not To Use This

- A repository explicitly uses Java or a different language and does not require migration.
- The task concerns Compose rendering behavior rather than Kotlin semantics.

## Core Principles

- Model absence explicitly; prefer immutable values.
- Keep concurrency scoped to an owner and preserve cancellation.
- Use idiomatic language features when they clarify intent.

## Recommended Practices

- Use data classes for value-like data and sealed hierarchies for closed alternatives; use exhaustive when expressions where appropriate.
- Use nullable types, safe calls and explicit fallback behavior; avoid unchecked non-null assertions.
- Treat Java platform types as potentially nullable until validated.
- Use suspend functions and structured scopes; choose supervised failure isolation deliberately and move blocking I/O off unsuitable dispatchers.
- Keep shared mutable state confined or synchronized; use Flow for asynchronous streams with explicit lifecycle.
- Use project-supported Kotlin and Gradle versions; test edge cases, cancellation and interop.

## Common Mistakes

- Catching broad exceptions can swallow coroutine cancellation.
- A suspend function does not automatically make blocking calls non-blocking.
- Data class copy is shallow, not a deep immutability guarantee.

## Anti-Patterns

- Using GlobalScope for work that belongs to a request or lifecycle.
- Adding !! to silence type errors without proving the invariant.

## Example Implementation Guidance

Example: model payment results as a sealed interface with accepted and rejected alternatives. Validate nullable fields at the Java/API boundary. Run two independent remote calls within a coroutineScope with explicit timeouts; if one fails, cancel sibling work unless independent partial results are required. Test null inputs, cancellation and error mapping.

## Example Prompts For AI Assistants

- Review Kotlin code for nullability, sealed-type modelling, Java interoperability and coroutine cancellation.
- Implement this use case using structured concurrency, explicit invariants and focused coroutine tests.

## Review Checklist

- [ ] Nullability and mutable state reflect domain semantics.
- [ ] Coroutine lifetimes, cancellation and blocking boundaries are explicit.
- [ ] Java interoperability and error handling are tested.
- [ ] Build and language versions follow repository conventions.

## Related Skills

- [Java Virtual Threads](../java/virtual-threads.md)
- [Clean Code](../software-engineering/clean-code.md)

## References

- [Kotlin coroutines basics](https://kotlinlang.org/docs/coroutines-basics.html)
- [Kotlin null safety](https://kotlinlang.org/docs/null-safety.html)
