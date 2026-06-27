# WordPress Plugin Project Context

## Scope

Use this context for a distributable WordPress plugin. Preserve compatibility with the plugin's declared PHP and WordPress support policy.

## Recommended Architecture

- Keep the plugin bootstrap small and register behavior through hooks.
- Separate domain/application logic from WordPress adapters.
- Encapsulate admin UI, public UI, REST endpoints, persistence, and integrations.
- Prefix global identifiers or use namespaces and Composer autoloading.
- Make activation, upgrade, deactivation, and uninstall lifecycle behavior explicit.

## Folder Structure

```text
plugin-name.php
src/
  Domain/
  Application/
  Infrastructure/{WordPress,Persistence,Integration}
  Admin/
  PublicSite/
assets/{src,dist}
templates/
tests/{Unit,Integration}
languages/
uninstall.php
```

## Preferred Technologies

- PHP supported by the project, WordPress core APIs
- Composer with PSR-4 autoloading
- WordPress Coding Standards with PHPCS
- PHPUnit and the WordPress integration test suite
- `@wordpress/scripts` for Gutenberg or modern admin assets when applicable
- WP-CLI for repeatable administration and test setup

## Coding Standards

- Use WordPress APIs for capabilities, nonces, HTTP, scheduling, settings, and database access.
- Escape late for output, sanitize on input, and validate against domain rules.
- Prefix option, transient, hook, script, style, REST, and database identifiers.
- Make hooks thin and keep business logic independently testable.
- Internationalize user-facing strings and preserve backward compatibility.

## Testing Strategy

- Unit-test framework-independent rules.
- Integration-test hooks, REST routes, persistence, migrations, cron, activation, and uninstall behavior.
- Test supported WordPress/PHP combinations and multisite if declared.
- Exercise permissions, nonce failures, escaping, localization, plugin conflicts, and upgrade paths.

## Security Considerations

- Check capabilities and intent; a nonce is not authorization.
- Sanitize input, escape output for its context, and prepare SQL queries.
- Protect REST routes with explicit permission callbacks.
- Avoid unsafe deserialization, arbitrary file access, and untrusted redirects.
- Minimize stored personal data and document deletion behavior.

## Deployment Approach

Build a deterministic ZIP excluding development files and secrets. Run coding standards and compatibility tests, update metadata and changelog, test clean install and upgrade, and publish through a reviewed release workflow. Preserve database rollback or forward-repair guidance.

## Useful Skills To Consult

- [Secure Coding](../skills/security/secure-coding.md)
- [OWASP Top 10](../skills/security/owasp-top-10.md)
- [Authentication](../skills/security/authentication.md)
- [Authorization](../skills/security/authorization.md)
- [REST API Design](../skills/api-design/rest-api-design.md)
- [API Versioning](../skills/api-design/api-versioning.md)

## AI Assistant Prompts

```text
Apply the WordPress Plugin project context to this change. Inspect supported versions and existing hooks first. Keep hooks thin, use WordPress APIs, specify capability and nonce checks, sanitation and context-specific escaping, lifecycle effects, internationalization, compatibility, and unit/integration tests.
```

```text
Perform a WordPress plugin review focused on capability checks, CSRF, REST permissions, SQL preparation, output escaping, stored XSS, file operations, identifier collisions, upgrade safety, and uninstall data handling. Report exploitable paths first.
```

