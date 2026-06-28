# Security Review Checklist

Use with a current threat model and organization policy; this is not a compliance certification.

## Scope and Threats

- [ ] Assets, actors, entry points, data flows, and trust boundaries are current.
- [ ] Credible misuse, insider, supply-chain, availability, and privacy scenarios are considered.
- [ ] Findings are prioritized by likelihood and impact.

## Identity and Access

- [ ] Authentication assurance matches risk.
- [ ] Every function, object, tenant, and administrative path is authorized.
- [ ] Service identities and credentials are unique, scoped, short-lived, and revocable.
- [ ] Sessions, enrollment, recovery, and delegation are secured.

## Data and Input

- [ ] Inputs are allow-list validated and resource-bounded.
- [ ] Queries, commands, markup, paths, and redirects use safe APIs.
- [ ] Sensitive data is minimized, classified, encrypted, retained, and deleted appropriately.
- [ ] Secrets are externally managed, rotated, redacted, and scanned.

## Application and Infrastructure

- [ ] Secure defaults, headers, transport, cookies, CORS/CSRF, and error handling match the client model.
- [ ] Dependencies, build artifacts, images, and deployment provenance are controlled.
- [ ] Network egress, file processing, deserialization, and SSRF exposure are constrained.
- [ ] Rate, concurrency, timeout, and cost abuse are bounded.

## Detection and Response

- [ ] Security events are auditable without leaking sensitive data.
- [ ] Alerts, triage ownership, revocation, containment, and recovery are tested.
- [ ] Security tests cover negative, cross-tenant, replay, injection, and abuse cases.
- [ ] Residual risks and exceptions have owner, expiry, and approval.

## Outcome

- Decision: Approved / Approved with conditions / Blocked
- Required actions and evidence: [Links]

## Related Guidance

- [Checklists catalog](README.md)
- [Threat Modeling](../skills/security/threat-modeling.md)
