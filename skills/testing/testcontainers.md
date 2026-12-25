# Testcontainers Skill

## Purpose

Use Testcontainers to verify real infrastructure boundaries with disposable containers, especially PostgreSQL, Kafka and other dependencies whose behavior mocks cannot reproduce.

## When To Use This

- Running Testcontainers integration tests against real database or broker versions.
- Validating migrations, serialization, transaction isolation and infrastructure failures.
- Designing isolated container lifecycle and CI integration.

## When Not To Use This

- Pure business rules can be tested without infrastructure.
- Production load or resilience certification requires a representative environment.

## Core Principles

- Use production-compatible image versions and immutable test inputs.
- Use dynamically mapped ports and explicit readiness signals.
- Keep test state isolated and assert observable behavior.

## Recommended Practices

- Pin approved image versions; use the project-managed Testcontainers dependency version.
- Expose connection details dynamically (for example Spring service connections where supported).
- Use database migrations, test data builders and cleanup between tests.
- Separate fast unit tests from container-based suites; provision a supported container runtime in CI.
- Capture container logs on failure and bound startup and execution time.

## Common Mistakes

- Fixed host ports collide in parallel jobs.
- Sleeping for readiness creates flaky tests.
- Sharing mutable fixtures makes execution order significant.

## Anti-Patterns

- Replacing a database with an embedded substitute for dialect-specific verification.
- Using production credentials or network endpoints in tests.

## Example Implementation Guidance

Example: start a PostgreSQL container, run the same migration tool used in production, inject its mapped connection details, insert a record and assert a transaction rollback leaves no committed record. Test constraint violations and restart behavior separately. Use isolated schemas or databases for parallel tests; never assume container reuse is available on CI.

## Example Prompts For AI Assistants

- Apply Testcontainers to the persistence adapter. Identify the actual database version, migrations, lifecycle, readiness and cleanup strategy; implement a rollback regression test.
- Review container integration tests for deterministic isolation, dynamic ports, supported CI runtime and useful failure evidence.

## Review Checklist

- [ ] Image and dependency versions align with the project.
- [ ] Tests run against real migrated infrastructure.
- [ ] No fixed ports, production secrets or arbitrary sleeps.
- [ ] CI prerequisites and logs are documented.

## Related Skills

- [Spring Boot Testing](../spring-boot/testing-guidelines.md)
- [Testing Pyramid](../software-engineering/testing-pyramid.md)

## References

- [Testcontainers for Java](https://java.testcontainers.org/)
- [JUnit 5 integration](https://java.testcontainers.org/test_framework_integration/junit_5/)
