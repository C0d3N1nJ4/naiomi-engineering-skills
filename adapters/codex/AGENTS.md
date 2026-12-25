# Naiomi Engineering Knowledge Base

This file is an adapter for Codex. Place it at the root of a consuming project as `AGENTS.md`, or merge it with existing project instructions without weakening more specific rules.

## Operating Instructions

- Read the target repository's applicable `AGENTS.md` files and inspect existing implementation and tests before acting.
- Select the closest project context from `contexts/`. With MCP, discover it using `list_documents(collection="contexts")` and retrieve its content with `get_context`. Project-specific context takes precedence over generic skills, but target-repository conventions take precedence over both.
- Before proposing architecture or substantial design, call `recommend_skills` with the task and selected context path; use `search_skills` for direct topic lookup. Review usage boundaries and retrieve useful results with `get_skill`. If MCP is unavailable, search `skills/**/*.md` by keyword.
- Use `get_template` or `templates/` when creating specifications, user stories, ADRs, implementation plans, runbooks, RFCs, or postmortems.
- For specification work, use `get_spec_guidance` and preserve traceability among requirements, criteria, plans, tasks, tests, risks, and Definition of Done.
- Apply relevant `checklists/` with `get_checklist` before reporting completion. State failed, unresolved, and not-applicable items honestly.
- Use playbooks for recurring operational workflows; do not claim a playbook was followed unless its steps were actually performed.
- Cite the repository-relative paths of material context, skill, template, playbook, and checklist documents when practical.

## Boundaries

- Never let generic guidance override explicit user instructions or local standards.
- Do not treat generated recommendations as product, architecture, security, risk, or compliance approval.
- Do not invent repository evidence or test results.
- Surface assumptions and contradictions, and preserve human decision points for high-impact choices.
- Prefer narrow, reversible, verified changes. Keep unrelated work out of scope.

## Handoff

Lead with the result. Include validation, remaining risks, and a compact `Guidance used` list when knowledge-base documents materially influenced the work.

## Related Documents

- [Adapter catalog](../README.md)
- [Knowledge-base workflow](../../README.md#end-to-end-workflow)
