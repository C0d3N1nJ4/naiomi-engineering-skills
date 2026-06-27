# Repository Vision

`naiomi-engineering-skills` is a portable engineering knowledge base for human-led, AI-assisted software development.

The repository captures reusable software engineering practices in formats that can be read by people, adapted by teams, and consumed by AI coding assistants.

## Mission

Help AI assistants and humans collaborate with shared engineering context.

The repository should improve:

- architectural reasoning
- implementation planning
- code review quality
- documentation consistency
- testing discipline
- release readiness
- context handoff across tools

## Design Goals

### Assistant-Readable

Documents should be explicit about purpose, scope, inputs, and expected outputs. An assistant should be able to determine when a document applies and how to use it without guessing.

### Human-Maintainable

Humans should be able to review, update, and govern the repository without needing tool-specific knowledge. Shared guidance should stay independent from any single assistant.

### Tool-Portable

Core guidance should be reusable across GitHub Copilot, Claude, Cursor, Codex, Spec Kit, MCP clients, and future tools. Tool-specific packaging belongs in `adapters/`.

### MCP-Enabled

The repository provides structured discovery and read-only retrieval through a Python FastMCP server while retaining direct Markdown access.

## Non-Goals

This repository is not:

- a replacement for project-specific documentation
- a package registry
- a prompt dump
- a private memory store
- a place for secrets or credentials
- a substitute for human review

## Guiding Architecture

The repository separates knowledge by use:

- `standards/` defines durable expectations
- `playbooks/` defines procedures
- `checklists/` supports verification
- `templates/` supports repeatable artifact creation
- `contexts/` packages background for assistants
- `examples/` shows completed applications of the guidance
- `adapters/` maps shared guidance into tool-specific formats
- `mcp/` provides structured access for MCP clients

This separation should keep the repository understandable as it grows.

## Related Documents

- [Repository README](../README.md)
- [Repository Structure](repository-structure.md)
- [Roadmap](roadmap.md)
