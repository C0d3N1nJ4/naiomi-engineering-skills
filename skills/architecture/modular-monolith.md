# Modular Monolith Skill

## Purpose

Help humans and AI assistants build one deployable application with strongly isolated, business-aligned modules.

## When To Use This

Use this skill when a domain needs clear ownership but not independent deployment, a team wants simple operations, or service boundaries remain uncertain.

## When Not To Use This

Do not use it when capabilities require independently scaled technology stacks, strict runtime isolation, or autonomous release cycles that one deployment cannot support.

## Core Principles

- Modules own behavior and data.
- Cross-module access occurs through explicit contracts.
- The build and runtime should enforce boundaries.

## Trade-Offs

A monolith avoids network and distributed-data complexity while preserving future options. It still shares a failure and deployment unit; weak enforcement can decay into a big ball of mud.

## Recommended Practices

- Align modules to business capabilities, not technical layers.
- Hide module internals and prohibit direct table access.
- Prefer in-process APIs or events with explicit contracts.
- Keep migrations, ownership, and observability identifiable by module.

```mermaid
flowchart LR
  UI[Application entry points] --> O[Orders module]
  UI --> I[Inventory module]
  O -->|published contract| I
  O --- OD[(Orders data)]
  I --- ID[(Inventory data)]
```

## Common Mistakes

- Calling packages modules without access controls.
- Sharing entity models and tables across modules.
- Extracting services before boundaries are proven.

## Anti-Patterns

- A universal service or database layer.
- Cross-module joins as the default integration method.
- Synchronous chains spanning many modules.

## Example Implementation Guidance

For orders and inventory, give each module a public application interface and private implementation. Reserve stock through that contract or a module event, keep schema ownership explicit, and record an ADR before introducing a dependency.

## Testing Implications

Unit-test module internals, integration-test each module with its owned persistence, contract-test public module APIs/events, and run whole-application tests for critical cross-module workflows. Add architecture tests that reject forbidden imports.

## Security Implications

Centralize authentication only where appropriate, but keep authorization close to each module’s use cases. Avoid assuming in-process calls are trusted; propagate identity deliberately and restrict module data access at code and database levels where feasible.

## Operational Implications

One artifact simplifies deployment, rollback, and local development. Monitor resource use and errors by module, isolate background workloads, make migrations backward-compatible, and recognize that one bad module can exhaust shared resources.

## Example Prompts For AI Assistants

```md
Use the Modular Monolith Skill to propose capability modules, owned data, public contracts, dependency rules, tests, security ownership, and module-level telemetry.
```

```md
Review this monolith for boundary erosion and recommend enforceable, incremental corrections.
```

## Review Checklist

- [ ] Modules match business capabilities and own data.
- [ ] Public contracts and allowed dependencies are explicit.
- [ ] Boundaries are enforced by tooling and tests.
- [ ] Authorization and identity propagation are defined.
- [ ] Deployment and resource-coupling risks are addressed.

## Related Skills

- [Domain-Driven Design Skill](domain-driven-design.md)
- [Microservices Skill](microservices.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Refactoring Skill](../software-engineering/refactoring.md)

