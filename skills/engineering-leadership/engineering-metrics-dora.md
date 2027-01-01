# Engineering Metrics and DORA Skill

## Purpose

Define engineering metrics and DORA software delivery performance measures with service-level definitions, consistent event data, balanced interpretation and privacy-preserving improvement experiments.

## When To Use This

- Measuring DORA change lead time, deployment frequency, failed deployment recovery time, change fail rate or deployment rework rate.
- Establishing a delivery baseline and identifying engineering bottlenecks.
- Evaluating improvement initiatives without ranking individual developers.

## When Not To Use This

- The primary question is service reliability targets; use Site Reliability Engineering.
- The request asks to infer individual productivity from commit counts or lines of code.

## Core Principles

- Measure a defined service or application rather than comparing unlike teams.
- Balance throughput, instability, quality and user outcomes.
- Treat metrics as evidence for learning, not individual performance targets.

## Recommended Practices

- Specify production deployment, commit-to-production linkage, failure requiring intervention, recovery and incident-triggered rework definitions.
- Compute deployment frequency over an explicit window and change lead time from commit to production; use distributions and sample counts where useful.
- Measure recovery time for failed deployments, change fail rate as deployments requiring intervention divided by all deployments, and rework rate as incident-triggered unplanned deployments divided by all deployments.
- Exclude only according to documented criteria; report missing data and undefined denominators.
- Segment by service and comparable release model; do not aggregate incompatible contexts into team rankings.
- Combine delivery measures with user feedback, SLOs and quality outcomes; select one improvement experiment and review trends.

## Common Mistakes

- Counting merges as production deployments distorts frequency.
- Using incident recovery time indiscriminately for failed deployment recovery changes the metric.
- Rewarding higher deployment counts can drive gaming and unnecessary releases.

## Anti-Patterns

- Individual scorecards based on commits, story points or code volume.
- Setting one DORA metric as a universal target without context.

## Example Implementation Guidance

Example: define a monthly window for one service with 20 production deployments, four requiring immediate intervention, and two incident-triggered unplanned deployments. The illustrative change fail rate is 20% and deployment rework rate is 10%; categories may overlap. Analyze lead time and recovery distributions separately, document data gaps, and test whether smaller changes improve outcomes without worsening instability.

## Example Prompts For AI Assistants

- Design a DORA metrics dashboard with precise definitions, event sources, denominators, service scope and data-quality checks.
- Review these delivery metrics for bias, missing events, gaming risks and improvement opportunities; avoid individual rankings.

## Review Checklist

- [ ] Metric definitions, time window and event links are explicit.
- [ ] All applicable DORA measures and caveats are documented.
- [ ] Data is scoped to comparable services and protects employee privacy.
- [ ] Measures drive experiments, not punitive targets.

## Related Skills

- [Technical Strategy](technical-strategy.md)
- [Developer Experience](developer-experience.md)
- [Site Reliability Engineering](../platform-engineering/site-reliability-engineering.md)

## References

- [DORA software delivery performance metrics](https://dora.dev/guides/dora-metrics/)
