# Repository Structure

This document defines the intended purpose, boundaries, and example contents for every top-level folder.

## `skills/`

Purpose: Store reusable assistant skills and task-specific instruction packs.

What belongs here:

- skill definitions for repeatable engineering tasks
- role-specific assistant behavior instructions
- task routing guidance
- reusable skill metadata

What does not belong here:

- general repository documentation
- completed examples
- project-specific secrets or private context
- tool-specific adapter files unless the skill is intentionally tool-specific

Example documents:

- `skills/code-review-skill.md`
- `skills/refactoring-skill.md`
- `skills/test-planning-skill.md`

## `evaluations/`

Purpose: Store versioned evaluation scenarios and guidance for measuring skill discovery quality.

What belongs here:

- labelled input requirements and expected canonical skill IDs
- evaluation thresholds, metrics definitions, and benchmark usage guidance

What does not belong here:

- private project requirements or credentials
- generated reports or temporary results (write to `dist/evaluations/`)

Example: [Skill discovery benchmark](../evaluations/datasets/skill-discovery-v1.json).

## `templates/`

Purpose: Store reusable starter artifacts that humans or assistants can copy and complete.

What belongs here:

- architecture decision record templates
- design proposal templates
- implementation plan templates
- pull request description templates
- issue templates
- prompt or context templates

What does not belong here:

- completed examples
- mandatory engineering standards
- long-form process documentation

Example documents:

- `templates/adr-template.md`
- `templates/implementation-plan-template.md`
- `templates/pr-description-template.md`

## `checklists/`

Purpose: Store structured verification lists for review, readiness, quality, and operations.

What belongs here:

- code review checklists
- release readiness checklists
- testing checklists
- security review checklists
- documentation readiness checklists

What does not belong here:

- narrative process guides
- templates intended to be copied as full documents
- broad philosophical guidance

Example documents:

- `checklists/code-review.md`
- `checklists/release-readiness.md`
- `checklists/security-review.md`

## `examples/`

Purpose: Store concrete examples that show how repository guidance should be applied.

What belongs here:

- completed sample ADRs
- example implementation plans
- annotated pull request descriptions
- before-and-after assistant workflows
- realistic sample context packets

What does not belong here:

- canonical standards
- templates without completed content
- production project source code unless it exists only as a teaching example

Example documents:

- `examples/sample-adr.md`
- `examples/sample-code-review.md`
- `examples/sample-context-packet.md`

## `playbooks/`

Purpose: Store step-by-step workflows for recurring engineering situations.

What belongs here:

- incident response playbooks
- dependency upgrade playbooks
- migration playbooks
- debugging playbooks
- release playbooks
- performance investigation playbooks

What does not belong here:

- short pass/fail checklists
- static standards
- examples that do not prescribe a workflow

Example documents:

- `playbooks/dependency-upgrade.md`
- `playbooks/production-incident.md`
- `playbooks/large-refactor.md`

## `diagrams/`

Purpose: Store visual explanations of architecture, workflows, and repository organization.

What belongs here:

- Mermaid diagrams
- exported architecture diagrams
- workflow diagrams
- system maps
- source files for generated diagrams

What does not belong here:

- prose-only documentation
- unrelated image assets
- generated diagrams without their source when source is available

Example documents:

- `diagrams/repository-map.mmd`
- `diagrams/mcp-resource-flow.mmd`
- `diagrams/review-workflow.mmd`

## `standards/`

Purpose: Store durable engineering standards and conventions.

What belongs here:

- coding standards
- testing standards
- documentation standards
- architecture standards
- security standards
- accessibility standards

What does not belong here:

- experimental proposals
- project-specific exceptions
- tool-specific prompt formats
- procedural playbooks

Example documents:

- `standards/testing.md`
- `standards/documentation.md`
- `standards/api-design.md`

## `workflows/`

Purpose: Store process definitions for how engineering work moves through states.

What belongs here:

- development workflow definitions
- review workflow definitions
- release workflow definitions
- maintenance workflows
- issue triage workflows

What does not belong here:

- individual task playbooks
- standards that define quality expectations
- tool adapters

Example documents:

- `workflows/pull-request-review.md`
- `workflows/release-management.md`
- `workflows/issue-triage.md`

## `contexts/`

Purpose: Store assistant-loadable context packets for projects, domains, roles, or task types.

What belongs here:

- project context templates
- domain context packets
- role context packets
- task framing documents
- context metadata conventions

What does not belong here:

- secrets, credentials, tokens, or private data
- raw chat transcripts
- undocumented memory dumps
- long documents that cannot be scoped to a task

Example documents:

- `contexts/project-context-template.md`
- `contexts/frontend-context.md`
- `contexts/reviewer-context.md`

## `mcp/`

Purpose: Provide structured, read-only access to this knowledge base through Model Context Protocol clients.

What belongs here:

- Python FastMCP server source and packaging
- safe Markdown loaders and search
- MCP tool definitions and tests
- server usage and retrieval strategy documentation

What does not belong here:

- general standards that belong in `standards/` or `skills/`
- tool-specific adapters for non-MCP tools
- production secrets or server credentials

Example documents:

- `mcp/src/naiomi_engineering_skills_mcp/server.py`
- `mcp/src/naiomi_engineering_skills_mcp/loaders.py`
- `mcp/README.md`

## `adapters/`

Purpose: Store tool-specific translations of shared guidance.

What belongs here:

- GitHub Copilot instruction mappings
- Claude project instruction mappings
- Cursor rule mappings
- Codex instruction mappings
- Spec Kit mappings
- MCP client adapter notes

What does not belong here:

- source standards that should remain tool-agnostic
- examples unrelated to a specific tool
- private user settings

Example documents:

- `adapters/copilot/copilot-instructions.md`
- `adapters/claude/CLAUDE.md`
- `adapters/cursor/rules/engineering-skills.mdc`
- `adapters/codex/AGENTS.md`
- `adapters/vscode/mcp.json`

## `scripts/`

Purpose: Store automation utilities for maintaining and packaging the repository.

What belongs here:

- validation scripts
- metadata generation scripts
- documentation linting scripts
- adapter build scripts
- MCP catalog generation scripts

What does not belong here:

- application source code unrelated to this knowledge base
- scripts requiring secrets by default
- generated output that should be ignored or published elsewhere

Example documents:

- `scripts/validate-docs.sh`
- `scripts/build-adapters.sh`
- `scripts/generate-mcp-catalog.sh`

## `docs/`

Purpose: Store repository-level documentation and planning.

What belongs here:

- repository vision
- repository structure
- roadmap
- governance notes
- maintenance guidance
- architectural overview of the knowledge base itself

What does not belong here:

- reusable engineering standards
- templates
- examples
- assistant skills
- tool adapters

Example documents:

- `docs/repository-vision.md`
- `docs/repository-structure.md`
- `docs/roadmap.md`

## Related Documents

- [Repository README](../README.md)
- [Knowledge Base Index](../INDEX.md)
- [Contributing](../CONTRIBUTING.md)
