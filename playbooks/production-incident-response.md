# Production Incident Response Playbook

Use this playbook to coordinate diagnosis, mitigation, recovery, and learning during a production incident.

## Preconditions

- Confirm the event affects production or a production dependency.
- Identify the incident commander, communications owner, and technical lead.
- Open a timestamped incident record and establish severity.

## Procedure

1. Protect people and data; treat suspected security incidents through the security-response path.
2. Stabilize impact with the smallest reversible mitigation.
3. Record observations separately from hypotheses.
4. Query known-good telemetry and recent changes using a shared timeline.
5. Require explicit approval for risky or irreversible production actions.
6. Verify recovery using user-facing signals and service-level indicators.
7. Monitor for recurrence before declaring resolution.
8. Preserve evidence and schedule a blameless postmortem when warranted.

## Stop and Escalate

Escalate when authority is unclear, sensitive data may be exposed, mitigation increases blast radius, dependencies are unowned, or recovery cannot be verified.

## Completion Evidence

- Impact and duration are recorded.
- Mitigation and recovery are independently verified.
- Stakeholders receive a resolution update.
- Follow-up actions have owners and due dates.

## Related Documents

- [Postmortem Template](../templates/postmortem-template.md)
- [Production Readiness Checklist](../checklists/production-readiness-checklist.md)
- [Observability Skill](../skills/software-engineering/observability.md)
- [Playbook catalog](README.md)

