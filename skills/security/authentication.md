# Authentication Skill

## Purpose

Help humans and AI assistants verify human and workload identities and manage authentication sessions safely.

## When To Use This

Use this skill for login, MFA, account recovery, sessions, service identity, and authentication review.

## When Not To Use This

Do not confuse authentication with authorization or build a custom identity provider without compelling, reviewed requirements.

## Core Principles

- Authentication assurance must match consequence and threat.
- Recovery and enrollment are authentication flows.
- Sessions and credentials require full lifecycle controls.

## Risks

- Credential stuffing, phishing, brute force, user enumeration, session fixation/hijacking, weak recovery, MFA bypass, and workload credential theft.

## Recommended Controls

Use standards-based identity, proportionate MFA, secure credential storage, abuse resistance, and complete session and recovery lifecycle controls.

## Recommended Practices

- Prefer standards-based identity providers and phishing-resistant MFA for sensitive access.
- Hash passwords using an approved adaptive password-hashing function.
- Rotate session identifiers after authentication and privilege changes.
- Rate-limit by multiple signals and notify users of meaningful security events.
- Use short-lived workload identity instead of shared static credentials.

## Secure Defaults

- MFA enabled for privileged users; generic login/recovery responses; secure, HttpOnly, SameSite cookies; short idle and appropriate absolute session limits.

## Common Mistakes

- Security questions, weak recovery, and permanent sessions.
- Logging credentials, tokens, or one-time codes.

## Anti-Patterns

- Home-grown password hashing.
- SMS presented as phishing-resistant authentication.
- Shared administrator accounts.

## Example Implementation Guidance

Centralize login with an approved provider, validate callbacks, establish a server-side session, rotate its ID, and reauthenticate before high-risk account changes.

## Example Prompts For AI Assistants

```md
Apply the Authentication Skill to this flow. Analyze enrollment, login, MFA, recovery, sessions, enumeration, rate limits, audit, and abuse tests.
```

## Review Checklist

- [ ] Assurance matches operation risk.
- [ ] Enrollment, recovery, and session lifecycle are secured.
- [ ] Enumeration and automated abuse are mitigated.
- [ ] Authentication failure paths are tested.

## Related Skills

- [Authorization Skill](authorization.md)
- [OAuth 2.0 and OIDC Skill](oauth2-oidc.md)

## References

- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [Skill Writing Standard](../../standards/skill-writing-standard.md)
