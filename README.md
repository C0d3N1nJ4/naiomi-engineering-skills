# naiomi-engineering-skills

`naiomi-engineering-skills` is a reusable engineering knowledge base for AI coding assistants and the humans who guide them.

It is intended to give tools such as GitHub Copilot, Claude, Cursor, Codex, Spec Kit, and MCP clients a shared source of engineering judgment, repository conventions, reusable workflows, review practices, and context templates.

The repository is not a code library. It is an operating manual for high-quality software work across many projects.

## Why This Exists

AI coding assistants are most useful when they have durable context:

- how a team reasons about architecture
- what standards matter during implementation
- what review checklists should be applied before code is merged
- what workflows should be followed for common engineering tasks
- how project-specific context should be provided without burying it in chat history
- how tool-specific adapters should translate shared guidance into assistant-native formats

This repository exists to make that context explicit, reusable, versioned, and portable.

## How AI Assistants Should Use This Repository

AI assistants should treat this repository as a knowledge base, not as a source of blindly applied rules.

When using this repository, assistants should:

1. Identify the task type.
2. Load the relevant context, standards, playbooks, templates, and checklists.
3. Prefer repository-specific instructions from the target project when they conflict with generic guidance here.
4. Use the material here to improve planning, implementation, review, testing, and documentation.
5. Cite or summarize which guidance was applied when that helps the human reviewer.

Assistants should not:

- copy large documents into unrelated repositories without adaptation
- treat examples as production-ready defaults
- override explicit user or repository instructions
- invent missing policy and present it as established guidance

## How Humans Should Maintain This Repository

Humans should maintain this repository as a living engineering system.

Good maintenance means:

- keeping guidance specific enough to be useful and general enough to reuse
- updating documents when practices change
- adding examples after real workflows prove valuable
- retiring stale guidance instead of accumulating contradictory advice
- reviewing templates and checklists for clarity, accuracy, and tool compatibility
- separating durable standards from experimental ideas

Prefer small, well-named documents over large catch-all files. Each document should have a clear owner, audience, and intended use.

## Repository Map

| Path | Purpose |
| --- | --- |
| `skills/` | Reusable assistant skills and task-specific instruction packs. |
| `templates/` | Starter documents, prompts, specs, plans, and issue or PR structures. |
| `checklists/` | Review, readiness, release, testing, and operational checklists. |
| `examples/` | Concrete examples showing how guidance is applied. |
| `playbooks/` | Step-by-step workflows for recurring engineering situations. |
| `diagrams/` | Architecture, workflow, and system diagrams. |
| `standards/` | Durable engineering standards and conventions. |
| `workflows/` | Process definitions for development, review, release, incident response, and maintenance. |
| `contexts/` | Context packets that assistants can load for projects, domains, roles, or tasks. |
| `mcp/` | Future Model Context Protocol resources, server notes, schemas, and integration plans. |
| `adapters/` | Tool-specific translations for Copilot, Claude, Cursor, Codex, Spec Kit, and MCP clients. |
| `scripts/` | Automation utilities for validation, packaging, conversion, and publishing. |
| `docs/` | Repository-level documentation and planning. |

See [docs/repository-structure.md](docs/repository-structure.md) for detailed folder guidance.

## Future MCP Support

This repository is designed to eventually support MCP-based consumption.

The long-term goal is for MCP clients to discover and retrieve relevant engineering guidance as structured resources instead of relying on manual copy and paste. Possible MCP resources include:

- skill manifests
- checklist catalogs
- reusable context packets
- standards documents
- workflow definitions
- adapter metadata
- examples indexed by task type

The `mcp/` folder is reserved for this work. It should hold schemas, resource plans, server notes, capability maps, and integration experiments until the MCP interface is stable.

## Roadmap

Initial roadmap themes:

1. Establish the repository structure and contribution model.
2. Define core engineering standards and reusable review checklists.
3. Add assistant-ready context templates.
4. Create tool adapters for major AI coding assistants.
5. Build examples that demonstrate high-quality assistant collaboration.
6. Add validation scripts for document structure and metadata.
7. Introduce MCP resource definitions and prototype an MCP server.

See [docs/roadmap.md](docs/roadmap.md) for a fuller roadmap.

## License

This repository currently includes a placeholder license. Replace it with the intended open source or internal-use license before public distribution.
