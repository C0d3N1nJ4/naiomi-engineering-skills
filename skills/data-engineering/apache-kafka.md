# Apache Kafka Skill

## Purpose

Implement Apache Kafka producers and consumers with partition keys, consumer groups, offset commits, schema compatibility and verified delivery semantics.

## When To Use This

- Implementing Apache Kafka producer or consumer processing.
- Designing partition keys, consumer groups, offset commits and rebalances.
- Reviewing broker acknowledgement, schema evolution or Kafka transaction semantics.

## When Not To Use This

- A point-to-point task queue is sufficient and Kafka is not required.
- Designing database-to-broker consistency; use Transactional Outbox.

## Core Principles

- Ordering is scoped to a partition, not a whole topic.
- Specify publication and consumption guarantees separately.
- Treat event contracts as versioned data interfaces.

## Recommended Practices

- Choose a stable key for ordering and distribute load; assess partition count against throughput and consumer concurrency.
- Use appropriate producer acknowledgement, idempotence and timeout settings; handle send failures explicitly.
- Commit offsets after required effects succeed; make externally stored effects idempotent and coordinate them with durable deduplication.
- Use Kafka transactions for supported read-process-write flows only when all relevant boundaries participate and consumers use appropriate isolation.
- Define schema compatibility, retry/quarantine policy, retention, replay permissions and consumer group ownership.
- Test duplicates, rebalances, poison records and broker failure; monitor lag age, throughput and under-replication.

## Common Mistakes

- Using a random key breaks aggregate ordering.
- Committing offsets before effects succeed risks loss.
- Kafka exactly-once processing does not automatically make external database writes exactly once.

## Anti-Patterns

- Infinite retries on permanently invalid events.
- Resetting a production consumer group without assessing replay side effects.

## Example Implementation Guidance

Example: publish order events keyed by order ID with a versioned schema. A consumer writes a projection and a processed-event identifier in one database transaction before committing its offset. If offset commit fails, replay is safe because the duplicate is detected. Test consumer restart and rebalances, then define permitted offset-reset procedures.

## Example Prompts For AI Assistants

- Design Kafka producer and consumer behavior including partitions, group membership, acknowledgement, offsets, schema and replay safety.
- Review Kafka transactions and external side effects; identify duplicate/loss windows and failure tests.

## Review Checklist

- [ ] Key, partition and consumer-group ownership are explicit.
- [ ] Offset and effect ordering is correct.
- [ ] Schema evolution, quarantine and replay are tested.
- [ ] Delivery claims match actual boundaries.

## Related Skills

- [Transactional Outbox](../distributed-systems/transactional-outbox.md)
- [Kafka Platform Context](../../contexts/kafka-platform.md)
- [Contract Testing](../testing/contract-testing.md)

## References

- [Apache Kafka design and delivery semantics](https://kafka.apache.org/44/design/design/)
