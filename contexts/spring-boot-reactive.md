# Spring Boot Reactive Application Context

## Scope

Use this context for a Spring Boot 4.x application with a demonstrated need for end-to-end non-blocking I/O, streaming, or high concurrency under I/O-bound workloads. Do not select WebFlux solely because it is newer or appears faster.

## Recommended Architecture

- Use Spring WebFlux and Reactor consistently from inbound adapters through outbound I/O.
- Keep domain logic synchronous and side-effect-light where possible; isolate reactive orchestration in application and adapter layers.
- Prefer reactive drivers and clients, including R2DBC and `WebClient`.
- Make demand, cancellation, timeouts, retry policy, and resource bounds explicit.
- Choose Spring MVC with virtual threads when dependencies are blocking and reactive composition adds little value.

## Folder Structure

```text
src/main/java/com/example/service/
  <feature>/{domain,application,adapter/in/web,adapter/out}
  shared/{config,security,observability}
src/test/java/com/example/service/
```

## Preferred Technologies

- Spring Boot 4.x, Spring WebFlux, Reactor, Spring Security reactive support
- R2DBC for relational non-blocking access; reactive drivers for other stores
- `WebClient`, Reactor Test, Testcontainers, Micrometer, and BlockHound where compatible

## Coding Standards

- Never call `block()`, use blocking clients, or perform unbounded CPU work on event-loop threads.
- Compose pipelines with `map`, `flatMap`, and focused operators; avoid deeply nested publishers.
- Preserve cancellation and context; do not use `ThreadLocal` for request or security state.
- Put timeouts at remote boundaries and retry only transient, idempotent operations with bounded backoff.
- Bound concurrency, buffers, request bodies, streams, and fan-out.
- Use `Mono<Void>` for completion, not `null`, and handle empty results distinctly from failures.

## Testing Strategy

- Unit-test publishers with `StepVerifier`, including errors, empty results, cancellation, time, and backpressure.
- Use WebFlux slice tests for HTTP boundaries and Testcontainers with reactive drivers.
- Detect accidental blocking and test behavior under slow consumers, dependency latency, retry exhaustion, and disconnects.
- Load-test with realistic concurrency and verify event-loop saturation, memory, and tail latency.

## Security Considerations

Use `SecurityWebFilterChain` and reactive method security. Read identity from the reactive security context, validate streaming input incrementally, prevent cross-tenant publisher composition, and avoid leaking sensitive values through Reactor checkpoints or logs.

## Deployment Approach

Tune connection pools, event-loop resources, memory limits, and graceful shutdown from measurements. Export latency, active connections, pool saturation, dropped signals, retries, and event-loop health.

## Useful Skills To Consult

- [Spring Boot REST API Guidelines](../skills/spring-boot/rest-api-guidelines.md)
- [Spring Boot Security Guidelines](../skills/spring-boot/security-guidelines.md)
- [Spring Boot Observability Guidelines](../skills/spring-boot/observability-guidelines.md)
- [Performance Basics](../skills/software-engineering/performance-basics.md)
- [Error Handling](../skills/software-engineering/error-handling.md)

## AI Assistant Prompts

```text
Apply the Spring Boot Reactive context. First justify WebFlux over MVC with virtual threads, then trace every dependency for blocking behavior. Define cancellation, backpressure, timeout, retry, context propagation, resource bounds, telemetry, and reactive tests.
```

```text
Review this reactive change for hidden blocking, unbounded concurrency or buffering, broken cancellation, unsafe retries, context loss, event-loop CPU work, memory retention, and missing slow-consumer tests.
```
