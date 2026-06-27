# Observability Skill

## Purpose

Help humans and AI coding assistants design and review telemetry that makes software understandable in development, staging, and production.

This skill covers the practical use of logs, metrics, traces, health checks, dashboards, and alerts so teams can detect, explain, and respond to system behavior.

## When To Use This

Use this skill when:

- adding a new service, job, endpoint, or integration
- changing behavior that affects reliability or latency
- designing metrics, traces, dashboards, or alerts
- reviewing whether a production issue would be diagnosable
- improving support for incident response
- instrumenting Java services or distributed systems

## When Not To Use This

Do not use this skill when:

- the task is only about local debug logging
- telemetry requirements are governed by a stricter platform standard
- sensitive data classification is unknown
- the system behavior is not yet defined well enough to measure

## Core Principles

- Observability should help answer why the system behaves as it does.
- Measure user-visible and business-relevant outcomes, not only machine internals.
- Logs, metrics, and traces serve different purposes and should complement each other.
- Alerts should be actionable and tied to user or service impact.
- Instrument boundaries, dependencies, queues, jobs, and critical state transitions.
- Telemetry must avoid secrets and sensitive payload data.

## Recommended Practices

- Define service-level indicators such as latency, error rate, saturation, and throughput.
- Track external dependency calls with duration, status, timeout, and retry count.
- Add tracing spans around important workflows and cross-service calls.
- Use metrics for trends and alerting, logs for event detail, and traces for request flow.
- Add health checks that distinguish liveness from readiness when the platform supports it.
- Use consistent names and tags for metrics.
- In Java, prefer established instrumentation such as Micrometer or OpenTelemetry when already present.
- Review dashboard and alert needs with operators before shipping critical flows.

## Common Mistakes

- Adding logs but no metrics for production-level monitoring.
- Alerting on symptoms that no one can act on.
- Recording high-cardinality labels such as raw user ids or request ids in metrics.
- Missing telemetry around external dependencies.
- Measuring only average latency and hiding tail latency.
- Emitting traces without useful span names or attributes.
- Treating observability as something to add after incidents.

## Anti-Patterns

- Dashboards full of graphs that do not map to decisions.
- Alerts that fire during normal deployments or expected traffic changes.
- Telemetry that leaks secrets or personal data.
- Metrics with unbounded labels.
- Health checks that report healthy when dependencies required for readiness are unavailable.
- Instrumentation copied from another service without validating usefulness.

## Example Implementation Guidance

For a Java service calling an external payment provider, instrument the boundary with metrics and traces.

Example:

```java
Timer.Sample sample = Timer.start(meterRegistry);
try {
    return paymentClient.charge(request);
} catch (PaymentGatewayException ex) {
    meterRegistry.counter("payment.charge.errors", "provider", "stripe").increment();
    throw ex;
} finally {
    sample.stop(meterRegistry.timer("payment.charge.duration", "provider", "stripe"));
}
```

This captures duration and errors for an important dependency. In a real service, prefer existing instrumentation helpers and avoid high-cardinality tags.

For AI coding assistants:

- identify the operational question the telemetry should answer
- reuse existing metrics, tracing, and logging conventions
- recommend alerts only when the signal is actionable
- avoid adding high-cardinality labels or sensitive attributes
- include observability changes in implementation plans for production-facing work

## Example Prompts For AI Assistants

```md
Use the Observability Skill to review whether this new Java endpoint has enough telemetry for production support.
```

```md
Apply the Observability Skill to propose logs, metrics, traces, and alerts for this background job. Include what each signal helps diagnose.
```

```md
Use the Observability Skill to inspect this incident-prone workflow and identify missing dependency, latency, and error signals.
```

## Review Checklist

Before accepting the change, confirm:

- [ ] Critical user or business outcomes are measurable.
- [ ] External dependencies have duration and failure signals.
- [ ] Metrics avoid unbounded or sensitive labels.
- [ ] Logs, metrics, and traces are used for their appropriate roles.
- [ ] Alerts are actionable and impact-oriented.
- [ ] Health checks reflect platform expectations.
- [ ] Java instrumentation follows project conventions.
- [ ] Telemetry does not expose secrets or sensitive data.

## Related Skills

- [Logging Skill](logging.md)
- [Error Handling Skill](error-handling.md)
- [Performance Basics Skill](performance-basics.md)
- [Testing Pyramid Skill](testing-pyramid.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Skill Template](../../templates/skill-template.md)
