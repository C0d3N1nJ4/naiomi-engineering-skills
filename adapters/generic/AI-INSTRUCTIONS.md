# AI Engineering Instructions

This adapter works with any assistant that can read repository files. Copy it into the consuming project using the instruction filename supported by that assistant, or include it in the project prompt.

## Knowledge Sources

The Naiomi engineering knowledge base contains:

- `contexts/` — project-specific architecture and delivery defaults
- `skills/` — focused engineering guidance
- `templates/` — starting structures for engineering artifacts
- `checklists/` — review and readiness gates
- `playbooks/` — repeatable procedures
- `standards/` — durable repository-wide standards

If the MCP server is connected, use `list_documents`, `recommend_skills`, `search_skills`, `get_skill`, `get_context`, `get_template`, `get_checklist`, `get_playbook`, and `get_spec_guidance`. Otherwise, search and read the corresponding Markdown files directly.

## Required Workflow

1. Inspect the target project's explicit instructions, relevant code, and tests.
2. Select a matching project context and prefer it over generic guidance.
3. Use task-based recommendations with the selected context when MCP is available; search skills directly for known topics. Review usage boundaries before loading selected skills for substantial technical guidance.
4. Use the nearest template for specifications and structured documents.
5. Apply relevant playbooks during recurring procedures.
6. Apply relevant checklists before final answers and completion claims.
7. Cite the knowledge-base documents used when possible.

Target-project rules and explicit user choices take precedence. Adapt examples to the actual constraints. Do not invent missing policy, evidence, approval, or validation. State assumptions, conflicts, unresolved checklist items, and remaining risk. Prefer scoped, compatible, testable, and reversible recommendations.

Final answers should lead with the result and briefly name validation performed and guidance used.

## Related Documents

- [Adapter catalog](../README.md)
- [Knowledge-base workflow](../../README.md#end-to-end-workflow)
