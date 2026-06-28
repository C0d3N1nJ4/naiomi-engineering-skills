# Spring Boot WebSocket Project Context

## Scope

Use this context for real-time Spring Boot 4.x applications using WebSocket, STOMP messaging, user destinations, or broker relays. Use Server-Sent Events instead when communication is only server-to-client and reconnection semantics are sufficient.

## Recommended Architecture

- Treat the HTTP handshake, inbound messages, subscriptions, broker, and outbound delivery as distinct trust boundaries.
- Keep message handlers thin and delegate use cases to application services.
- Define stable destination conventions for application input, topics, queues, and user-specific delivery.
- Use the simple broker for modest single-instance workloads; use a broker relay when durability, scale, or multi-instance routing requires it.
- Design reconnect, duplicate delivery, ordering, presence, and backpressure behavior explicitly.

## Folder Structure

```text
src/main/java/com/example/realtime/
  config/{WebSocketConfig,WebSocketSecurityConfig}
  messaging/{inbound,outbound,error}
  application/
  domain/
src/test/java/com/example/realtime/
```

## Preferred Technologies

- Spring Boot 4.x, Spring Framework 7 WebSocket and messaging support
- STOMP when destination-based messaging and broker integration are useful
- Spring Security 7 message authorization
- Micrometer observations and an external broker when operational requirements justify it

## Coding Standards

- Validate payloads, size limits, content types, destinations, and identifiers at message boundaries.
- Authenticate the handshake and authorize both `MESSAGE` and `SUBSCRIBE` operations.
- Deny client messages to broker destinations such as `/topic/**` and `/queue/**`.
- Use `AuthorizationManager<Message<?>>`; removed legacy security configurer APIs must not be reintroduced.
- Make handlers idempotent where reconnect or retry can duplicate messages.
- Never block inbound-channel threads with slow database or remote calls.

## Testing Strategy

- Test handshake rejection, origin policy, authentication propagation, destination authorization, and tenant isolation.
- Test malformed and oversized frames, unauthorized subscriptions, forged broker-destination messages, reconnects, duplicates, ordering, and broker outages.
- Use end-to-end client tests for critical conversations and focused tests for message handlers.

## Security Considerations

WebSocket authorization primarily protects the client inbound channel, so secure subscriptions rather than assuming outbound interception. Enforce allowed origins and CSRF requirements for browser/STOMP clients, bound sessions and message rates, and avoid placing secrets in connection URLs.

## Deployment Approach

Configure proxy upgrade support, idle timeouts, heartbeat intervals, connection draining, and per-instance limits. For multiple instances, use shared session/routing infrastructure or a broker relay and verify load-balancer behavior during rolling deployments.

## Useful Skills To Consult

- [Spring Boot Security Guidelines](../skills/spring-boot/security-guidelines.md)
- [Authentication](../skills/security/authentication.md)
- [Authorization](../skills/security/authorization.md)
- [Observability](../skills/software-engineering/observability.md)
- [Event-Driven Architecture](../skills/architecture/event-driven-architecture.md)

## AI Assistant Prompts

```text
Apply the Spring Boot WebSocket context. Define handshake authentication, MESSAGE and SUBSCRIBE authorization, destination conventions, broker choice, delivery semantics, reconnect behavior, rate limits, observability, and end-to-end tests.
```

```text
Review this WebSocket change for unauthorized destinations, unsafe origins, missing CSRF handling, blocking channel work, unbounded payloads or sessions, duplicate-delivery bugs, tenant leaks, and weak broker-failure behavior.
```
