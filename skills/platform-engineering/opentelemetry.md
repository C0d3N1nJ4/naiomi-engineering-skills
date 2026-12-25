# OpenTelemetry Skill

## Purpose

Implement OpenTelemetry traces, metrics and logs with context propagation, collector pipelines and controlled telemetry cardinality, sampling and privacy.

## When To Use This

- Instrumenting distributed requests with OpenTelemetry SDK or automatic instrumentation.
- Configuring OTLP exporters, collector pipelines and trace context propagation.
- Correlating cross-service traces with metrics and logs.

## When Not To Use This

- Defining SLO policy or incident management without an instrumentation change.
- A single local script does not need distributed instrumentation.

## Core Principles

- Instrument meaningful boundaries and propagate correlation context.
- Use consistent semantic attributes and service identity.
- Telemetry cost, cardinality and sensitive data must be controlled.

## Recommended Practices

- Prefer supported SDK or agent instrumentation, adding custom spans around meaningful missing operations.
- Propagate W3C trace context across supported HTTP and messaging boundaries, respecting trust and privacy.
- Use bounded metric labels; avoid request IDs, customer IDs or raw URLs as metric dimensions.
- Configure collector receivers, processors and exporters with memory limits, batching, bounded retries and secured transport.
- Select sampling strategy from diagnostic needs and volume; account for sampling bias when deriving metrics.
- Verify cross-service trace links, error status, resource attributes and collector failure behavior.

## Common Mistakes

- Double instrumentation can duplicate spans.
- Sensitive baggage can leak across downstream boundaries.
- Unbounded metric labels overwhelm telemetry storage.

## Anti-Patterns

- Logging every payload or credential to make traces detailed.
- Making application availability depend on successful telemetry export.

## Example Implementation Guidance

Example: instrument an HTTP API and Kafka consumer with supported OpenTelemetry libraries. Propagate trace context for messages where appropriate and validate the trace relationship. Export via OTLP to a collector with limited memory and batching, redact selected attributes, and test that exporter downtime does not block requests. Monitor dropped telemetry and volume.

## Example Prompts For AI Assistants

- Review OpenTelemetry instrumentation for context propagation, semantic conventions, collector resource limits, sampling and sensitive attributes.
- Design traces, metrics and logs for this distributed request and show how to validate correlation across boundaries.

## Review Checklist

- [ ] Service identity and context propagation are correct.
- [ ] Metric cardinality and attribute privacy are bounded.
- [ ] Collector and exporter failures do not block business behavior.
- [ ] Telemetry quality and volume are measured.

## Related Skills

- [Observability](../software-engineering/observability.md)
- [Site Reliability Engineering](site-reliability-engineering.md)

## References

- [OpenTelemetry signals](https://opentelemetry.io/docs/concepts/signals/)
- [Context propagation](https://opentelemetry.io/docs/concepts/context-propagation/)
