# Error Handling Skill

## Purpose

Help humans and AI coding assistants design, implement, and review error handling that preserves correctness, debuggability, and user trust.

This skill covers validation failures, expected domain errors, unexpected exceptions, retries, boundaries, and Java exception practices.

## When To Use This

Use this skill when:

- adding or reviewing exception handling
- designing API or service error responses
- handling validation and domain failures
- integrating with external systems
- adding retries, fallbacks, or compensation logic
- debugging swallowed or misleading failures

## When Not To Use This

Do not use this skill when:

- the repository already has a stricter error taxonomy for the affected layer
- the task is only about observability without behavior changes
- the failure mode requires product, legal, or security decision-making first
- retry behavior could cause unsafe duplicate side effects without deeper design review

## Core Principles

- Handle errors at the layer that can make a meaningful decision.
- Preserve the original cause unless deliberately translating across a boundary.
- Separate expected domain failures from unexpected system failures.
- Error messages should help the right audience act.
- Retrying is a behavior choice, not a default fix.
- Never hide failure to make control flow look simpler.

## Recommended Practices

- In Java, use checked exceptions sparingly for recoverable boundary conditions that callers must address.
- Use domain-specific exceptions or result types for expected business failures.
- Include useful context in logs and exceptions without leaking secrets.
- Translate low-level exceptions at service or API boundaries.
- Preserve causes with `new ServiceException("...", cause)`.
- Validate inputs near boundaries and fail fast with clear messages.
- Make retry policies explicit about max attempts, backoff, idempotency, and failure handling.
- Return consistent error responses from APIs.

## Common Mistakes

- Catching `Exception` and returning `null`.
- Logging an exception and then throwing a new exception without preserving the cause.
- Using exceptions for normal control flow in hot paths.
- Retrying non-idempotent operations without safeguards.
- Exposing internal exception messages to users or clients.
- Swallowing interrupted thread state in Java.
- Treating validation errors and server errors as the same failure type.

## Anti-Patterns

- Empty catch blocks.
- `throws Exception` on broad public APIs.
- Wrapping every exception in a generic runtime exception at every layer.
- Returning magic error strings instead of typed results or structured responses.
- Logging sensitive request bodies, tokens, or credentials during failure handling.
- Infinite retry loops.

## Example Implementation Guidance

When handling Java exceptions, catch the narrowest exception that the layer can act on.

Example:

```java
try {
    PaymentReceipt receipt = paymentGateway.charge(command);
    return PaymentResult.approved(receipt.id());
} catch (CardDeclinedException ex) {
    return PaymentResult.declined(ex.reasonCode());
} catch (PaymentGatewayTimeoutException ex) {
    throw new PaymentUnavailableException("Payment gateway timed out", ex);
}
```

This separates an expected domain result from an infrastructure failure. The timeout is translated at the boundary while preserving the original cause.

For AI coding assistants:

- identify whether the error is expected, recoverable, transient, or fatal
- avoid broad catch blocks unless adding boundary-level translation
- preserve exception causes and interrupted status
- recommend tests for failure paths, not only success paths
- call out retry and fallback behavior that needs product or operational review

## Example Prompts For AI Assistants

```md
Use the Error Handling Skill to review this Java service for swallowed exceptions, unsafe retries, and unclear domain errors.
```

```md
Apply the Error Handling Skill to add failure-path tests for this integration. Preserve existing API behavior unless a change is necessary.
```

```md
Use the Error Handling Skill to design error responses for this endpoint. Separate validation, domain, authorization, and server failures.
```

## Review Checklist

Before accepting the change, confirm:

- [ ] Expected and unexpected failures are handled differently.
- [ ] Exceptions are caught at meaningful boundaries.
- [ ] Original causes are preserved when wrapping exceptions.
- [ ] User-facing messages do not expose internals or secrets.
- [ ] Logs contain enough context to debug safely.
- [ ] Retry behavior is explicit and safe for side effects.
- [ ] Java interrupted status is preserved when applicable.
- [ ] Failure paths are tested.

## Related Skills

- [Logging Skill](logging.md)
- [Observability Skill](observability.md)
- [Testing Pyramid Skill](testing-pyramid.md)
- [Clean Code Skill](clean-code.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Skill Template](../../templates/skill-template.md)
