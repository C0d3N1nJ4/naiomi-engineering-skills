# Zero Trust Skill

## Purpose

Help humans and AI assistants apply resource-centric, continuously evaluated access controls without trusting network location.

## When To Use This

Use this skill for enterprise access, cloud/hybrid systems, service identity, remote work, and segmentation modernization.

## When Not To Use This

Do not use “zero trust” as a product label, a one-time migration, or a reason to ignore availability and usability.

## Core Principles

- Protect resources, not network segments.
- Make no implicit trust decision from location or ownership.
- Evaluate subject, device/workload, resource, action, and context.

## Risks

- Stolen identity, lateral movement, unmanaged devices, overprivileged workloads, stale policy, policy-engine outages, and incomplete asset inventory.

## Recommended Controls

Combine strong identity, resource-level policy, least privilege, segmentation, continuous signals, short-lived credentials, and reliable enforcement points.

## Recommended Practices

- Inventory and classify resources, identities, and data flows.
- Use strong human and workload identity with least privilege.
- Centralize policy decisions where useful and enforce near resources.
- Segment access, monitor continuously, and design revocation.
- Migrate incrementally using measurable high-risk use cases.

## Secure Defaults

- Deny unknown identities, devices, workloads, and resources; use short-lived credentials; require explicit authorization per resource and action.

## Common Mistakes

- Equating zero trust with MFA or a proxy.
- Trusting service-to-service traffic after gateway entry.
- Creating brittle central dependencies without fail-safe design.

## Anti-Patterns

- Permanent broad network access.
- Shared workload identities.
- Policy based solely on IP address.

## Example Implementation Guidance

For an internal admin API, require authenticated user and managed-device posture, issue short-lived audience-bound credentials, authorize the specific action, and log the decision.

## Example Prompts For AI Assistants

```md
Apply the Zero Trust Skill to this access path. Map resources, identities, policy decisions, enforcement points, signals, revocation, outage behavior, and phased tests.
```

## Review Checklist

- [ ] Resource and identity inventories are explicit.
- [ ] Network location grants no implicit trust.
- [ ] Policy is least-privilege, observable, and revocable.
- [ ] Availability and bypass paths are tested.

## Related Skills

- [Authorization Skill](authorization.md)
- [Secrets Management Skill](secrets-management.md)

## References

- [NIST SP 800-207: Zero Trust Architecture](https://doi.org/10.6028/NIST.SP.800-207)
- [Skill Writing Standard](../../standards/skill-writing-standard.md)
