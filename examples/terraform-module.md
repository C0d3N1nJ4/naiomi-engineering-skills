# Example: Reusable Terraform Object-Storage Module

This example defines a narrow module for encrypted, private object storage. Provider-specific names are illustrative; the module contract and validation approach are reusable.

## Module Boundary

```mermaid
flowchart LR
  Root[Root configuration] -->|typed inputs| Module[Object storage module]
  Module --> Bucket[Private bucket]
  Module --> Encryption[Managed encryption key]
  Module --> Lifecycle[Lifecycle rules]
  Module --> Logging[Access logging]
  Module -->|stable outputs| Consumers[Application modules]
```

## Layout

```text
modules/object-storage/
  main.tf
  variables.tf
  outputs.tf
  versions.tf
  README.md
  examples/basic/
  tests/
```

## Contract Excerpt

```hcl
variable "name" {
  description = "Globally unique bucket name."
  type        = string
  validation {
    condition     = can(regex("^[a-z0-9][a-z0-9.-]{2,62}$", var.name))
    error_message = "name must satisfy the provider bucket naming rules."
  }
}

variable "retention_days" {
  description = "Days before noncurrent object versions expire."
  type        = number
  default     = 90
  validation {
    condition     = var.retention_days >= 30
    error_message = "retention_days must be at least 30."
  }
}

output "bucket_id" {
  description = "Stable identifier for the created bucket."
  value       = <provider_bucket_resource>.id
}
```

Pin Terraform and provider version ranges in `versions.tf`; commit the dependency lock file in root configurations. Avoid exposing entire provider resources as outputs because that accidentally expands the public contract.

## Security and State

Enforce public-access blocking, encryption, TLS-only access, versioning, ownership controls, access logging, and least-privilege policies. Mark sensitive outputs. Keep remote state encrypted, locked, access-controlled, and separated by environment; never place credentials in variables or state intentionally.

## Testing and Release

- Run formatting, initialization without backend, validation, linting, and provider security checks.
- Test valid and invalid inputs plus idempotent plans.
- Deploy an isolated fixture, assert controls, then destroy it.
- Review plan output before apply; run apply only from a protected environment.
- Version modules semantically, document inputs/outputs and breaking changes, and provide an upgrade example.

## Reuse Prompt

```text
Adapt this Terraform module example to [infrastructure capability]. Define a small typed contract, validations, secure defaults, stable outputs, provider/version constraints, state implications, examples, static checks, isolated integration tests, semantic release, and migration guidance.
```
## Related Guidance

- [Cloud Readiness Checklist](../checklists/cloud-readiness-checklist.md)
- [Security Review Checklist](../checklists/security-review-checklist.md)
