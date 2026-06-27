# Authorization Skill

## Purpose

Help humans and AI assistants enforce who may perform which action on which resource under what conditions.

## When To Use This

Use this skill for APIs, UIs, services, background jobs, data access, and multi-tenant systems.

## When Not To Use This

Do not infer policy from role names, client behavior, or authentication alone.

## Core Principles

- Deny by default and authorize every request.
- Check action and object, including tenant and state.
- Centralize policy semantics while enforcing near protected operations.

## Risks

- Horizontal and vertical privilege escalation, insecure direct object references, confused deputy attacks, stale entitlement, and cross-tenant leakage.

## Recommended Controls

Enforce deny-by-default action, object, tenant, and state policy at every protected operation, with revocation and auditable decisions.

## Recommended Practices

- Model permissions in business language and assign policy owners.
- Derive subject identity from trusted context, not request fields.
- Query resources within authorized scope instead of fetching then checking where practical.
- Reevaluate authorization for long-lived workflows and delegated actions.
- Audit decisions without exposing sensitive policy detail.

## Secure Defaults

- New resources, actions, routes, and identities receive no access until explicitly granted; administrative capabilities require stronger controls.

## Common Mistakes

- URL-level checks without domain checks.
- Trusting tenant IDs supplied by clients.
- Caching permissions longer than revocation requirements allow.

## Anti-Patterns

- Authorization only in the frontend.
- A universal “admin” bypass scattered through code.
- Filtering unauthorized records after pagination.

## Example Implementation Guidance

Pass trusted principal context to the use case and load `invoiceId` within the principal’s tenant and permission scope; return a non-disclosing denial where policy requires it.

## Example Prompts For AI Assistants

```md
Use the Authorization Skill to review this operation for object, function, tenant, state, delegation, cache, and background-job authorization. Include negative tests.
```

## Review Checklist

- [ ] Every action and object is authorized.
- [ ] Tenant and identity context is trusted.
- [ ] Defaults, revocation, delegation, and audit are defined.
- [ ] Cross-tenant and privilege-escalation tests exist.

## Related Skills

- [Authentication Skill](authentication.md)
- [Zero Trust Skill](zero-trust.md)

## References

- [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [Skill Writing Standard](../../standards/skill-writing-standard.md)
