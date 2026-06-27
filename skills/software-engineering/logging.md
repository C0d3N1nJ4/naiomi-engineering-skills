# Logging Skill

## Purpose

Help humans and AI coding assistants add and review logs that support debugging, operations, auditability, and incident response without creating noise or leaking sensitive data.

This skill focuses on application logs, log levels, structured fields, Java logging practices, and the relationship between logs and observability.

## When To Use This

Use this skill when:

- adding logs to new or changed behavior
- reviewing noisy or missing logs
- debugging production issues
- instrumenting boundary calls or important state transitions
- improving log safety and consistency
- replacing `System.out` or ad hoc prints

## When Not To Use This

Do not use this skill when:

- metrics, traces, or alerts are the primary need
- logging requirements are governed by a stricter compliance standard
- sensitive data handling is unclear and requires security review first
- logs would mask a missing error handling or testing strategy

## Core Principles

- Logs should help someone answer what happened, where, and why.
- Log at the level that matches actionability and severity.
- Use structured context instead of long unparseable messages where supported.
- Avoid duplicate logs for the same failure at multiple layers.
- Never log secrets, credentials, tokens, or sensitive personal data.
- Logs are operational signals, not a substitute for correct behavior.

## Recommended Practices

- In Java, use a project-approved logging facade such as SLF4J when available.
- Log boundary events such as requests, external calls, retries, and state transitions.
- Include stable identifiers such as request id, account id, order id, or job id when safe.
- Use `debug` for diagnostic detail, `info` for significant normal events, `warn` for recoverable concern, and `error` for failed operations needing attention.
- Log exceptions with stack traces at the boundary where they are handled or translated.
- Prefer parameterized logging over string concatenation.
- Keep log messages stable enough for search and alerting.
- Add sampling or rate limits for high-volume paths.

## Common Mistakes

- Logging the same exception at every layer.
- Using `error` for expected validation or user mistakes.
- Logging request bodies, tokens, passwords, or full payment data.
- Adding logs without identifiers needed to correlate events.
- Using string concatenation that performs unnecessary work when the log level is disabled.
- Logging success for every tight-loop operation and creating noise.
- Replacing tests with logs.

## Anti-Patterns

- `System.out.println` in production Java services.
- Catch-log-ignore failure handling.
- Log messages that say only "failed" without context.
- Dynamic log messages that cannot be searched reliably.
- Excessive debug logs left enabled by default.
- Sensitive data dumps during exception handling.

## Example Implementation Guidance

Use parameterized logging and include safe correlation context.

Example:

```java
private static final Logger log = LoggerFactory.getLogger(InvoiceJob.class);

public void run(InvoiceBatch batch) {
    log.info("Starting invoice batch batchId={} invoiceCount={}",
            batch.id(), batch.invoiceCount());

    try {
        invoiceService.process(batch);
    } catch (InvoiceProcessingException ex) {
        log.error("Invoice batch failed batchId={}", batch.id(), ex);
        throw ex;
    }
}
```

This log gives operators a stable event name, useful identifiers, and the exception stack at the handling boundary.

For AI coding assistants:

- follow the logging framework already used in the project
- include safe identifiers needed for debugging
- do not add logs that expose secrets or sensitive data
- avoid duplicate exception logging
- recommend metrics or traces when logs alone are not the right signal

## Example Prompts For AI Assistants

```md
Use the Logging Skill to review this Java change for missing, noisy, duplicate, or unsafe logs.
```

```md
Apply the Logging Skill to add useful logs around this external API call. Include safe correlation fields and avoid logging payload secrets.
```

```md
Use the Logging Skill to replace ad hoc print statements with project-standard logging.
```

## Review Checklist

Before accepting the logs, confirm:

- [ ] Log levels match severity and actionability.
- [ ] Messages include safe context needed for debugging.
- [ ] Sensitive data is not logged.
- [ ] Exceptions are logged at appropriate boundaries.
- [ ] Duplicate logs are avoided.
- [ ] High-volume paths are controlled.
- [ ] Java logging uses the project-approved framework.
- [ ] Metrics or traces are recommended where logs are insufficient.

## Related Skills

- [Error Handling Skill](error-handling.md)
- [Observability Skill](observability.md)
- [Performance Basics Skill](performance-basics.md)
- [Testing Pyramid Skill](testing-pyramid.md)

## References

- [Skill Writing Standard](../../standards/skill-writing-standard.md)
- [Skill Template](../../templates/skill-template.md)
