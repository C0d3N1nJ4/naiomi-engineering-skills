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

### Configure MCP in a consuming project

Install the MCP package in the knowledge-base checkout as described in the [MCP server guide](../mcp/README.md). Copy the VS Code example to the consuming project's `.vscode/mcp.json` (merge existing server definitions rather than replacing them).

Replace both `/ABSOLUTE/PATH/TO/naiomi-engineering-skills` placeholders with the actual absolute path to the knowledge-base checkout, not the consuming project's root. The command must point to the installed virtual environment executable. On Windows, use the virtual environment's `Scripts/naiomi-engineering-skills-mcp.exe` executable instead of its `bin/` executable and use valid JSON path escaping. The Claude Desktop example uses the same absolute-path approach.

After connecting the server, call `list_documents` with `collection` set to `contexts` and use the returned path with `get_context`. This verifies that the server reads the knowledge-base checkout independently of the consuming workspace.

## Native Agent Skills

From the knowledge-base checkout, run:

```bash
python scripts/generate_skill_registry.py --check
python scripts/generate_agent_skills.py
```

Each folder under `dist/agent-skills/` is a standalone native skill, for example `naiomi-architecture-hexagonal-architecture/`. Copy the whole folder (including `SKILL.md` and `LICENSE`) into a compatible client's project-level skills directory.

- [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills): `.github/skills/` or `.agents/skills/`.
- [Codex](https://developers.openai.com/codex/skills): `.agents/skills/`.
- [Claude Code](https://code.claude.com/docs/en/skills): `.claude/skills/`.

For example, a project-level Copilot installation on macOS/Linux:

```bash
mkdir -p /path/to/my-project/.github/skills
cp -R dist/agent-skills/naiomi-architecture-hexagonal-architecture \
  /path/to/my-project/.github/skills/
```

Review existing installations before copying; do not overwrite locally customized skills. Ask the assistant to apply the selected skill to a concrete task. Native discovery depends on the client supporting the open format; MCP is optional, and the original adapters still work.

The exporter preserves the full skill instructions. Links to other repository documents resolve to the public repository's canonical main-branch pages, so the core skill can be used offline while following optional links requires access. Use a fresh export directory after renaming or removing skills; the exporter refuses unexpected entries rather than deleting files.

## Shared Behavior

Every adapter instructs assistants to:

- prefer [project-specific context](../contexts/README.md) over generic guidance
- use task-based recommendations or search [skills](../skills/README.md) before architecture and substantial design; review usage boundaries before loading selected skills
- use [templates](../templates/README.md) for structured artifacts
- apply [checklists](../checklists/README.md) before completion claims
- cite material guidance when possible

## Related Documents

- [End-to-end workflow](../README.md#end-to-end-workflow)
- [MCP server](../mcp/README.md)
- [Root index](../INDEX.md)

