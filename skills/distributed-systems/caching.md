# Caching Skill

## Purpose

Design cache-aside and distributed caching strategies for read-heavy workloads with explicit freshness, TTL, invalidation and cache stampede controls.

## When To Use This

- Designing Redis or other distributed cache-aside caching.
- Handling TTL, invalidation, cache stampede and stale data.
- Reducing dependency latency based on measured access patterns.

## When Not To Use This

- The workload does not show a measurable benefit.
- The data requires authoritative fresh reads and no safe stale policy exists.

## Core Principles

- The authoritative store owns truth; define tolerable staleness explicitly.
- Cache failures are expected and must not silently corrupt business behavior.
- Cache keys must include the relevant authorization or tenant boundary.

## Recommended Practices

- Select local versus distributed cache using latency and coherence requirements.
- Define key namespace, version, TTL jitter, capacity and eviction strategy.
- Invalidate after authoritative writes; address concurrent stale repopulation with versions or bounded freshness.
- Use request coalescing or bounded locking for hot keys; protect the backing store during cache loss.
- Measure hit ratio, miss latency, memory, evictions and backing-store load.
- Avoid caching sensitive data unless data policy explicitly permits it.

## Common Mistakes

- Relying on TTL alone when immediate invalidation is required.
- Using one global tenant-independent key leaks data.
- Expiring all popular keys simultaneously causes load spikes.

## Anti-Patterns

- Treating a volatile cache as durable system of record.
- Failing open on stale authorization or other security-critical decisions.

## Example Implementation Guidance

Example: cache a product catalog read by product ID and locale with a bounded TTL and jitter. After a successful database update, invalidate the key and handle concurrent fill races with version checks or a documented staleness bound. Coalesce hot-key misses, limit fallback concurrency, and test eviction, stale reads and cache failure against a database load budget.

## Example Prompts For AI Assistants

- Design Redis cache-aside for this read path; quantify freshness requirement, key isolation, invalidation, stampede protection and outage behavior.
- Review the cache implementation for stale data races, tenant isolation, capacity and fallback overload.

## Review Checklist

- [ ] Cache purpose and measurable target are stated.
- [ ] Freshness, TTL and invalidation semantics are explicit.
- [ ] Failure and concurrency behavior are tested.
- [ ] Keys, data policy and observability are reviewed.

## Related Skills

- [Performance Basics](../software-engineering/performance-basics.md)
- [Observability](../software-engineering/observability.md)

## References

- [Cache-aside pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside)
