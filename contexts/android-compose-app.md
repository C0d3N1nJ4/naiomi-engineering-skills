# Android Compose App Project Context

## Scope

Use this context for an Android application whose user interface is primarily Jetpack Compose. Follow the repository's supported SDK, Kotlin, and dependency versions.

## Recommended Architecture

- Use unidirectional data flow with immutable UI state and explicit user actions.
- Separate Compose UI, presentation state holders, domain use cases, and data sources.
- Make repositories the boundary for local and remote data.
- Use feature modules when team scale, build performance, or ownership warrants them.
- Model offline, loading, empty, error, and recovery states deliberately.

## Folder Structure

```text
app/src/main/
  java/com/example/app/
    core/{designsystem,network,database,model}
    feature/<feature>/{ui,domain,data}
  res/
app/src/test/
app/src/androidTest/
```

In a multi-module project, move `core` and `feature` packages into corresponding Gradle modules.

## Preferred Technologies

- Kotlin, Jetpack Compose, Material 3
- ViewModel, coroutines, Flow, lifecycle-aware state collection
- Navigation Compose, Room, DataStore, WorkManager
- Retrofit/OkHttp or the repository-standard HTTP client
- Hilt or the established dependency-injection tool
- JUnit, coroutine test utilities, Compose UI testing, screenshot testing when valuable

## Coding Standards

- Hoist state and keep composables side-effect controlled and previewable.
- Expose immutable state and use sealed types for meaningful finite states.
- Never block the main thread; use structured concurrency.
- Keep strings, dimensions, colors, and accessibility semantics in appropriate resources or design-system tokens.
- Preserve state across configuration and process recreation where the user expects it.

## Testing Strategy

- Unit-test reducers, state holders, use cases, and repositories.
- Test persistence and network adapters at their boundaries.
- Use Compose tests for semantics and user behavior, not implementation details.
- Cover rotation, process recreation, offline use, retries, deep links, accessibility, and critical device/form-factor differences.

## Security Considerations

- Do not embed secrets in the APK or log tokens and personal data.
- Store sensitive local data with platform-appropriate protection and minimize retention.
- Validate deep links and untrusted intents.
- Use secure transport and network-security configuration; apply certificate pinning only with a safe rotation plan.
- Review WebView, exported components, backups, screenshots, clipboard use, and dependency provenance.

## Deployment Approach

Produce signed Android App Bundles through CI, separate build variants and configuration safely, run static analysis and tests, and publish through staged Play tracks. Monitor crashes, ANRs, performance, and rollout health; retain a halt or rollback strategy.

## Useful Skills To Consult

- [Clean Architecture](../skills/architecture/clean-architecture.md)
- [Kotlin](../skills/programming-languages/kotlin.md)
- [Java Records](../skills/java/records.md)
- [Secure Coding](../skills/security/secure-coding.md)
- [PII and GDPR](../skills/security/pii-gdpr.md)
- [Testing Pyramid](../skills/software-engineering/testing-pyramid.md)
- [Performance Basics](../skills/software-engineering/performance-basics.md)

## AI Assistant Prompts

```text
Apply the Android Compose project context to this screen. Inspect existing state, navigation, design-system, and testing patterns first. Propose UI state and events, lifecycle-safe data flow, accessibility semantics, offline/error behavior, previews, and focused tests without introducing a new framework unnecessarily.
```

```text
Review this Compose feature for unstable state, recomposition hazards, side effects, coroutine lifecycle errors, accessibility gaps, insecure local data, process-recreation bugs, and tests coupled to implementation details.
```

