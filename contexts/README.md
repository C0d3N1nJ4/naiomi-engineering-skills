# Project Contexts

Contexts are assistant-loadable project profiles. They combine architecture, layout, technologies, coding practices, testing, security, deployment, relevant skills, and invocation prompts.

## Selection Guide

| Context | Choose for |
| --- | --- |
| [Spring Boot API](spring-boot-api.md) | Java HTTP APIs and backend services |
| [Android Compose App](android-compose-app.md) | Kotlin applications using Jetpack Compose |
| [WordPress Plugin](wordpress-plugin.md) | Distributable WordPress extensions |
| [AI Agent Platform](ai-agent-platform.md) | Tool-using agent runtimes and control planes |
| [RAG System](rag-system.md) | Evidence-grounded retrieval and generation |
| [Java Library](java-library.md) | Reusable Java APIs and published artifacts |
| [Kubernetes Microservice](kubernetes-microservice.md) | Independently deployed Kubernetes services |
| [Enterprise Integration](enterprise-integration.md) | APIs, messaging, files, and system integration |

## Precedence

Use the closest context before generic skills, then adapt it to repository evidence. Precedence is:

1. Explicit user decisions
2. Target-project instructions and constraints
3. Selected project context
4. Relevant engineering skills
5. Examples and general defaults

Do not combine contexts mechanically. If several apply, name the primary context and import only the relevant concerns from the others.

## Related Documents

- [Skills](../skills/README.md)
- [Templates](../templates/README.md)
- [Checklists](../checklists/README.md)
- [Adapters](../adapters/README.md)
- [Root index](../INDEX.md)

