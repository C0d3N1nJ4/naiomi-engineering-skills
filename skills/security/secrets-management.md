# Secrets Management Skill

## Purpose

Help humans and AI assistants control credentials, keys, certificates, and tokens throughout their lifecycle.

## When To Use This

Use this skill for application credentials, CI/CD, cloud access, signing/encryption keys, third-party tokens, and incident response.

## When Not To Use This

Do not classify public identifiers or ordinary configuration as secrets, and do not invent cryptographic key management without specialist input.

## Core Principles

- Prefer eliminating static secrets through workload identity.
- Secrets have creation, distribution, use, rotation, revocation, and destruction stages.
- Access is least-privilege, attributable, and auditable.

## Risks

- Source/history leakage, log and artifact exposure, overbroad access, shared credentials, stale secrets, insecure delivery, and ineffective rotation.

## Recommended Controls

Prefer workload identity, centralize secret storage, scope access, automate lifecycle operations, audit use, and scan every likely disclosure path.

## Recommended Practices

- Store secrets in an approved manager and inject them only at runtime.
- Use short-lived, scoped, unique credentials per workload and environment.
- Encrypt in transit and at rest; audit reads and changes.
- Automate rotation and rehearse emergency revocation.
- Scan commits, artifacts, images, logs, and collaboration systems.

## Secure Defaults

- No secret fallback values; access denied unless explicitly granted; secrets redacted from errors and telemetry; production credentials unavailable to developer workstations by default.

## Common Mistakes

- Environment variables assumed inherently safe.
- Rotation that updates storage but not consumers.
- Reusing one credential across services.

## Anti-Patterns

- Secrets in source, prompts, URLs, or container images.
- Long-lived cloud access keys.
- Encryption keys stored beside encrypted data without separation.

## Example Implementation Guidance

Authenticate the workload to a secret manager using platform identity, request only its database credential, cache briefly in memory if needed, and test rotation without downtime.

## Example Prompts For AI Assistants

```md
Apply the Secrets Management Skill to this system. Inventory secrets, reduce static credentials, define access, injection, rotation, revocation, scanning, auditing, and tests.
```

## Review Checklist

- [ ] Static secrets are minimized and centrally managed.
- [ ] Access, delivery, and audit are least-privilege.
- [ ] Rotation and emergency revocation work end to end.
- [ ] Repositories and artifacts are scanned.

## Related Skills

- [Secure Coding Skill](secure-coding.md)
- [Zero Trust Skill](zero-trust.md)

## References

- [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- [Skill Writing Standard](../../standards/skill-writing-standard.md)
