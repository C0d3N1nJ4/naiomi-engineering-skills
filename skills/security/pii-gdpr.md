# PII and GDPR Skill

## Purpose

Help humans and AI assistants apply privacy-by-design practices to personal data and surface decisions requiring legal or privacy review.

## When To Use This

Use this skill when collecting, processing, sharing, profiling, retaining, exporting, or deleting information related to people.

## When Not To Use This

Do not present this skill as legal advice or infer lawful basis, jurisdiction, or retention policy without authorized review.

## Core Principles

- Process personal data lawfully, fairly, and transparently for explicit purposes.
- Minimize collection, access, retention, and exposure.
- Build accuracy, rights handling, security, and accountability into the system.

## Risks

- Unlawful processing, purpose creep, excessive retention, insecure transfer, reidentification, inaccurate data, rights-request failure, breach, and unreviewed automated decisions.

## Recommended Controls

Apply data protection by design through minimization, purpose and access controls, retention, rights workflows, pseudonymization, encryption, and accountable review.

## Recommended Practices

- Inventory data, purpose, lawful basis, owner, processors, location, recipients, and retention.
- Classify sensitive data and restrict access by role and purpose.
- Support access, correction, deletion, restriction, and portability where applicable.
- Use pseudonymization, encryption, and deletion propagation.
- Conduct required impact and transfer assessments with privacy/legal owners.

## Secure Defaults

- Collect optional data only with explicit need; restrict visibility; disable indefinite retention; exclude personal data from logs, analytics, and AI prompts by default.

## Common Mistakes

- Treating consent as the universal lawful basis.
- Calling hashed identifiers anonymous.
- Deleting from the primary database but not backups, indexes, or vendors.

## Anti-Patterns

- “Collect now, decide later.”
- Production personal data in tests.
- Dark patterns for privacy choices.

## Example Implementation Guidance

Create a data-flow record before implementation, minimize fields, attach retention and deletion behavior to each store, and test a complete rights request across caches, search, exports, and processors.

## Example Prompts For AI Assistants

```md
Use the PII and GDPR Skill to map this data flow. Identify purposes, minimization, retention, access, processors, rights handling, security controls, and questions for privacy/legal review.
```

## Review Checklist

- [ ] Purpose, authority, ownership, and data flows are documented.
- [ ] Collection, access, and retention are minimized.
- [ ] Rights and deletion propagate end to end.
- [ ] Privacy/legal decisions are made by authorized reviewers.

## Related Skills

- [Secure Coding Skill](secure-coding.md)
- [Secrets Management Skill](secrets-management.md)

## References

- [EU General Data Protection Regulation](https://eur-lex.europa.eu/eli/reg/2016/679/)
- [Skill Writing Standard](../../standards/skill-writing-standard.md)
