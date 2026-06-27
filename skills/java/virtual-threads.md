# Java Virtual Threads Skill

## Purpose

Help humans and AI assistants use virtual threads for high-concurrency, blocking I/O workloads while preserving simple thread-per-task code.

## When To Use This

Use virtual threads when many independent tasks spend substantial time blocked on network, database, or file I/O.

## When Not To Use This

Do not use them to accelerate CPU-bound work, bypass downstream capacity limits, or conceal blocking inside synchronized or native code.

## Core Principles

- Virtual threads improve throughput, not single-task speed.
- Concurrency must remain bounded by downstream capacity.
- Thread-local assumptions and pinning require review.

## Recommended Practices

- Create one virtual thread per task; do not pool virtual threads.
- Limit database and remote concurrency with pools, semaphores, or rate limits.
- Use timeouts and cancellation and propagate diagnostic context safely.
- Measure carrier-thread pinning and resource saturation under realistic load.

## Common Mistakes

- Enlarging connection pools to match virtual-thread counts.
- Using `ThreadLocal` as unbounded per-request storage.
- Replacing all executors without workload measurements.

## Anti-Patterns

- Busy CPU loops on vast numbers of virtual threads.
- Long blocking operations while holding `synchronized` monitors.
- Fire-and-forget tasks without lifecycle or error ownership.

## Example Implementation Guidance

```java
try (var executor = Executors.newVirtualThreadPerTaskExecutor()) {
    var futures = requests.stream()
            .map(request -> executor.submit(() -> client.fetch(request)))
            .toList();
    for (var future : futures) future.get();
}
```

Define failure, timeout, and cancellation behavior before parallelizing calls.

## Testing Advice

Use load tests to compare throughput, tail latency, memory, pinning, and dependency saturation. Add deterministic tests for cancellation, interruption, timeout, and partial failure; avoid assertions tied to thread names.

## Example Prompts For AI Assistants

```md
Apply the Virtual Threads Skill to this blocking workload. Identify capacity limits, pinning risks, cancellation semantics, telemetry, and load tests.
```

## Review Checklist

- [ ] The workload is primarily blocking I/O.
- [ ] Downstream concurrency is bounded.
- [ ] Timeout, cancellation, and error ownership are explicit.
- [ ] Load tests verify benefits and resource safety.

## Related Skills

- [Java 21 Guidelines Skill](java-21-guidelines.md)
- [Performance Basics Skill](../software-engineering/performance-basics.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Observability Skill](../software-engineering/observability.md)

