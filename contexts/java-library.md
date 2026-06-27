# Java Library Project Context

## Scope

Use this context for a reusable Java library consumed by applications or other libraries. Public API stability and a small dependency footprint are primary concerns.

## Recommended Architecture

- Keep a narrow public API and hide implementation packages.
- Separate API, implementation, optional integrations, and test fixtures.
- Use modules only when they clarify strong boundaries or runtime requirements.
- Design extension points intentionally; prefer composition over inheritance.
- Treat binary, source, behavioral, and serialization compatibility as distinct contracts.

## Folder Structure

```text
src/
  main/java/com/example/library/
    api/
    internal/
  test/java/com/example/library/
  testFixtures/java/
docs/
gradle/
```

For multiple integrations, use a multi-module build such as `library-core`, `library-<integration>`, and `library-bom`.

## Preferred Technologies

- Project-supported Java baseline and Gradle or Maven
- JUnit 5 and focused assertion/property-testing libraries
- Javadoc and generated API documentation
- Static analysis, formatting, and dependency locking or verification
- `japicmp`, Revapi, or equivalent compatibility checks
- Maven Central-compatible publishing and artifact signing where public

## Coding Standards

- Minimize exported types, dependencies, mutable state, and reflection requirements.
- Use records for transparent value carriers and sealed types only for deliberately closed hierarchies.
- Document nullability, threading, ownership, exceptions, lifecycle, and complexity.
- Avoid exposing third-party types unless they are part of the intended contract.
- Preserve deterministic behavior and provide actionable error messages.

## Testing Strategy

- Unit-test public behavior, invariants, error contracts, and concurrency.
- Add property or fuzz tests for broad input spaces.
- Compile and run consumer fixtures against supported Java/build-tool combinations.
- Test module-path behavior, serialization, shading, and integrations where applicable.
- Gate releases on API compatibility and reproducible artifacts.

## Security Considerations

- Validate untrusted inputs and set resource bounds.
- Avoid unsafe deserialization, uncontrolled reflection, and surprising network or filesystem access.
- Keep dependencies minimal and monitor vulnerabilities and provenance.
- Never log or retain caller data unexpectedly.
- Document security-sensitive defaults and a vulnerability-reporting process.

## Deployment Approach

Publish immutable signed artifacts, source and Javadoc archives, checksums, module metadata, changelog, and migration notes. Use semantic versioning according to the documented compatibility policy and validate a staging repository before release.

## Useful Skills To Consult

- [Java 21 Guidelines](../skills/java/java-21-guidelines.md)
- [Gradle Guidelines](../skills/java/gradle-guidelines.md)
- [Records](../skills/java/records.md)
- [Sealed Classes](../skills/java/sealed-classes.md)
- [SOLID Principles](../skills/software-engineering/solid-principles.md)
- [API Versioning](../skills/api-design/api-versioning.md)

## AI Assistant Prompts

```text
Apply the Java Library context to this API change. Inspect the supported Java baseline and compatibility policy. Minimize public surface and dependencies; analyze source, binary, behavioral, module, and serialization compatibility; update Javadoc, consumer tests, and migration notes.
```

```text
Review this Java library release for accidental API exposure, incompatible signatures or behavior, unsafe mutability, undocumented threading/nullability, dependency leakage, module-path issues, and missing compatibility tests.
```

