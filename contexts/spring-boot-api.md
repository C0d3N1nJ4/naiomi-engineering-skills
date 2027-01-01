# Spring Boot API Project Context

## Scope

Use this context for a production HTTP API built with Java and Spring Boot. Treat repository instructions and established conventions as authoritative.

## Recommended Architecture

- Prefer a modular monolith unless independent deployment or scaling is justified.
- Organize each business capability into domain, application, and adapter boundaries.
- Keep controllers thin; place use-case orchestration in application services and business rules in the domain.
- Treat API and persistence models as boundary types rather than domain objects.
- Use API-first contracts and explicit transaction boundaries.

## Folder Structure

```text
src/
  main/java/com/example/service/
    <feature>/{domain,application,adapter/in,adapter/out}
    shared/{config,security,observability}
  main/resources/{application.yml,db/migration}
  test/java/com/example/service/
```

For a small service, conventional `controller/service/repository` packages are acceptable if dependency direction remains clear.

## Preferred Technologies

- Current project-supported Java LTS, Spring Boot, Gradle or Maven
- Spring MVC; use WebFlux only for a demonstrated reactive need
- Jakarta Validation, Spring Data, Flyway or Liquibase
- PostgreSQL by default for relational data
- OpenAPI, Micrometer, OpenTelemetry-compatible telemetry
- Testcontainers and WireMock or equivalent boundary-test tools

## Coding Standards

- Use constructor injection, immutable DTOs, and explicit validation.
- Return consistent problem details; never expose stack traces or persistence entities.
- Define timeouts, pagination, idempotency, and versioning where applicable.
- Keep transactions short and avoid remote calls inside them.
- Use structured logging with correlation identifiers and no sensitive data.

## Testing Strategy

- Unit-test domain rules and application decisions.
- Use slice tests for web and data adapters, contract tests for public APIs, and Testcontainers for database behavior.
- Keep a small set of end-to-end tests for critical journeys.
- Test authorization, validation, concurrency, migrations, failure recovery, and compatibility.

## Security Considerations

- Use OAuth 2.0/OIDC where identity federation is required and enforce authorization server-side.
- Validate all boundary inputs and use parameterized data access.
- Store secrets outside source control and rotate them.
- Apply least privilege to identities and database accounts.
- Threat-model public endpoints; control CORS, CSRF, rate limits, dependency risk, and sensitive logging.

## Deployment Approach

Build a reproducible OCI image, run as a non-root user, expose health/readiness signals, and deploy through CI/CD. Use externalized configuration, backward-compatible database migrations, rolling or canary rollout, resource limits, telemetry, and a tested rollback path.

## Useful Skills To Consult

- [Spring Boot REST API Guidelines](../skills/spring-boot/rest-api-guidelines.md)
- [Spring Boot Data Access Guidelines](../skills/spring-boot/data-access-guidelines.md)
- [Spring Boot Security Guidelines](../skills/spring-boot/security-guidelines.md)
- [Spring Boot Testing Guidelines](../skills/spring-boot/testing-guidelines.md)
- [OpenAPI Guidelines](../skills/api-design/openapi-guidelines.md)
- [Java 21 Guidelines](../skills/java/java-21-guidelines.md)
- [Testcontainers](../skills/testing/testcontainers.md)
- [Contract Testing](../skills/testing/contract-testing.md)
- [Transactional Outbox](../skills/distributed-systems/transactional-outbox.md)
- [Caching](../skills/distributed-systems/caching.md)
- [PostgreSQL](../skills/data-engineering/postgresql.md)
- [Database Migrations](../skills/data-engineering/database-migrations.md)
- [SQL Optimization](../skills/data-engineering/sql-optimization.md)

## AI Assistant Prompts

```text
Apply the Spring Boot API project context to this feature. Inspect the repository first, identify affected boundaries, and propose the smallest compatible design. Include API contract, validation, authorization, persistence, migration, observability, and test changes. Mark assumptions and do not change public contracts silently.
```

```text
Review this Spring Boot change for boundary leaks, transaction hazards, API compatibility, authorization gaps, unsafe logging, migration risk, and missing component or contract tests. Cite concrete files and distinguish defects from optional improvements.
```

