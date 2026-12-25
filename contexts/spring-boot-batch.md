# Spring Boot Batch Processing Context

## Scope

Use this context for Spring Boot 4.x applications that execute finite, restartable bulk-processing jobs with Spring Batch. Use streaming or messaging instead when continuous low-latency processing is the primary requirement.

## Recommended Architecture

- Model jobs as explicit steps with stable inputs, outputs, restart semantics, and ownership.
- Prefer chunk-oriented processing for large record sets and tasklets for bounded operational work.
- Separate readers, processors, writers, and business rules.
- Store job metadata in a durable database and treat job parameters as part of instance identity.
- Design partitioning or parallelism only after a correct single-worker implementation exists.

## Folder Structure

```text
src/main/java/com/example/batch/
  <job>/{config,reader,processor,writer,listener}
  shared/{config,validation,observability}
src/test/java/com/example/batch/
```

## Preferred Technologies

- Spring Boot 4.x, Spring Batch, Spring JDBC or JPA as appropriate
- A durable relational job repository
- Testcontainers and Spring Batch test utilities
- Scheduler or platform job controller kept separate from business processing

## Coding Standards

- Make steps restartable and writers idempotent where practical.
- Use bounded chunk sizes and explicit transaction boundaries.
- Validate job parameters before execution and avoid secrets in parameters or execution context.
- Distinguish skippable data errors from retryable infrastructure errors and fatal configuration errors.
- Do not load an entire dataset into memory.
- Version file formats, database queries, and execution-context state used across restarts.

## Testing Strategy

- Test readers, processors, and writers independently plus complete job flows.
- Cover restart after failure, duplicate launch, empty input, malformed records, skip limits, retry exhaustion, rollback, and partial output.
- Use production-like data volumes for performance tests and the real database engine for integration tests.
- Verify that reruns do not corrupt or duplicate outputs.

## Security Considerations

Authorize job launch and stop operations, restrict input and output locations, validate file paths and formats, encrypt sensitive data, and redact job metadata. Apply least privilege to job and business database accounts.

## Deployment Approach

Run jobs as isolated, observable workloads with resource limits and a clear concurrency policy. Export job and step duration, counts, failures, skips, retries, throughput, and freshness. Define operational procedures for restart, abandon, rerun, and cleanup.

## Useful Skills To Consult

- [Spring Boot Data Access Guidelines](../skills/spring-boot/data-access-guidelines.md)
- [Spring Boot Testing Guidelines](../skills/spring-boot/testing-guidelines.md)
- [Spring Boot Observability Guidelines](../skills/spring-boot/observability-guidelines.md)
- [Error Handling](../skills/software-engineering/error-handling.md)
- [Performance Basics](../skills/software-engineering/performance-basics.md)
- [Data Pipelines](../skills/data-engineering/data-pipelines.md)
- [Data Quality](../skills/data-engineering/data-quality.md)

## AI Assistant Prompts

```text
Apply the Spring Boot Batch context. Define job parameters, instance identity, step boundaries, chunk and transaction sizes, restart and idempotency behavior, skip/retry policy, concurrency, telemetry, and failure-recovery tests.
```

```text
Review this batch change for non-restartable state, duplicate output, unbounded memory, incorrect transaction boundaries, unsafe skip or retry rules, concurrent-launch hazards, sensitive metadata, and missing recovery tests.
```
