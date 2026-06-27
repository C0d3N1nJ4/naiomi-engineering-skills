# Spring Boot Configuration Guidelines Skill

## Purpose

Help humans and AI assistants create typed, validated, secure, and operationally predictable Spring Boot configuration.

## When To Use This

Use this skill for properties, profiles, secrets, feature flags, environment overrides, and configuration review.

## When Not To Use This

Do not use configuration to hide domain rules, create an ungoverned scripting system, or store runtime business data.

## Core Principles

- Configuration is an external contract and should fail fast when invalid.
- Secrets and ordinary settings have different lifecycles.
- Defaults must be safe and environment behavior must be observable.

## Recommended Practices

- Bind cohesive settings with immutable `@ConfigurationProperties` types.
- Validate required values, ranges, URLs, and durations at startup.
- Use profiles sparingly for genuine environment composition.
- Retrieve secrets through approved stores and rotate without source changes.
- Document ownership, defaults, units, and restart requirements.

## Common Mistakes

- Scattering `@Value` strings throughout the codebase.
- Encoding many profile combinations in files.
- Giving production-sensitive settings unsafe defaults.

## Anti-Patterns

- Secrets committed in configuration.
- Boolean flags with no removal date or owner.
- Silent fallback after invalid critical configuration.

## Example Implementation Guidance

```java
@ConfigurationProperties("payment.client")
public record PaymentClientProperties(
        @NotNull URI baseUrl,
        @NotNull @DurationMin(millis = 1) Duration timeout) {}
```

Register scanning, validate at startup, and expose only non-sensitive effective settings to diagnostics.

## Testing Advice

Use configuration binding tests for valid, missing, malformed, and boundary values. Test precedence deliberately, verify production startup with representative configuration, and ensure diagnostic output redacts secrets.

## Example Prompts For AI Assistants

```md
Apply the Spring Boot Configuration Guidelines Skill to consolidate these settings into validated properties. Include precedence, secret handling, startup failure, documentation, and tests.
```

## Review Checklist

- [ ] Configuration is typed, cohesive, and validated.
- [ ] Defaults and precedence are intentional.
- [ ] Secrets are external, redacted, and rotatable.
- [ ] Flags and settings have owners and lifecycle guidance.

## Related Skills

- [Security Guidelines Skill](security-guidelines.md)
- [Observability Guidelines Skill](observability-guidelines.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Error Handling Skill](../software-engineering/error-handling.md)
