# Threat Modeling Skill

## Purpose

Help humans and AI assistants identify credible abuse paths early and select proportionate security controls.

## When To Use This

Use this skill for new systems, major data or trust-boundary changes, sensitive features, AI/tool integrations, and incident learning.

## When Not To Use This

Do not perform a generic checklist exercise without architecture context, owners, or authority to resolve risks.

## Core Principles

- Start with assets, actors, entry points, trust boundaries, and consequences.
- Model both malicious abuse and accidental misuse.
- Track mitigations, evidence, residual risk, and ownership.

## Risks

- Unknown attack surface, misplaced trust, missing authorization, unsafe data flow, supply-chain compromise, denial of service, repudiation, and unowned residual risk.

## Recommended Controls

Remove unnecessary exposure first, then apply proportionate preventive, detective, and recovery controls with named owners and verification evidence.

## Recommended Practices

- Diagram data flows, identities, protocols, stores, and administrative paths.
- Ask what can go wrong using STRIDE, misuse cases, or another consistent method.
- Rank scenarios by likelihood, impact, and control strength.
- Prefer removing exposure before adding detection.
- Revisit the model when architecture or threats change.

## Secure Defaults

- New boundaries are untrusted, new permissions denied, sensitive flows minimized, and high-impact threats require an owner before release.

## Common Mistakes

- Modeling only external attackers.
- Listing vulnerabilities without concrete attack paths.
- Accepting risk without accountable approval.

## Anti-Patterns

- Copying another system’s threat model.
- Treating scanner output as a threat model.
- Diagrams with no identities or data classification.

## Example Implementation Guidance

For file upload, trace user identity, metadata, storage, scanning, parsing, retrieval, and deletion; analyze traversal, parser exploitation, malware, cross-tenant access, and resource exhaustion.

## Example Prompts For AI Assistants

```md
Use the Threat Modeling Skill on this architecture. Identify assets, actors, trust boundaries, abuse paths, controls, residual risks, owners, and verification evidence.
```

## Review Checklist

- [ ] Architecture and trust boundaries are current.
- [ ] Credible misuse and failure paths are prioritized.
- [ ] Controls and tests map to threats.
- [ ] Residual risks have owners and approval.

## Related Skills

- [Secure Coding Skill](secure-coding.md)
- [Zero Trust Skill](zero-trust.md)

## References

- [OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling)
- [Skill Writing Standard](../../standards/skill-writing-standard.md)
