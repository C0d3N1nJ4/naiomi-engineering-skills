# OAuth 2.0 and OpenID Connect Skill

## Purpose

Help humans and AI assistants implement delegated authorization with OAuth 2.0 and user authentication with OpenID Connect.

## When To Use This

Use this skill for browser/mobile login, API access delegation, service clients, and identity-provider integration.

## When Not To Use This

Do not use access tokens as proof of login, invent grant types, or implement an authorization server casually.

## Core Principles

- OAuth grants API access; OIDC adds an identity layer.
- Validate every token for its intended recipient and context.
- Follow current security best practice, not legacy examples.

## Risks

- Redirect manipulation, code interception, token substitution/replay, mix-up, consent phishing, overbroad scopes, refresh-token theft, and confused clients.

## Recommended Controls

Use current standard flows, exact redirects, sender binding where appropriate, complete token validation, least scopes, and secure token lifecycle management.

## Recommended Practices

- Use authorization code flow with PKCE.
- Require exact registered redirect URIs and `state`; use OIDC `nonce` where applicable.
- Validate issuer, audience, signature, expiry, and authorized party as required.
- Use sender-constrained or rotated refresh tokens where appropriate.
- Prefer short-lived, audience-restricted access tokens.

## Secure Defaults

- PKCE required; implicit and resource-owner-password flows disabled; least scopes; no tokens in URLs; discovery and keys fetched only from trusted issuers.

## Common Mistakes

- Sending ID tokens to APIs as access tokens.
- Accepting any token signed by a known key.
- Storing browser tokens in exposed persistent storage.

## Anti-Patterns

- Wildcard redirect URIs.
- Shared client secrets in public clients.
- One access token accepted by every service.

## Example Implementation Guidance

Use a mature library, register exact callbacks, bind authorization responses to the initiating session, validate tokens locally or by approved introspection, and test key rotation and provider outages.

## Example Prompts For AI Assistants

```md
Apply the OAuth 2.0 and OIDC Skill to this flow. Identify actors, tokens, audiences, PKCE/state/nonce handling, storage, logout, rotation, and protocol abuse tests.
```

## Review Checklist

- [ ] OAuth and OIDC responsibilities are distinct.
- [ ] Current secure flows and exact redirects are used.
- [ ] Token validation and storage are complete.
- [ ] Replay, rotation, callback, and outage cases are tested.

## Related Skills

- [JWT Guidelines Skill](jwt-guidelines.md)
- [Authentication Skill](authentication.md)

## References

- [OAuth 2.0 Security Best Current Practice (RFC 9700)](https://www.rfc-editor.org/rfc/rfc9700.html)
- [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0-18.html)
- [Skill Writing Standard](../../standards/skill-writing-standard.md)
