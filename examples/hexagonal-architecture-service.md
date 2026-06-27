# Example: Hexagonal Payment Authorization Service

This example isolates payment decisions from HTTP, persistence, and a payment provider. Use ports only at boundaries likely to vary or requiring focused tests.

## Ports and Adapters

```mermaid
flowchart LR
  HTTP[REST adapter] --> AUTH[AuthorizePayment inbound port]
  JOB[Retry job adapter] --> AUTH
  AUTH --> CORE[Payment application and domain]
  CORE --> GATEWAY[PaymentGateway port]
  CORE --> STORE[PaymentStore port]
  CORE --> EVENTS[PaymentEvents port]
  GATEWAY --> PROVIDER[Provider adapter]
  STORE --> DB[(Database adapter)]
  EVENTS --> BROKER[Broker adapter]
```

## Suggested Layout

```text
payment/
  domain/{Payment,PaymentDecision,Money}
  application/
    port/in/AuthorizePayment
    port/out/{PaymentGateway,PaymentStore,PaymentEvents}
    service/AuthorizePaymentService
  adapter/in/{http,retryjob}
  adapter/out/{provider,persistence,messaging}
  config/PaymentComposition
```

## Domain-Oriented Ports

```java
public interface AuthorizePayment {
    AuthorizationResult authorize(AuthorizePaymentCommand command);
}

public interface PaymentGateway {
    GatewayDecision authorize(
        PaymentId paymentId, Money amount, PaymentMethodToken token);
}

public sealed interface AuthorizationResult
        permits Approved, Declined, AuthorizationUnavailable {}
```

`PaymentGateway` expresses what the application needs; it does not mirror a vendor SDK. Provider error codes are translated into stable domain outcomes in the adapter.

## Request Flow

```mermaid
sequenceDiagram
  participant H as HTTP adapter
  participant U as AuthorizePayment use case
  participant S as PaymentStore
  participant G as PaymentGateway
  participant E as PaymentEvents
  H->>U: authorize(command, caller)
  U->>S: findOrCreate(paymentId)
  U->>G: authorize(id, amount, token)
  G-->>U: approved / declined / unavailable
  U->>S: save(decision)
  U->>E: publish decision
  U-->>H: stable result
```

## Failure and Security Semantics

- Authenticate in the inbound adapter; authorize merchant/payment access in the use case.
- Tokenize payment methods before this service and never log tokens or provider payloads.
- Require an idempotency key; persist decisions before acknowledging them.
- Bound provider timeouts and retries. Do not retry definitive declines.
- Record an auditable decision without storing prohibited payment data.

## Testing

- Test the application core with in-memory port fakes.
- Define reusable contract tests for every `PaymentGateway` adapter.
- Integration-test provider mappings, persistence constraints, and message serialization.
- Composition-test dependency wiring and one end-to-end authorization path.
- Exercise timeouts, duplicate requests, races, broker failure, and recovery.

## Reuse Prompt

```text
Adapt this hexagonal service example to [domain capability]. Name inbound and outbound ports in domain language, define failure semantics, show adapter mappings and composition, and propose core, contract, integration, security, and observability tests. Avoid an interface for every class.
```

## Related Guidance

- [Hexagonal Architecture](../skills/architecture/hexagonal-architecture.md)
- [Error Handling](../skills/software-engineering/error-handling.md)

