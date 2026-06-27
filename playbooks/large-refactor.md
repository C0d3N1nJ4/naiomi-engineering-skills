# Large Refactor Playbook

Use this playbook when changing internal structure across multiple components while preserving externally observable behavior.

## Procedure

1. Define the behavior to preserve, explicit non-goals, and measurable completion criteria.
2. Characterize current behavior with tests and production evidence before restructuring.
3. Identify compatibility, data, deployment, ownership, and rollback boundaries.
4. Split the work into independently reviewable, reversible stages.
5. Introduce seams or compatibility layers only where they enable safe migration.
6. Move one behavior slice at a time and keep the system releasable.
7. Compare behavior, performance, telemetry, and failure semantics at every stage.
8. Remove temporary paths, flags, and duplication only after consumers migrate.

## Stop and Escalate

Pause if existing behavior cannot be established, scope expands into product change, a migration becomes irreversible, or validation cannot distinguish old and new behavior.

## Completion Evidence

- Required behavior and contracts remain compatible.
- Temporary migration mechanisms are removed or have owned cleanup dates.
- Tests and operational signals cover the new structure.
- Architecture documentation reflects the resulting system.

## Related Documents

- [Refactoring Skill](../skills/software-engineering/refactoring.md)
- [Implementation Plan Guidance](../skills/spec-kit/implementation-plan-guidance.md)
- [Architecture Review Checklist](../checklists/architecture-review-checklist.md)
- [Playbook catalog](README.md)

