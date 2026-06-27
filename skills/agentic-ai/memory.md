# Agent Memory Skill

## Purpose

Help humans and AI assistants design short- and long-term memory that improves continuity without compromising privacy or correctness.

## When To Use This

Use memory when tasks span turns or sessions and durable user-approved facts materially improve future behavior.

## When Not To Use This

Do not store information merely because it appeared in a conversation, or use memory as a substitute for authoritative business data.

## Core Principles

- Memory is untrusted, fallible, and provenance-bearing.
- Store the minimum useful fact for the minimum useful time.
- Users need visibility, correction, deletion, and consent where appropriate.

## Recommended Practices

- Separate working state, episodic summaries, preferences, and authoritative records.
- Store source, subject, tenant, timestamp, confidence, expiry, and schema version.
- Retrieve by task relevance and authorization, not similarity alone.
- Resolve conflicts against authoritative sources and recent explicit user input.
- Summarize deliberately and test information loss.

## Common Mistakes

- Storing model inferences as user facts.
- Mixing tenants or identities.
- Allowing stale memory to silently override the current request.

## Anti-Patterns

- Infinite conversation transcripts as long-term memory.
- Hidden profiles users cannot inspect or delete.
- Secrets stored in embedding indexes.

## Example Implementation Guidance

Store “prefers concise weekly summaries” only after sufficient user signal, attach its origin and expiry, expose it for correction, and let the current request override it.

## Example Prompts For AI Assistants

```md
Apply the Agent Memory Skill to this product. Classify memory types, provenance, consent, retention, retrieval, conflict resolution, deletion, and tests.
```

## Review Checklist

- [ ] Memory has a justified user benefit.
- [ ] Provenance, identity, expiry, and authority are explicit.
- [ ] Users can correct and delete durable memory.
- [ ] Leakage, staleness, and summary-loss cases are tested.

## Related Skills

- [Context Engineering Skill](../ai-engineering/context-engineering.md)
- [AI Security Skill](../ai-engineering/ai-security.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)

