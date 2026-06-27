# JWT Guidelines Skill

## Purpose

Help humans and AI assistants issue, validate, store, and rotate JSON Web Tokens safely.

## When To Use This

Use JWTs when a signed, bounded, interoperable claim set is required across trust boundaries.

## When Not To Use This

Do not use JWTs for server-side sessions by default, as encrypted storage, or when immediate revocation is essential without supporting infrastructure.

## Core Principles

- A JWT is a token format, not an authentication or authorization design.
- Signature validation alone is insufficient.
- Claims and algorithms are issuer- and token-type-specific contracts.

## Risks

- Algorithm confusion, weak keys, key-ID abuse, token substitution, replay, leakage, excessive lifetime, claim collision, and sensitive payload disclosure.

## Recommended Controls

Allow-list algorithms and issuers, validate the complete claim contract, separate token types, minimize lifetime, and rotate trusted keys safely.

## Recommended Practices

- Allow-list algorithms and trusted issuers.
- Validate signature, issuer, audience, expiry, not-before, and token-specific claims.
- Separate token types by audience, key, or explicit type.
- Use short expirations, secure transport/storage, key rotation, and bounded clock skew.
- Treat claims as untrusted until full validation completes.

## Secure Defaults

- Asymmetric signing where trust distribution benefits; minimal claims; no personal secrets; rejected unknown issuer, algorithm, audience, or token type.

## Common Mistakes

- Decoding without verifying.
- Putting authorization truth permanently into long-lived claims.
- Accepting keys or URLs supplied by the token.

## Anti-Patterns

- `alg: none`.
- JWTs in query strings.
- Logging complete tokens.

## Example Implementation Guidance

Configure a maintained JOSE library with fixed issuer, audience, algorithms, and trusted key source; validate token purpose before mapping claims to a principal.

## Example Prompts For AI Assistants

```md
Use the JWT Guidelines Skill to review issuance and validation. Check algorithms, keys, claims, token type, lifetime, storage, replay, rotation, and negative tests.
```

## Review Checklist

- [ ] JWT is justified for the use case.
- [ ] Complete issuer/audience/type validation occurs.
- [ ] Lifetime, storage, replay, and rotation are controlled.
- [ ] Malformed and substituted tokens are tested.

## Related Skills

- [OAuth 2.0 and OIDC Skill](oauth2-oidc.md)
- [Secrets Management Skill](secrets-management.md)

## References

- [JSON Web Token Best Current Practices (RFC 8725)](https://www.rfc-editor.org/rfc/rfc8725.html)
- [Skill Writing Standard](../../standards/skill-writing-standard.md)
