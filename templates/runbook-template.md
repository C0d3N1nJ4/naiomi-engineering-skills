# Runbook: [Service or Procedure]

| Field | Value |
| --- | --- |
| Service owner | [Team] |
| On-call route | [Contact/escalation link] |
| Last tested | YYYY-MM-DD |
| Review cadence | [Cadence] |
| Environments | [Production/staging] |
| Related dashboards | [Links] |

## Purpose and Scope

[What this runbook helps operators diagnose or perform, and what is out of scope.]

## Service Overview

- User-facing function: [Description]
- Dependencies: [Services, stores, queues, providers]
- SLOs: [Links/values]
- Deployments/configuration: [Links]
- Data classification: [Classification]

## Preconditions and Safety

- Required role/access: [Least privilege]
- Required approvals: [Change/incident approval]
- Backup or rollback prerequisite: [Requirement]
- Never do: [Unsafe action]

Do not paste credentials or secrets into this runbook.

## Signals

| Signal | Healthy | Warning/critical | Dashboard/query |
| --- | --- | --- | --- |
| [Metric/health] | [Range] | [Threshold] | [Link/command] |

## Diagnosis

1. Confirm [user impact and scope].
2. Check [recent deployments/configuration].
3. Inspect [dependency or resource signal].
4. Correlate using [safe identifier].

## Procedure: [Operation or Recovery]

1. [Exact action or command]
   - Expected result: [Result]
   - If unexpected: [Stop/escalate/alternate]
2. [Next action]
   - Expected result: [Result]

## Validation

- [ ] User-visible behavior recovered.
- [ ] Error, latency, and saturation signals returned to normal.
- [ ] Data integrity and delayed work were checked.
- [ ] Temporary changes were removed or tracked.

## Rollback

Trigger: [Condition]  
Steps: [Safe, tested rollback steps]  
Validation: [Evidence]

## Escalation and Communication

[When and how to escalate, incident channel, stakeholders, and update cadence.]

## Change History

| Date | Change | Author | Test evidence |
| --- | --- | --- | --- |
| YYYY-MM-DD | [Change] | [Name] | [Link] |
## Related Guidance

- [Templates catalog](README.md)
- [Production Readiness Checklist](../checklists/production-readiness-checklist.md)
