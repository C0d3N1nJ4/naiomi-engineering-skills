# Performance Review Checklist

Define measurable targets before optimization and compare against a baseline.

## Workload and Targets

- [ ] User journey, traffic shape, payload/data size, concurrency, and growth assumptions are documented.
- [ ] Latency percentiles, throughput, availability, and resource/cost targets are explicit.
- [ ] Test data and environment represent production sufficiently.

## Measurement Quality

- [ ] Baseline and changed results use repeatable methods.
- [ ] Warm-up, caching, connection pools, background work, and coordinated omission are considered.
- [ ] CPU, memory, allocation/GC, I/O, network, database, and dependency signals are captured.
- [ ] Measurements include p50/p95/p99 and error rate, not averages alone.

## Application and Data

- [ ] Algorithms, allocations, serialization, payloads, and blocking behavior are appropriate.
- [ ] Query plans, indexes, query counts, transactions, locks, and connection pools are reviewed.
- [ ] Caches have justified keys, bounds, TTL, invalidation, and stampede controls.
- [ ] Batching, pagination, compression, and concurrency are bounded.

## Distributed and Operational Behavior

- [ ] End-to-end latency budgets assign time to dependencies.
- [ ] Timeouts, retries, queues, backpressure, and overload behavior avoid amplification.
- [ ] Autoscaling signals react before saturation and respect downstream capacity.
- [ ] Degradation and recovery under peak or dependency slowness are tested.

## Regression and Decision

- [ ] Results are segmented by important endpoint, tenant, payload, or operation.
- [ ] Correctness and security are preserved by optimizations.
- [ ] Performance regression tests or production alerts protect critical paths.
- [ ] Trade-offs in complexity, cost, and maintainability are documented.

## Outcome

- Decision: Meets targets / Conditional / Does not meet targets
- Evidence and follow-ups: [Links]

## Related Guidance

- [Checklists catalog](README.md)
- [Performance Basics](../skills/software-engineering/performance-basics.md)
