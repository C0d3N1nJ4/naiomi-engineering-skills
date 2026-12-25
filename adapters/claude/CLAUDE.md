# Naiomi Engineering Knowledge Base

Use this adapter as `CLAUDE.md` at the root of a consuming project. Configure the companion MCP server with `claude_desktop_config.example.json`, replacing both absolute path placeholders.

## How To Use the Knowledge Base

1. Read the target project's instructions and inspect relevant code and tests.
2. Use `list_documents` to find an applicable profile in `contexts`; load the selected path with `get_context` and prefer project-specific context over generic guidance.
3. Call `recommend_skills` with the task and selected context path before proposing architecture, API, security, implementation, or testing guidance. Use `search_skills` for direct topic lookup. Review usage boundaries and load selected documents with `get_skill`.
4. Use `get_template` when drafting specifications, stories, plans, ADRs, RFCs, runbooks, or postmortems.
5. Use `get_spec_guidance` for Spec Kit artifacts and retain links between requirements, acceptance criteria, plan decisions, tasks, tests, risks, and completion evidence.
6. Use playbooks for repeatable procedures.
7. Apply relevant checklists with `get_checklist` before the final response. Explicitly report unresolved checks.
8. Cite material documents by their repository-relative paths when possible.

## Judgment and Safety

Local project rules and user instructions override this knowledge base. Treat technology choices and examples as defaults to evaluate, not mandates. Do not invent policy, approvals, repository facts, or successful validation. Mark uncertainty and preserve human decisions for consequential scope, architecture, security, privacy, compatibility, and operational choices.

In the final response, state the outcome, evidence, remaining gaps, and guidance used without reproducing whole documents.

## Related Documents

- [Adapter catalog](../README.md)
- [MCP server](../../mcp/README.md)
