# Redis Skill

## Purpose

Use Redis data structures with deliberate key design, expiry, memory eviction, atomic operations, persistence and failover semantics.

## When To Use This

- Selecting Redis strings, hashes, sets, sorted sets or streams.
- Configuring Redis maxmemory eviction, RDB/AOF persistence or replication.
- Reviewing Redis atomic command boundaries, key namespaces and outage behavior.

## When Not To Use This

- Designing cache freshness independent of implementation; use Caching.
- A relational database is required for authoritative transactional invariants.

## Core Principles

- Choose structures based on actual access patterns and bounded size.
- Explicitly distinguish disposable cached data from data requiring recovery.
- Atomic command execution does not imply durable cross-system atomicity.

## Recommended Practices

- Use namespaced keys including natural isolation boundaries and versioning where needed.
- Choose expiry and eviction by workload; separate workloads with incompatible durability/eviction expectations.
- Use atomic built-in commands or reviewed Lua scripts for short multi-step updates; avoid long blocking operations.
- For retained state, select persistence and replication using measured recovery requirements; verify failover and write-loss windows.
- Configure TLS, ACLs and network restrictions; avoid storing credentials or unnecessary sensitive data.
- Monitor memory, evictions, latency, slow commands, replication and client saturation; use bounded scans for maintenance.

## Common Mistakes

- Using KEYS against large live datasets can block service.
- Assuming asynchronous replication prevents loss after failover is incorrect.
- A shared cache eviction policy can remove state needed by unrelated workloads.

## Anti-Patterns

- Relying on Redis as the sole ledger without a justified durability design.
- Using a simple expiring lock as proof of exclusive ownership after lease expiry.

## Example Implementation Guidance

Example: implement a disposable read cache and a separate rate-limit workload with bounded keys and expiry. Choose memory policy for each workload. Increment rate-limit counters with appropriate atomic expiration behavior, exercise concurrent requests, and define whether rate limiting fails open or closed based on risk. Test failover and avoid assuming rate-limit state survives every outage.

## Example Prompts For AI Assistants

- Review Redis key structures, memory policy, atomic operations, persistence and failover assumptions.
- Design a bounded Redis workload with explicit expiry, capacity, security and error handling.

## Review Checklist

- [ ] Redis data structures and key cardinality are justified.
- [ ] Expiry and eviction match durability requirements.
- [ ] Atomicity and replication limitations are documented.
- [ ] Capacity, security and recovery tests are included.

## Related Skills

- [Caching](../distributed-systems/caching.md)
- [Data Modelling](data-modelling.md)

## References

- [Redis key eviction](https://redis.io/docs/latest/develop/reference/eviction/)
- [Redis persistence](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/)
