# Code Review Checklist

Use this checklist proportionately. Mark non-applicable items as `N/A` with a short reason.

## Scope and Intent

- [ ] The change matches the issue/spec and avoids unrelated scope.
- [ ] Assumptions, behavior changes, and compatibility impact are visible.
- [ ] The implementation is the simplest design that meets the requirements.

## Correctness

- [ ] Success, empty, boundary, failure, timeout, cancellation, and concurrency paths are correct where relevant.
- [ ] Invariants and transaction boundaries are preserved.
- [ ] Errors are handled at the right boundary and retain useful cause/context.
- [ ] Resource lifecycles and cleanup are safe.

## Design and Maintainability

- [ ] Names and abstractions communicate domain intent.
- [ ] Dependencies point in the intended direction.
- [ ] Duplication, complexity, and comments are justified.
- [ ] Public contracts and migrations remain compatible or have an approved plan.

## Security and Privacy

- [ ] Inputs are validated and outputs encoded for their sink.
- [ ] Authentication, object/function authorization, and tenant isolation are enforced.
- [ ] Secrets and sensitive data are absent from code, logs, errors, and telemetry.
- [ ] Dependencies, deserialization, file/network access, and resource limits are safe.

## Tests

- [ ] Tests cover changed behavior and would fail for a real regression.
- [ ] Unit, integration, contract, and end-to-end levels are used proportionately.
- [ ] Tests are deterministic, independent, and behavior-focused.
- [ ] Security and failure cases are included.

## Operations

- [ ] Logs, metrics, traces, and alerts answer relevant operational questions.
- [ ] Performance, capacity, retry, and downstream impact are understood.
- [ ] Configuration, documentation, and runbooks are updated.
- [ ] Rollout, rollback, and feature-flag cleanup are safe.

## Review Outcome

- Decision: Approve / Comment / Request changes
- Blocking findings: [Links]
- Follow-up work: [Issues]

## Related Guidance

- [Checklists catalog](README.md)
- [Definition of Done](../skills/spec-kit/definition-of-done.md)
