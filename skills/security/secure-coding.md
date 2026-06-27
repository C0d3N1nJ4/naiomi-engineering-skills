# Secure Coding Skill

## Purpose

Help humans and AI assistants prevent, detect, and safely handle security defects throughout implementation.

## When To Use This

Use this skill for production code, reviews, dependency changes, data handling, integrations, and security-sensitive fixes.

## When Not To Use This

Do not treat it as a substitute for threat modeling, platform controls, penetration testing, or specialist review.

## Core Principles

- Validate at trust boundaries and encode or parameterize at the sink.
- Deny by default and minimize privilege, data, and attack surface.
- Fail closed without leaking sensitive detail.

## Risks

- Injection, broken access control, unsafe deserialization, path traversal, SSRF, race conditions, secret exposure, insecure dependencies, and resource exhaustion.

## Recommended Controls

Use layered validation, authorization, safe APIs, resource limits, dependency controls, and security telemetry based on the system threat model.

## Recommended Practices

- Use maintained framework security controls and safe APIs.
- Apply authorization to every operation and object.
- Bound input size, time, memory, concurrency, and retries.
- Pin, scan, and promptly update dependencies.
- Log security events without credentials or personal data.

## Secure Defaults

- Reject unknown fields and invalid states.
- Disable unused endpoints and features.
- Use encrypted transport, secure cookies, restrictive permissions, and generic client errors.

## Common Mistakes

- Blacklist validation, string-built queries, and authorization only in the UI.
- Catching exceptional conditions and continuing in an unsafe state.

## Anti-Patterns

- Custom cryptography.
- Secrets committed to code.
- Trusting “internal” traffic automatically.

## Example Implementation Guidance

Use parameterized queries, normalize and constrain file paths to an approved root, validate outbound URLs against policy, and test both expected and malicious inputs.

## Example Prompts For AI Assistants

```md
Apply the Secure Coding Skill to review this change. Rank concrete vulnerabilities, identify trust boundaries, and propose minimal fixes and security tests.
```

## Review Checklist

- [ ] Inputs, outputs, and exceptional states are safe.
- [ ] Authorization and resource limits are enforced.
- [ ] Dependencies and secrets are controlled.
- [ ] Abuse and failure paths are tested.

## Related Skills

- [Threat Modeling Skill](threat-modeling.md)
- [OWASP Top 10 Skill](owasp-top-10.md)

## References

- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
- [Skill Writing Standard](../../standards/skill-writing-standard.md)
