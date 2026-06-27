# Spring Boot Security Guidelines Skill

## Purpose

Help humans and AI assistants configure layered authentication, authorization, and secure defaults in Spring Boot applications.

## When To Use This

Use this skill for SecurityFilterChain configuration, method security, identity integration, CORS/CSRF decisions, secrets, and security tests.

## When Not To Use This

Do not invent identity policy, cryptography, or compliance requirements; obtain the organization’s approved controls for high-risk systems.

## Core Principles

- Deny by default and grant least privilege.
- Authentication does not replace authorization.
- Apply controls at trust boundaries and business operations.

## Recommended Practices

- Define explicit `SecurityFilterChain` beans and narrowly scoped matchers.
- Prefer established OAuth 2.0/OIDC resource-server support and validate issuer, audience, and token lifetime.
- Use method or use-case authorization for domain-sensitive actions.
- Keep secrets outside source control and redact credentials and tokens from telemetry.
- Keep CSRF enabled for cookie-authenticated browser flows; make CORS an explicit allow-list.

## Common Mistakes

- Permitting broad URL patterns accidentally.
- Disabling CSRF or CORS protections without understanding the client model.
- Trusting token claims without validating their source and meaning.

## Anti-Patterns

- Custom password hashing or token formats.
- Authorization only in the UI.
- Secrets in properties, images, logs, or test fixtures.

## Example Implementation Guidance

```java
@Bean
SecurityFilterChain api(HttpSecurity http) throws Exception {
    return http
            .authorizeHttpRequests(auth -> auth
                    .requestMatchers("/actuator/health").permitAll()
                    .anyRequest().authenticated())
            .oauth2ResourceServer(oauth -> oauth.jwt(Customizer.withDefaults()))
            .build();
}
```

Adapt CSRF and session policy to the actual client and credential transport.

## Testing Advice

Test anonymous, allowed, forbidden, expired, malformed, wrong-issuer, and cross-tenant cases. Use real filter chains in integration tests and verify business authorization cannot be bypassed through alternate endpoints.

## Example Prompts For AI Assistants

```md
Use the Spring Boot Security Guidelines Skill to threat-model and review this configuration. Report matcher gaps, trust assumptions, secret exposure, and missing security tests.
```

## Review Checklist

- [ ] Default access is denied.
- [ ] Token and identity validation is complete.
- [ ] Business operations enforce authorization.
- [ ] Browser, secret, audit, and tenant controls match the threat model.

## Related Skills

- [REST API Guidelines Skill](rest-api-guidelines.md)
- [Configuration Guidelines Skill](configuration-guidelines.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Logging Skill](../software-engineering/logging.md)

