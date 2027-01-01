# Developer Experience Skill

## Purpose

Improve developer experience (DevEx) by identifying workflow friction, supporting self-service golden paths, clear documentation, fast feedback and evidence-based platform improvements.

## When To Use This

- Assessing developer onboarding, local setup, CI feedback or documentation friction.
- Designing internal developer platform self-service and golden paths.
- Measuring developer experience through workflow evidence and feedback.

## When Not To Use This

- Introducing a platform simply because it is fashionable.
- The task is exclusively runtime reliability without a developer workflow impact.

## Core Principles

- Treat developers as users of an internal product.
- Optimize complete workflows, not isolated tool counts.
- Provide useful defaults and documented escape paths.

## Recommended Practices

- Interview representative developers and map their journey from onboarding through production support.
- Baseline time-to-first-success, repeated manual steps, feedback time and qualitative friction without individual surveillance.
- Prioritize frequent, high-impact pain; create self-service templates, local commands and actionable failure messages.
- Make supported paths secure by default, versioned and easy to adopt; define ownership and support boundaries.
- Provide realistic docs and tested examples; verify onboarding on a fresh environment.
- Measure adoption, satisfaction and outcome changes; improve based on feedback rather than forcing adoption.

## Common Mistakes

- Automating a broken process preserves its complexity.
- Measuring portal visits alone cannot establish developer value.
- A mandatory golden path with no escape route blocks valid exceptions.

## Anti-Patterns

- Introducing another dashboard instead of reducing workflow steps.
- Ranking individuals by activity telemetry or using private feedback punitively.

## Example Implementation Guidance

Example: new engineers need repeated manual setup to run an API. Observe onboarding, identify missing configuration and dependency steps, then provide one documented bootstrap command and a smoke test with actionable errors. Measure time to first successful test across consenting onboarding participants and iterate on remaining friction.

## Example Prompts For AI Assistants

- Assess developer experience for this repository: onboarding, setup, test feedback, docs and self-service; prioritize friction with evidence.
- Design a minimal golden path with secure defaults, escape paths, ownership and adoption measures.

## Review Checklist

- [ ] Developer needs and baseline friction are documented.
- [ ] Self-service path is tested in a fresh environment.
- [ ] Secure defaults and support boundaries are clear.
- [ ] Outcome measures and feedback loop avoid individual surveillance.

## Related Skills

- [GitHub Actions](../platform-engineering/github-actions.md)
- [Engineering Metrics and DORA](engineering-metrics-dora.md)
- [Technical Leadership](technical-leadership.md)

## References

- [CNCF platform engineering](https://www.cncf.io/blog/2025/11/19/what-is-platform-engineering/)
