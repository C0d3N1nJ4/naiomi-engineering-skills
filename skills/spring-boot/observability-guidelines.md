# Spring Boot Observability Guidelines Skill

## Purpose

Help humans and AI assistants instrument Spring Boot services with useful logs, metrics, traces, health information, dashboards, and alerts.

## When To Use This

Use this skill for new endpoints, jobs, dependencies, production diagnostics, Actuator configuration, and reliability reviews.

## When Not To Use This

Do not expose operational endpoints or collect sensitive/high-cardinality data without platform and security review.

## Core Principles

- Telemetry should answer user-impact and diagnostic questions.
- Metrics, logs, and traces complement rather than duplicate one another.
- Observability endpoints are part of the attack surface.

## Recommended Practices

- Use Actuator, Micrometer, and the project’s OpenTelemetry integration consistently.
- Record request and dependency rate, errors, duration, and saturation.
- Use bounded low-cardinality metric tags; put request identifiers in logs/traces instead.
- Separate liveness from readiness and keep custom health checks fast.
- Alert on actionable symptoms tied to service objectives.

## Common Mistakes

- Logging request bodies, credentials, or personal data.
- Adding user IDs, URLs, or exception messages as metric labels.
- Marking readiness healthy when required dependencies are unavailable.

## Anti-Patterns

- Dashboards without operational decisions.
- Alerts on every exception.
- Publicly exposed Actuator endpoints with broad detail.

## Example Implementation Guidance

```java
return Observation.createNotStarted("payment.authorize", observationRegistry)
        .lowCardinalityKeyValue("provider", providerName)
        .observe(() -> gateway.authorize(command));
```

Prefer built-in instrumentation before adding custom observations and define what each signal diagnoses.

## Testing Advice

Test metric names and bounded tags for critical custom instrumentation, trace propagation across boundaries, log redaction, health-state transitions, and secured Actuator exposure. Validate dashboards and alerts with controlled failures.

## Example Prompts For AI Assistants

```md
Use the Spring Boot Observability Guidelines Skill to design telemetry for this workflow. State the diagnostic question for each signal and include privacy, health, dashboard, alert, and test implications.
```

## Review Checklist

- [ ] Critical outcomes and dependencies are observable.
- [ ] Tags are bounded and telemetry excludes sensitive data.
- [ ] Health and Actuator exposure are secure and meaningful.
- [ ] Alerts are actionable and tested.

## Related Skills

- [Observability Skill](../software-engineering/observability.md)
- [Configuration Guidelines Skill](configuration-guidelines.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Logging Skill](../software-engineering/logging.md)
