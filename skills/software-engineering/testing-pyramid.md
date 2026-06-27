# Testing Pyramid Skill

## Purpose

Help humans and AI coding assistants design, implement, and review a balanced automated test strategy.

This skill uses the testing pyramid as a practical model: many fast unit tests, fewer integration tests, and a small number of end-to-end tests for critical user flows.

## When To Use This

Use this skill when:

- planning tests for a feature or refactor
- reviewing whether a change has enough coverage
- deciding which test level should cover a behavior
- improving slow or flaky test suites
- adding tests around Java services, APIs, repositories, or integrations
- asking an AI assistant to generate tests

## When Not To Use This

Do not use this skill when:

- a repository has a more specific testing strategy for the affected area
- exploratory testing or manual QA is the primary task
- the system is safety-critical and requires a stronger verification model
- no behavior is defined well enough to test yet

## Core Principles

- Test behavior, not implementation details.
- Put most coverage at the fastest reliable level.
- Use integration tests for boundaries that mocks cannot validate.
- Use end-to-end tests sparingly for critical paths.
- Tests should be deterministic, readable, and maintainable.
- A failing test should clearly explain what behavior broke.

## Recommended Practices

- Write Java unit tests for domain logic, validation, mapping, and service decisions.
- Use integration tests for database mappings, transactions, messaging, HTTP clients, and framework wiring.
- Use end-to-end tests for high-value flows that cross major system boundaries.
- Prefer builders or fixtures that express domain intent.
- Mock external dependencies at the correct boundary.
- Add regression tests for bugs before fixing them.
- Keep tests independent and safe to run in any order.
- Review test names for behavior clarity.
- Avoid testing private methods directly; test observable behavior.

## Common Mistakes

- Creating only end-to-end tests and ending up with slow, flaky feedback.
- Mocking so much that the test no longer checks real behavior.
- Testing implementation details that break during harmless refactors.
- Omitting failure-path tests.
- Using shared mutable test data that makes test order matter.
- Accepting assistant-generated tests that only assert mocks were called.
- Treating coverage percentage as proof of quality.

## Anti-Patterns

- Ice cream cone testing: many fragile UI or end-to-end tests and few unit tests.
- Tests with sleeps instead of deterministic synchronization.
- Snapshot tests that hide meaningful behavior changes.
- Overuse of mocks for simple value objects or domain logic.
- Tests that duplicate production logic to calculate expected results.
- Disabled flaky tests without follow-up ownership.

## Example Implementation Guidance

For a Java payment feature, place tests at the lowest useful level.

Example:

```java
@Test
void declinesExpiredCard() {
    PaymentRequest request = aPaymentRequest()
            .withCard(expiredCard())
            .build();

    PaymentResult result = paymentService.authorize(request);

    assertThat(result.status()).isEqualTo(PaymentStatus.DECLINED);
    assertThat(result.reason()).isEqualTo("CARD_EXPIRED");
}
```

This unit test is useful if the card validation logic is local. Add integration tests separately for gateway mapping, persistence, or API response translation.

For AI coding assistants:

- ask which behavior needs protection before writing tests
- choose the lowest reliable test level
- include success, failure, edge, and regression cases where relevant
- avoid brittle assertions tied to private implementation details
- run or recommend focused tests after changes

## Example Prompts For AI Assistants

```md
Use the Testing Pyramid Skill to propose a test plan for this Java feature. Separate unit, integration, and end-to-end coverage.
```

```md
Apply the Testing Pyramid Skill to generate focused tests for this bug fix. Include a regression test that fails before the fix.
```

```md
Use the Testing Pyramid Skill to review these tests for brittleness, missing failure paths, and over-mocking.
```

## Review Checklist

Before accepting the tests, confirm:

- [ ] Important behavior is covered at the lowest reliable level.
- [ ] Failure paths and edge cases are included where relevant.
- [ ] Integration tests cover real boundaries.
- [ ] End-to-end tests are limited to critical flows.
- [ ] Tests are deterministic and independent.
- [ ] Test names describe behavior.
- [ ] Assertions verify outcomes, not incidental implementation details.
- [ ] Assistant-generated tests would fail for a real regression.

## Related Skills

- [Clean Code Skill](clean-code.md)
- [Refactoring Skill](refactoring.md)
- [Error Handling Skill](error-handling.md)
- [Performance Basics Skill](performance-basics.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Skill Template](../../templates/skill-template.md)
