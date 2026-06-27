# Spring Boot Testing Guidelines Skill

## Purpose

Help humans and AI assistants build fast, trustworthy Spring Boot test suites with the smallest appropriate application context.

## When To Use This

Use this skill when planning, writing, reviewing, or repairing tests for Spring Boot applications.

## When Not To Use This

Do not force Spring test infrastructure onto plain domain logic or replace required exploratory, performance, or security testing with unit tests.

## Core Principles

- Test behavior at the lowest reliable level.
- Load only the context needed to prove framework wiring.
- Use real infrastructure where substitutes differ materially.

## Recommended Practices

- Write plain unit tests for domain and application logic.
- Use slice tests such as `@WebMvcTest` and `@DataJpaTest` for focused framework behavior.
- Use `@SpringBootTest` for composition and critical flows, not every class.
- Use containers for database, broker, or service compatibility when valuable.
- Make time, identity, randomness, and external boundaries controllable.

## Common Mistakes

- Loading the full context for every test.
- Mocking repositories so heavily that mappings and queries remain untested.
- Asserting internal calls instead of observable outcomes.

## Anti-Patterns

- Shared mutable fixtures and order-dependent tests.
- Sleeps for asynchronous synchronization.
- Disabling flaky tests without an owner and repair plan.

## Example Implementation Guidance

```java
@WebMvcTest(OrderController.class)
class OrderControllerTest {
    @Autowired MockMvc mvc;
    @MockitoBean CreateOrder createOrder;
}
```

Verify status, headers, validation, and stable response content; cover the use case separately without Spring.

## Testing Advice

Include success, validation, authorization, boundary, failure, concurrency, and regression cases as relevant. Keep test data intention-revealing, isolate external state, and publish suite duration and flakiness signals.

## Example Prompts For AI Assistants

```md
Use the Spring Boot Testing Guidelines Skill to propose the smallest reliable test mix for this change. Include unit, slice, integration, contract, and end-to-end coverage only where justified.
```

## Review Checklist

- [ ] Each test uses the smallest useful scope.
- [ ] Real boundaries are integration-tested.
- [ ] Tests are deterministic, independent, and behavior-focused.
- [ ] Failure and security paths are represented.

## Related Skills

- [Testing Pyramid Skill](../software-engineering/testing-pyramid.md)
- [Data Access Guidelines Skill](data-access-guidelines.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Error Handling Skill](../software-engineering/error-handling.md)

