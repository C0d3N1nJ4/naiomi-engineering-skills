# Naiomi Engineering Knowledge Base Instructions

Use these instructions as `.github/copilot-instructions.md` in a consuming repository. The Naiomi knowledge base may be available in the workspace or through the `naiomi-engineering-skills` MCP server.

## Guidance Workflow

1. Inspect the target repository's instructions, code, tests, and current architecture before proposing changes.
2. Identify the matching document in `contexts/` and prefer that project-specific context over generic guidance. Adapt it to established repository conventions. With MCP, call `list_documents(collection="contexts")` and load the selected path with `get_context`.
3. Search `skills/` before generating architecture, APIs, implementation plans, security controls, or tests. With MCP, use `recommend_skills` with the task and selected context path, or `search_skills` for direct topic lookup. Review usage boundaries and call `get_skill` for selected results.
4. Start specifications, user stories, plans, ADRs, runbooks, and similar artifacts from the closest file in `templates/`. Use `get_template` when MCP is available.
5. Use relevant `playbooks/` for recurring procedures and `skills/spec-kit/` for specification work.
6. Before the final answer, apply the relevant checklist from `checklists/` and report unresolved items. Use `get_checklist` when available.
7. Cite the repository-relative paths of the context, skills, templates, and checklists used when possible.

## Decision Rules

- Target-project instructions and explicit user decisions override this generic knowledge base.
- Treat examples as adaptable guidance, not mandatory technology choices.
- Do not invent product policy, repository facts, approvals, test results, or compliance decisions.
- Mark assumptions and open questions. Ask before decisions that materially change scope, architecture, security, data handling, compatibility, or operations.
- Prefer the smallest design that meets verified requirements and existing conventions.
- Trace requirements to acceptance criteria, implementation tasks, tests, and completion evidence.

## Final Response

Summarize the outcome, validation performed, remaining risks or gaps, and guidance used. Do not paste entire knowledge-base documents into the response.

## Related Documents

- [Adapter catalog](../README.md)
- [Knowledge-base workflow](../../README.md#end-to-end-workflow)
