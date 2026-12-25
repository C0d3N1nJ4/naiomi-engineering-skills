# GitHub Actions Skill

## Purpose

Design secure GitHub Actions CI/CD workflows with explicit triggers, permissions, pinned dependencies, reproducible tests, artifacts and authorized deployments.

## When To Use This

- Creating a GitHub Actions workflow for build, test, packaging or release.
- Reviewing workflow permissions, third-party actions, OIDC and untrusted pull request boundaries.
- Improving CI concurrency, isolation and failure diagnostics.

## When Not To Use This

- Implementing application tests rather than pipeline execution.
- Deploying to environments with a mandated different orchestration system.

## Core Principles

- Treat workflow code and dependencies as privileged supply-chain inputs.
- Build and test untrusted changes without deployment secrets or write privileges.
- Promote immutable artifacts with traceable provenance.

## Recommended Practices

- Declare minimal workflow/job token permissions and use reviewed, immutable action references.
- Keep untrusted PR data out of shell interpolation; pass it through environment variables and validate it.
- Do not run untrusted checkout or code in a privileged pull_request_target workflow.
- Use environment policies and short-lived OIDC-based cloud identity when supported, with restricted subject and audience.
- Set timeouts, appropriate concurrency, bounded matrices, stable required-check names and diagnostic artifact retention.
- Cache dependencies with scoped keys, avoid trusting untrusted cached executables, and separate validation from deployment jobs.

## Common Mistakes

- Using mutable actions references can run changed code without review.
- Making tests continue-on-error hides regressions.
- Giving every job write permissions increases impact of a compromised dependency.

## Anti-Patterns

- Exposing production secrets to fork PR code.
- Re-running failures until green without diagnosing nondeterminism.

## Example Implementation Guidance

Example: a read-only pull_request workflow runs Gradle tests and uploads sanitized reports. A separate main-branch release workflow builds an immutable image from the reviewed commit, records its digest, and uses a restricted deployment identity after environment authorization. Test failure prevents promotion. Keep merge checks stable and avoid running untrusted PR code with deployment credentials.

## Example Prompts For AI Assistants

- Review this GitHub Actions workflow for permissions, action pinning, trigger trust, OIDC conditions and required-check bypasses.
- Design a CI pipeline with deterministic tests, reports and a separately authorized deployment job.

## Review Checklist

- [ ] Trigger trust and token permission boundaries are clear.
- [ ] External action dependencies are controlled.
- [ ] Required tests fail the workflow on regressions.
- [ ] Artifacts, secrets, deployment identity and approvals are protected.

## Related Skills

- [Docker](docker.md)
- [GitOps](gitops.md)
- [Secrets Management](../security/secrets-management.md)

## References

- [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use)
- [OpenID Connect](https://docs.github.com/en/actions/concepts/security/openid-connect)
