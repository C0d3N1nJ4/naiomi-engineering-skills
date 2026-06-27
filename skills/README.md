# Engineering Skills

Skills are focused operating guides for repeatable engineering work. Each skill explains when it applies, when it does not, recommended practices, failure patterns, implementation guidance, prompts, and a review checklist.

## How To Use Skills

1. Start with the applicable [project context](../contexts/README.md).
2. Search by task or browse the categories below.
3. Read the smallest set of relevant skills before designing or implementing.
4. Combine guidance deliberately; local project instructions and explicit user decisions take precedence.
5. Apply the skill review checklists before completion and cite material skills in the handoff.

With the [MCP server](../mcp/README.md), call `search_skills` before `get_skill`. Without MCP, search these Markdown files directly.

## Categories

| Category | Use for |
| --- | --- |
| [Agentic AI](agentic-ai/) | Agent design, tools, memory, MCP, planning, and multi-agent systems |
| [AI Engineering](ai-engineering/) | RAG, embeddings, evaluation, guardrails, LLMOps, and AI security |
| [API Design](api-design/) | REST, GraphQL, gRPC, OpenAPI, errors, versioning, and idempotency |
| [Architecture](architecture/) | System structure, boundaries, events, domains, and service decomposition |
| [Java](java/) | Modern Java language and Gradle practices |
| [Security](security/) | Identity, authorization, secrets, privacy, threats, and secure coding |
| [Software Engineering](software-engineering/) | Code quality, testing, errors, observability, and performance |
| [Spec Kit](spec-kit/) | Specifications, requirements, criteria, plans, tasks, tests, risks, and done |
| [Spring Boot](spring-boot/) | Configuration, APIs, persistence, security, testing, and observability |

The complete file-level catalog is in the [root index](../INDEX.md).

## Authoring and Review

New skills must follow the [Skill Writing Standard](../standards/skill-writing-standard.md) and [skill template](../templates/skill-template.md). Run:

```bash
python scripts/check_required_sections.py
python scripts/validate_markdown.py
```

## Related Documents

- [Repository workflow](../README.md#end-to-end-workflow)
- [Templates](../templates/README.md)
- [Checklists](../checklists/README.md)
- [Contexts](../contexts/README.md)
- [Contributing](../CONTRIBUTING.md)

