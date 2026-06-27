# Example: Spring Boot Order REST API

This example sketches a production-oriented API for creating and retrieving orders. Adapt package names, dependencies, error contracts, and deployment details to the target repository.

## Architecture

```mermaid
flowchart LR
  Client -->|HTTPS + OAuth token| Controller
  Controller -->|validated command| Service[Order application service]
  Service --> Domain[Order domain]
  Service --> Repository[Order repository port]
  Repository --> Postgres[(PostgreSQL)]
  Service --> Outbox[(Transactional outbox)]
  Outbox --> Broker[Event broker]
```

Keep controllers and persistence adapters at the boundary. The application service owns orchestration and transaction scope; the domain owns order invariants.

## Suggested Layout

```text
src/main/java/com/example/orders/
  domain/{Order,OrderLine,OrderId}.java
  application/{CreateOrder,GetOrder,OrderRepository}.java
  adapter/in/http/{OrderController,OrderRequest,OrderResponse}.java
  adapter/out/persistence/{JpaOrderEntity,JpaOrderRepository,OrderPersistenceAdapter}.java
src/main/resources/db/migration/
src/test/java/com/example/orders/
```

## Contract

```yaml
paths:
  /orders:
    post:
      operationId: createOrder
      security: [{ oauth2: [orders:write] }]
      parameters:
        - in: header
          name: Idempotency-Key
          required: true
          schema: { type: string, maxLength: 128 }
      responses:
        "201": { description: Order created }
        "400": { description: Invalid request }
        "401": { description: Authentication required }
        "403": { description: Insufficient permission }
        "409": { description: Idempotency conflict }
```

Use RFC 9457-style problem details consistently. Return `Location: /orders/{id}` on creation. Do not expose database entities.

## Representative Boundary

```java
public record CreateOrderCommand(
        CustomerId customerId,
        List<OrderLineRequest> lines,
        String idempotencyKey) {
    public CreateOrderCommand {
        lines = List.copyOf(lines);
        if (lines.isEmpty()) throw new IllegalArgumentException("lines must not be empty");
    }
}

public interface CreateOrder {
    OrderId handle(CreateOrderCommand command);
}
```

Authorization belongs both at the HTTP boundary and in use-case rules where ownership matters. Persist the order, idempotency record, and outbox event atomically.

## Testing

- Unit-test pricing, quantity, and state-transition invariants.
- Web-slice-test validation, authentication, authorization, status codes, and problem details.
- Component-test persistence and migrations with PostgreSQL Testcontainers.
- Contract-test OpenAPI compatibility and emitted `OrderCreated` events.
- End-to-end-test one critical create/read journey and retry the same idempotency key.

## Operations and Security

Set downstream timeouts, redact personal data, propagate trace IDs, and measure request rate, error rate, latency, database saturation, and outbox lag. Use least-privilege workload/database identities, external secrets, backward-compatible migrations, readiness probes, and progressive rollout.

## Reuse Prompt

```text
Adapt this Spring Boot REST API example to [capability]. Preserve existing repository conventions. Define the API and error contract, domain invariants, transaction and idempotency boundaries, authorization, migration, telemetry, and test layers. Explain every intentional deviation.
```

## Related Guidance

- [Spring Boot API Context](../contexts/spring-boot-api.md)
- [REST API Guidelines](../skills/spring-boot/rest-api-guidelines.md)
- [Idempotency](../skills/api-design/idempotency.md)

