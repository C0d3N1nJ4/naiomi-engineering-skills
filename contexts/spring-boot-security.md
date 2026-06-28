# Spring Boot Security Project Context

## Scope

Use this context for a Spring Boot 4.x application whose primary concerns include authentication, authorization, identity federation, or security-sensitive APIs. Treat repository instructions and the deployed identity provider as authoritative.

## Recommended Architecture

- Keep authentication at the system boundary and authorization close to protected operations.
- Use Spring Security's component-based configuration with explicit `SecurityFilterChain` beans.
- Prefer OAuth 2.0/OIDC resource server or client support over custom token handling.
- Model permissions around business capabilities; do not scatter role-name checks through controllers.
- Separate browser session, machine-to-machine, and public endpoint policies when their threat models differ.

## Folder Structure

```text
src/main/java/com/example/service/
  security/{config,authentication,authorization,audit}
  <feature>/{domain,application,adapter}
src/test/java/com/example/service/
  security/
```

## Preferred Technologies

- Spring Boot 4.x, Spring Security 7.x, Java 21 or 25
- OAuth 2.0/OIDC, JWT resource server, or opaque-token introspection
- Spring Authorization Server only when operating an authorization server is a deliberate product decision
- Jakarta Validation, secure external secret storage, Micrometer, and Testcontainers

## Coding Standards

- Configure request authorization with deny-by-default rules and explicit public endpoints.
- Use `AuthorizationManager` and method security for business operations requiring fine-grained decisions.
- Validate token issuer, audience, signature, time claims, and intended token type.
- Keep CSRF protection enabled for browser-authenticated state-changing requests; configure CORS narrowly.
- Never log credentials, session identifiers, authorization headers, tokens, or sensitive claims.
- Use modern password encoders only when local passwords are unavoidable.

## Testing Strategy

- Test unauthenticated, unauthorized, allowed, expired-token, wrong-audience, and cross-tenant cases.
- Use Spring Security test support for request and method authorization.
- Test filter-chain ordering, CSRF, CORS, logout, session fixation, and security headers where applicable.
- Use realistic signed tokens or an identity-provider test boundary for integration tests.

## Security Considerations

Threat-model trust boundaries and administrative paths. Apply least privilege, short credential lifetimes, key rotation, secure cookies, rate limits, audit events, and safe failure responses. Avoid accepting identity or tenant information from untrusted request fields when it must come from authenticated claims.

## Deployment Approach

Load keys and client secrets from a secret manager, validate issuer metadata over trusted TLS, and expose no sensitive actuator data publicly. Alert on authentication anomalies and authorization denials without recording secrets.

## Useful Skills To Consult

- [Spring Boot Security Guidelines](../skills/spring-boot/security-guidelines.md)
- [Authentication](../skills/security/authentication.md)
- [Authorization](../skills/security/authorization.md)
- [OAuth 2.0 and OpenID Connect](../skills/security/oauth2-oidc.md)
- [JWT Guidelines](../skills/security/jwt-guidelines.md)
- [Threat Modeling](../skills/security/threat-modeling.md)

## AI Assistant Prompts

```text
Apply the Spring Boot Security project context. Identify trust boundaries, authentication mechanisms, protected operations, token and session handling, CSRF/CORS requirements, audit needs, and negative security tests. Prefer Spring Security 7 component configuration and deny by default.
```

```text
Review this Spring Boot security change for filter-chain gaps, confused-deputy risks, missing object-level authorization, unsafe token validation, sensitive logging, insecure browser defaults, and incomplete denial-path tests.
```
