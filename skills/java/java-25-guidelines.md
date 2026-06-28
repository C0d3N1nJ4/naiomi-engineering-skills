# Java 25 Guidelines Skill

## Purpose

Help humans and AI assistants write maintainable Java 25 code using its permanent language and library features while treating preview, incubator, experimental, and runtime features deliberately.

## When To Use This

Use this skill when creating, modernizing, or reviewing code whose build and production runtime target Java 25.

## When Not To Use This

Do not use Java 25 APIs or class-file output when consumers must run on an earlier Java release. For reusable libraries, follow the documented minimum Java version rather than the developer workstation's JDK.

## Core Principles

- Compile with a Java 25 toolchain and `--release 25`; test on every supported runtime.
- Prefer permanent features that make ownership, validation, and data flow clearer.
- Separate language choices from JVM tuning and measure runtime optimizations on representative workloads.
- Require explicit approval for preview, incubator, and experimental features.

## Recommended Practices

### Permanent Language Features

- Use flexible constructor bodies to validate or prepare arguments before `super(...)` or `this(...)`. Do not access the instance under construction before the explicit constructor invocation.
- Use module import declarations sparingly. They are useful for compact examples and cohesive modular APIs, but explicit imports are usually clearer in large production sources and public libraries.
- Use compact source files and instance `main` methods for learning, scripts, and small utilities. Keep conventional named classes and explicit entry points where packaging, frameworks, or maintainability benefit from them.

### Concurrency and Context

- Prefer `ScopedValue` for immutable, bounded context shared with callees or child threads; do not use it as mutable global state or a general dependency-injection mechanism.
- Keep scoped-value bindings short-lived and establish them at clear request or task boundaries.
- Continue to bound downstream concurrency when combining scoped values with virtual threads.
- Treat structured concurrency as a preview API in Java 25. Do not expose it through stable library APIs, and enable preview features only through an explicit project decision.

### Security, Runtime, and Operations

- Prefer the standard Key Derivation Function API to bespoke cryptographic derivation code. Select algorithms and parameters through the application's security policy and test provider availability.
- Evaluate compact object headers and AOT caches with realistic startup, footprint, latency, and compatibility measurements; do not assume they benefit every workload.
- Use Java Flight Recorder CPU-time profiling and method timing/tracing only with understood platform support and measured production overhead.
- Review Java 25 removals and deprecations during migration, including the removed 32-bit x86 port and experimental Graal JIT.

### Preview and Incubator Policy

Java 25 preview features include primitive types in patterns, `instanceof`, and `switch`; structured concurrency; stable values; and PEM encodings. The Vector API remains incubating, and some JFR capabilities are experimental.

- Keep preview features disabled by default.
- If approved, compile and run with `--enable-preview`, pin the exact JDK feature release, and test migration away from the feature.
- Do not publish stable library APIs that require preview or incubator types.
- Never confuse a feature that ships in Java 25 with a permanent Java SE API.

## Common Mistakes

- Assuming Java 25's likely vendor LTS status makes every included feature stable.
- Using module imports broadly and obscuring the origin of common type names.
- Treating scoped values as writable thread-locals.
- Enabling preview features for an entire build to simplify one implementation.
- Turning on AOT or JVM features without workload-specific benchmarks and rollback plans.

## Anti-Patterns

- Accessing `this`, instance members, or overridable behavior before constructor chaining is complete.
- Using compact source files for complex production applications.
- Leaking preview, incubator, or vendor-specific APIs into public contracts.
- Reimplementing cryptographic primitives or selecting weak KDF parameters for convenience.

## Example Implementation Guidance

```java
final class PositiveRange extends Range {
    PositiveRange(int start, int end) {
        if (start < 0 || end < start) {
            throw new IllegalArgumentException("invalid positive range");
        }
        super(start, end);
    }
}
```

Flexible constructor bodies make validation before delegation explicit. Keep pre-construction statements deterministic and independent of the new instance.

```java
private static final ScopedValue<String> REQUEST_ID = ScopedValue.newInstance();

static void handle(String requestId, Runnable action) {
    ScopedValue.where(REQUEST_ID, requestId).run(action);
}
```

Bind immutable context at a narrow boundary. Code that reads the value should define behavior for calls made outside that scope.

Run unit and integration tests with the Java 25 compiler and production JVM distribution. Add tests for constructor validation order, scoped-value isolation and lifetime, cancellation and virtual-thread behavior, module-path use, and cryptographic provider configuration. Benchmark AOT, object-header, GC, and JFR changes independently under representative load.

## Example Prompts For AI Assistants

```md
Apply the Java 25 Guidelines Skill to this code. Use permanent Java 25 features where they improve clarity, identify every preview or incubator dependency, preserve the supported runtime baseline, and add focused tests.
```

## Review Checklist

- [ ] The toolchain, `--release` value, CI, and production runtime agree on Java 25.
- [ ] Java 25-specific syntax and APIs improve clarity or operability.
- [ ] Preview, incubator, experimental, and vendor-specific features are identified and approved.
- [ ] Scoped context is immutable, bounded, and tested across task boundaries.
- [ ] Security and JVM changes are supported by policy, measurements, and rollback plans.
- [ ] Public library compatibility and consumer runtime requirements are preserved.

## Related Skills

- [Java 21 Guidelines Skill](java-21-guidelines.md)
- [Virtual Threads Skill](virtual-threads.md)
- [Pattern Matching Skill](pattern-matching.md)
- [Gradle Guidelines Skill](gradle-guidelines.md)

## References

- [OpenJDK JDK 25](https://openjdk.org/projects/jdk/25/)
- [Java SE 25 Language Changes](https://docs.oracle.com/en/java/javase/25/language/java-language-changes-summary.html)
- [Significant Changes in JDK 25](https://docs.oracle.com/en/java/javase/25/migrate/significant-changes-jdk-25.html)
- [Skill Writing Standard](../../standards/skill-writing-standard.md)
