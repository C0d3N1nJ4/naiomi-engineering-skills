# AI Coding Assistant Adapters

Adapters translate the shared knowledge-base workflow into assistant-native instruction and MCP configuration formats. Shared engineering guidance remains in `skills/`; adapters should stay thin.

## Catalog and Installation

| Assistant | Adapter | Typical destination |
| --- | --- | --- |
| GitHub Copilot | [Instructions](copilot/copilot-instructions.md) | `.github/copilot-instructions.md` |
| Codex | [AGENTS.md](codex/AGENTS.md) | Repository-root `AGENTS.md` |
| Cursor | [Project rule](cursor/rules/engineering-skills.mdc) | `.cursor/rules/engineering-skills.mdc` |
| Claude | [CLAUDE.md](claude/CLAUDE.md) | Repository-root `CLAUDE.md` |
| Claude Desktop | [MCP configuration](claude/claude_desktop_config.example.json) | Merge into Claude Desktop configuration |
| Generic assistants | [AI Instructions](generic/AI-INSTRUCTIONS.md) | Assistant-supported instruction location |
| VS Code | [MCP configuration](vscode/mcp.json) | `.vscode/mcp.json` |

Copy or merge the relevant adapter into the consuming repository. Replace path placeholders and preserve stronger local instructions. Connect the [MCP server](../mcp/README.md) when the assistant supports MCP; otherwise make the Markdown knowledge base available locally.

## Shared Behavior

Every adapter instructs assistants to:

- prefer [project-specific context](../contexts/README.md) over generic guidance
- search [skills](../skills/README.md) before architecture and substantial design
- use [templates](../templates/README.md) for structured artifacts
- apply [checklists](../checklists/README.md) before completion claims
- cite material guidance when possible

## Related Documents

- [End-to-end workflow](../README.md#end-to-end-workflow)
- [MCP server](../mcp/README.md)
- [Root index](../INDEX.md)

