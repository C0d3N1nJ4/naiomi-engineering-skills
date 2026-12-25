# Docker Skill

## Purpose

Design reproducible Docker container images with multi-stage builds, minimal runtime contents, secure build inputs and predictable application startup.

## When To Use This

- Writing or reviewing a Dockerfile, image build or container runtime configuration.
- Reducing image size and removing build tools from runtime layers.
- Building an OCI image for local development and deployment.

## When Not To Use This

- Selecting cluster scheduling and workload orchestration; use Kubernetes guidance.
- A repository does not need a deployable container artifact.

## Core Principles

- Build once and promote the same immutable artifact.
- Separate build tools and secrets from the runtime image.
- Run with the least privileges the application needs.

## Recommended Practices

- Use an approved base image and controlled digest or version updates; rebuild for security patches.
- Use multi-stage builds and a restrictive .dockerignore.
- Copy only runtime artifacts; use BuildKit secret mounts rather than ARG or ENV for build credentials.
- Use a non-root identity, appropriate file permissions, exec-form startup and graceful termination.
- Scan final images, record SBOM and provenance where supported, and test the actual image.
- Use persistent storage only for intentional state; externalize configuration and secrets.

## Common Mistakes

- Using latest without a controlled update strategy breaks reproducibility.
- Copying the whole build directory leaks unnecessary files into layers.
- Treating a build argument as a secret can expose credentials.

## Anti-Patterns

- Running privileged containers to fix filesystem permissions.
- Rebuilding separately for each environment instead of promoting a tested digest.

## Example Implementation Guidance

Example: build a Java application with the version-controlled Gradle wrapper in a builder stage. Copy only its executable artifact into a supported JRE image, set a non-root user and run the JVM as the main process. Build with a reviewed base digest, scan the final image and smoke-test startup, shutdown and write permissions before promotion.

## Example Prompts For AI Assistants

- Review this Dockerfile for multi-stage build boundaries, base-image updates, secret handling, non-root execution and reproducibility.
- Design a minimal OCI build and a CI smoke test that verifies the actual runtime image.

## Review Checklist

- [ ] Base image update policy and build inputs are explicit.
- [ ] No credentials or unnecessary tools enter runtime layers.
- [ ] Runtime identity and graceful shutdown are verified.
- [ ] Image scan, smoke test and immutable promotion are defined.

## Related Skills

- [Kubernetes](kubernetes.md)
- [Secrets Management](../security/secrets-management.md)
- [Testcontainers](../testing/testcontainers.md)

## References

- [Docker build best practices](https://docs.docker.com/build/building/best-practices/)
- [Multi-stage builds](https://docs.docker.com/build/building/multi-stage/)
