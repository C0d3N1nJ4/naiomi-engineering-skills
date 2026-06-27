# Example: GitHub Actions CI for a Java Service

This reusable workflow validates a Gradle service without granting pull-request code unnecessary credentials.

## Pipeline

```mermaid
flowchart LR
  PR[Pull request] --> Validate[Formatting and static analysis]
  Validate --> Test[Unit tests]
  Test --> Component[Component tests]
  Component --> Build[Reproducible artifact]
  Build --> Scan[Dependency and artifact scans]
  Scan --> Evidence[Test reports and provenance]
  Main[Protected main] --> Release[Separate release workflow]
```

## Workflow

```yaml
name: ci
on:
  pull_request:
  push:
    branches: [main]

permissions:
  contents: read

concurrency:
  group: ci-${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true

jobs:
  verify:
    runs-on: ubuntu-latest
    timeout-minutes: 20
    steps:
      - uses: actions/checkout@<full-commit-sha>
        with:
          persist-credentials: false
      - uses: actions/setup-java@<full-commit-sha>
        with:
          distribution: temurin
          java-version: "21"
          cache: gradle
      - uses: gradle/actions/setup-gradle@<full-commit-sha>
      - name: Verify
        run: ./gradlew --no-daemon check
      - name: Upload test evidence
        if: always()
        uses: actions/upload-artifact@<full-commit-sha>
        with:
          name: test-reports
          path: build/reports/
          retention-days: 14
```

Replace action placeholders with reviewed immutable commit SHAs. Add a service container or Testcontainers setup for component tests; do not give forked pull requests release secrets.

## Hardening and Reuse

- Pin actions to full commits and use dependency update automation.
- Keep permissions read-only by default and elevate per job.
- Separate untrusted PR validation from publishing and deployment.
- Use OIDC and environment protection for releases instead of long-lived cloud secrets.
- Set timeouts, concurrency, artifact retention, and required branch checks.
- Cache dependencies, never untrusted build outputs used across trust boundaries.
- Publish test results, coverage trends, SBOM/provenance, and scan findings as review evidence.

## Validation Cases

Test a failing unit test, timeout, canceled superseded run, forked PR, unavailable dependency, cache miss, and release attempt without approval. Validate workflow syntax and any custom scripts locally where possible.

## Reuse Prompt

```text
Adapt this CI example to [build system and runtime]. Preserve least privilege, immutable action pins, untrusted-PR isolation, deterministic builds, test evidence, timeouts, concurrency, dependency caching, and a separate protected release path.
```
## Related Guidance

- [Code Review Checklist](../checklists/code-review-checklist.md)
- [Release Readiness Checklist](../checklists/release-readiness-checklist.md)
