# Gradle Guidelines Skill

## Purpose

Help humans and AI assistants maintain fast, reproducible, secure Gradle builds for enterprise Java projects.

## When To Use This

Use this skill when creating or changing Gradle builds, dependency management, plugins, test tasks, or CI behavior.

## When Not To Use This

Do not introduce Gradle into repositories standardized on another build tool or rewrite stable builds without a measurable goal.

## Core Principles

- The wrapper defines the build runtime.
- Builds must be reproducible and behave consistently locally and in CI.
- Dependency and plugin changes are supply-chain changes.

## Recommended Practices

- Commit and validate the Gradle Wrapper; use Java toolchains.
- Pin plugin versions and use dependency constraints or catalogs consistently.
- Enable dependency locking or verification where policy requires it.
- Keep task inputs/outputs declared and configuration-cache friendly.
- Separate unit, integration, and other verification suites predictably.

## Common Mistakes

- Using dynamic versions or unreviewed repositories.
- Reading environment state during configuration unnecessarily.
- Hiding business-specific logic in large build scripts.

## Anti-Patterns

- Depending on locally installed Gradle.
- Resolving dependencies from insecure or broad fallback repositories.
- Disabling tests or warnings to make CI green.

## Example Implementation Guidance

```kotlin
java {
    toolchain {
        languageVersion = JavaLanguageVersion.of(21)
    }
}

tasks.test {
    useJUnitPlatform()
}
```

Prefer convention plugins for repeated multi-project rules.

## Testing Advice

Run clean builds and focused tasks, test custom plugins with Gradle TestKit, and verify cache behavior and CI parity. Review lockfile or verification-metadata changes like source changes.

## Example Prompts For AI Assistants

```md
Use the Gradle Guidelines Skill to review this build change for reproducibility, toolchains, dependency risk, caching, and test-suite behavior.
```

## Review Checklist

- [ ] Wrapper, toolchain, plugins, and dependencies are controlled.
- [ ] Repositories and supply-chain changes are reviewed.
- [ ] Tasks declare inputs and outputs.
- [ ] Local and CI verification behavior agrees.

## Related Skills

- [Java 21 Guidelines Skill](java-21-guidelines.md)
- [Testing Pyramid Skill](../software-engineering/testing-pyramid.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Performance Basics Skill](../software-engineering/performance-basics.md)
