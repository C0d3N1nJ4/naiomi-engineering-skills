# Performance Basics Skill

## Purpose

Help humans and AI coding assistants reason about basic software performance without guessing, over-optimizing, or hiding correctness problems.

This skill covers measurement, algorithmic complexity, resource use, I/O, database access, Java runtime considerations, and practical review habits.

## When To Use This

Use this skill when:

- reviewing code that may affect latency, throughput, memory, or cost
- investigating slow behavior
- designing data processing or API endpoints
- adding loops, database calls, external calls, or caching
- evaluating assistant-generated implementations for performance risks

## When Not To Use This

Do not use this skill when:

- correctness is not yet established
- performance requirements are unknown and the code path is not critical
- specialized tuning requires profiling, load testing, or runtime expertise
- security, data integrity, or user safety would be weakened by optimization

## Core Principles

- Measure before making significant performance changes.
- Correctness comes before speed.
- Optimize the important path, not every path.
- Algorithmic complexity usually matters more than micro-optimizations.
- I/O, database access, network calls, and contention often dominate runtime.
- Caching adds invalidation, consistency, and memory tradeoffs.

## Recommended Practices

- Identify the performance target: latency, throughput, memory, startup time, or cost.
- Estimate input sizes and growth patterns.
- Avoid repeated database or network calls inside loops unless intentionally batched.
- Choose appropriate data structures such as `HashMap` for lookup-heavy paths.
- In Java, avoid unnecessary object churn in hot paths after measuring.
- Use pagination, streaming, batching, or backpressure for large data sets.
- Add timeouts to external calls.
- Validate performance changes with benchmarks, profiling, logs, metrics, or load tests.
- Keep performance-sensitive code readable and documented.

## Common Mistakes

- Optimizing code without measuring the bottleneck.
- Using caching as a first response to unclear slowness.
- Fetching large data sets into memory when streaming or pagination is needed.
- Creating N+1 query patterns.
- Blocking threads in high-concurrency paths without understanding capacity.
- Ignoring tail latency.
- Replacing clear code with clever code for negligible gain.

## Anti-Patterns

- Database queries inside per-item loops for request-scale collections.
- Unbounded in-memory caches.
- Global locks around high-traffic operations.
- Synchronous external calls in bulk processing without timeout or concurrency control.
- Loading entire files, result sets, or queues into memory by default.
- Benchmarking unrealistic toy cases and generalizing the results.

## Example Implementation Guidance

For Java code, first inspect data access and algorithmic behavior.

Example:

```java
// Risky for large lists if this calls the database each time.
for (Order order : orders) {
    Customer customer = customerRepository.findById(order.customerId());
    summaries.add(toSummary(order, customer));
}

// Prefer batching when the repository supports it.
Map<CustomerId, Customer> customers = customerRepository.findAllById(customerIds);
for (Order order : orders) {
    summaries.add(toSummary(order, customers.get(order.customerId())));
}
```

For AI coding assistants:

- state assumptions about input size and criticality
- inspect loops, I/O, queries, allocation, and concurrency
- avoid speculative micro-optimizations
- propose measurement when performance claims matter
- call out correctness and consistency risks from caching or concurrency changes

## Example Prompts For AI Assistants

```md
Use the Performance Basics Skill to review this Java endpoint for obvious latency, memory, database, and external-call risks.
```

```md
Apply the Performance Basics Skill to this slow job. Identify likely bottlenecks and propose measurements before code changes.
```

```md
Use the Performance Basics Skill to check this assistant-generated algorithm for complexity and scaling issues.
```

## Review Checklist

Before accepting the change, confirm:

- [ ] The relevant performance goal is named.
- [ ] Input sizes and growth assumptions are considered.
- [ ] Expensive I/O is not repeated unnecessarily.
- [ ] Database access avoids obvious N+1 patterns.
- [ ] Memory use is bounded for large inputs.
- [ ] Timeouts and backpressure are considered where appropriate.
- [ ] Caching has clear invalidation and consistency behavior.
- [ ] Performance claims are measured or clearly labeled as assumptions.

## Related Skills

- [Observability Skill](observability.md)
- [Logging Skill](logging.md)
- [Refactoring Skill](refactoring.md)
- [Testing Pyramid Skill](testing-pyramid.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Skill Template](../../templates/skill-template.md)
