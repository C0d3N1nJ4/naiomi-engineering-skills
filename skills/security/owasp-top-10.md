# OWASP Top 10 Skill

## Purpose

Help humans and AI assistants use the OWASP Top 10:2025 as an application-security awareness and review framework.

## When To Use This

Use this skill during design, implementation review, testing strategy, training, and security backlog creation.

## When Not To Use This

Do not treat the Top 10 as a complete threat model, compliance certification, or exhaustive vulnerability checklist.

## Core Principles

- Apply categories to system-specific assets and attack paths.
- Prefer prevention by design plus verification in depth.
- Revisit the official list when versions change.

## Risks

- Broken access control; security misconfiguration; software supply-chain failures; cryptographic failures; injection; insecure design; authentication failures; software/data integrity failures; logging/alerting failures; and mishandled exceptional conditions.

## Recommended Controls

Select preventive, detective, and recovery controls for each applicable category and verify them with system-specific evidence.

## Recommended Practices

- Map each applicable category to owners, controls, evidence, and tests.
- Combine code review, architecture review, dependency controls, dynamic testing, and operational detection.
- Prioritize by exploitability and business impact, not category order alone.

## Secure Defaults

- Deny access, minimize exposed features, parameterize data access, use approved cryptography, verify artifacts, and fail safely with actionable monitoring.

## Common Mistakes

- Checking category names without tracing real data flows.
- Assuming scanners cover design, authorization, and operational failures.

## Anti-Patterns

- “OWASP compliant” claims without scope or evidence.
- Closing findings because a web application firewall exists.

## Example Implementation Guidance

For a new endpoint, map identity, object authorization, input flow, dependencies, cryptography, failure behavior, and security telemetry to relevant categories, then attach test evidence.

## Example Prompts For AI Assistants

```md
Use the OWASP Top 10 Skill to assess this design against the 2025 categories. Report evidence, impact, controls, tests, and remaining uncertainty.
```

## Review Checklist

- [ ] The 2025 categories were applied to concrete flows.
- [ ] Findings are prioritized by system risk.
- [ ] Preventive and detective controls have evidence.
- [ ] Broader threat modeling still occurred.

## Related Skills

- [Secure Coding Skill](secure-coding.md)
- [Threat Modeling Skill](threat-modeling.md)

## References

- [OWASP Top 10:2025](https://owasp.org/Top10/)
- [Skill Writing Standard](../../standards/skill-writing-standard.md)
