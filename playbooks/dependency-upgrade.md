# Dependency Upgrade Playbook

Use this playbook for routine or security-driven library, runtime, build-tool, action, or base-image upgrades.

## Procedure

1. Identify the current and target versions, support policy, motivation, and deadline.
2. Read authoritative release notes, migration guidance, and security advisories.
3. Map direct and transitive compatibility, runtime, API, configuration, and licensing impact.
4. Establish a clean baseline by running relevant tests before changing versions.
5. Upgrade the narrowest coherent dependency set and regenerate lock or verification metadata.
6. Resolve deprecations intentionally; do not suppress failures without rationale.
7. Run unit, integration, contract, compatibility, security, and smoke checks proportionately.
8. Document behavior changes, rollback, and any deferred migrations.

## Decision Points

Stop for review when the upgrade changes public contracts, persistence, authentication, licensing, runtime support, or deployment behavior.

## Completion Evidence

- Version and integrity metadata are reproducible.
- Relevant tests pass before and after the upgrade.
- Known breaking changes and residual risks are documented.
- Rollback or forward-fix is credible.

## Related Documents

- [Code Review Checklist](../checklists/code-review-checklist.md)
- [Release Readiness Checklist](../checklists/release-readiness-checklist.md)
- [Risk Assessment Guidance](../skills/spec-kit/risk-assessment-guidance.md)
- [Playbook catalog](README.md)

