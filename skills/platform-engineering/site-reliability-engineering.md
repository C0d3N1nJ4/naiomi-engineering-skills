# Site Reliability Engineering Skill

## Purpose

Apply site reliability engineering to define service-level indicators (SLIs), objectives (SLOs), error budgets, burn-rate alerts, incident response and operational toil reduction.

## When To Use This

- Defining an SLO and error budget for a user-facing service.
- Designing burn-rate alerts, incident response and reliability planning.
- Prioritizing reliability improvements using user impact.

## When Not To Use This

- Selecting a logging or instrumentation library only.
- An objective has not been agreed and user impact is still unknown; first clarify the service boundary.

## Core Principles

- Measure reliability from the user or consumer perspective.
- Use error budgets to balance reliability and delivery risk.
- Reduce repeat incidents and manual toil with evidence.

## Recommended Practices

- Choose valid event populations, good-event conditions, measurement windows and exclusions.
- Agree SLOs with stakeholders and document error-budget policies; do not confuse internal SLOs with contractual SLAs.
- Configure actionable multi-window burn-rate alerts with ownership and runbooks.
- Test capacity, dependency failure, restoration and disaster recovery against objectives.
- Use incident roles, timeline, communication and blameless learning; track corrective actions.
- Review toil, recurring alerts and operational risk alongside feature priorities.

## Common Mistakes

- Alerting on every transient error leads to alert fatigue.
- Using average latency can hide bad tail experience.
- An availability SLO over an undefined event population cannot be assessed consistently.

## Anti-Patterns

- Targeting 100% reliability without cost or trade-off analysis.
- Using error budgets to punish individuals rather than guide engineering decisions.

## Example Implementation Guidance

Example: define an availability SLI as successful eligible HTTP requests divided by all eligible requests over a rolling 30-day window. An illustrative 99.9% SLO leaves 0.1% of eligible requests as the error budget. Configure long- and short-window burn-rate alerts using the agreed policy, verify synthetic failures fire and resolve as intended, and attach a runbook with an owner.

## Example Prompts For AI Assistants

- Propose SLIs, SLOs, error budgets and burn-rate alerts for this API, including measurement caveats and incident ownership.
- Review reliability readiness for capacity, recovery evidence, actionable alerts and toil reduction.

## Review Checklist

- [ ] SLI population, measurement and exclusions are explicit.
- [ ] SLO and error-budget policy are agreed.
- [ ] Alerts are actionable and tested.
- [ ] Recovery exercises and corrective actions have owners.

## Related Skills

- [OpenTelemetry](opentelemetry.md)
- [Observability](../software-engineering/observability.md)
- [Performance Basics](../software-engineering/performance-basics.md)

## References

- [Google SRE workbook: alerting on SLOs](https://sre.google/workbook/alerting-on-slos/)
