# Naiomi Engineering Skills MCP Server

A read-only Model Context Protocol server that makes this repository's Markdown skills, templates, checklists, playbooks, project contexts, and Spec Kit guidance available to AI assistants. It uses the official Python MCP SDK and FastMCP.

For the repository-wide usage sequence, see the [end-to-end workflow](../README.md#end-to-end-workflow). Client-ready configurations live in [adapters](../adapters/README.md).

## Tools

- `search_skills` — keyword-search skill documents
- `recommend_skills` — rank skills for an engineering requirement with optional project context and role-pack scope
- `get_skill` — retrieve one skill by its repository-relative path
- `get_template` — retrieve one template
- `get_checklist` — retrieve one checklist
- `get_playbook` — retrieve one playbook
- `get_context` — retrieve project-specific engineering guidance
- `list_skill_packs` — discover curated role packs and skill counts
- `get_skill_pack` — return ordered skill metadata and paths for a selected pack
- `list_categories` — list indexed document categories and skill subcategories
- `list_documents` — list document metadata, optionally filtered by category
- `get_spec_guidance` — retrieve or search guidance under `skills/spec-kit`

All reads are restricted to configured repository collections. Only `.md` files are indexed; pack metadata is read from the validated `skills/packs.json` catalog. Resolved paths must remain inside the requested collection, and errors are returned as safe messages without filesystem internals.

To use a role pack, call `list_skill_packs`, then `get_skill_pack(pack_id="backend-engineer")`. Load only the relevant returned paths with `get_skill`; a pack does not automatically load all member content or override local project instructions.

### Task-based recommendations

For example, invoke:

```text
recommend_skills(
  task="Implement idempotent REST payment requests",
  context_path="contexts/spring-boot-api.md",
  pack_id="backend-engineer",
  limit=5
)
```

All optional parameters may be omitted. A pack restricts candidates to its members; omit it to discover skills across the whole knowledge base. The engine ranks normalized task words using weighted titles, purposes, usage and implementation guidance, with rare terms weighted more strongly. A project context's explicit skill links can boost already relevant matches by 15%; they never add unrelated recommendations. For a multi-keyword request, at least one candidate must match a title term or two distinct task terms before recommendations are returned; this reduces false positives from an isolated ambiguous term. Single-keyword lookup and secondary matches after a task anchor remain supported. Scores are deterministic ranking signals rather than probabilities. Results include matched terms per field, usage boundaries, and source paths; load the relevant documents with `get_skill`.

The baseline is entirely local and does not interpret negation or infer semantic intent like an LLM. Review usage boundaries before applying recommendations, and broaden or rephrase the task if relevant guidance is missing. External embeddings and live-model quality evaluations are future extensions. The [offline retrieval benchmark](../evaluations/README.md) evaluates the same recommendation service and publishes relevance metrics in CI.

## Install and run

From `mcp/`:

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -e .
naiomi-engineering-skills-mcp
```

The server uses stdio by default. It discovers the repository root from this package. Set `NAIOMI_SKILLS_ROOT` to an alternate checkout root:

```bash
NAIOMI_SKILLS_ROOT=/path/to/naiomi-engineering-skills \
  naiomi-engineering-skills-mcp
```

Example MCP client configuration:

```json
{
  "mcpServers": {
    "naiomi-engineering-skills": {
      "command": "/absolute/path/to/mcp/.venv/bin/naiomi-engineering-skills-mcp",
      "env": {
        "NAIOMI_SKILLS_ROOT": "/absolute/path/to/naiomi-engineering-skills"
      }
    }
  }
}
```

## Development

Run the MCP Inspector after installing the CLI extra:

```bash
python -m pip install -e ".[cli]"
mcp dev src/naiomi_engineering_skills_mcp/server.py
```

The server intentionally starts with deterministic keyword search. Ranking favors title and summary matches, then heading and body matches.

Run the complete test suite from the repository root:

```bash
python -m unittest discover -s mcp/tests -v
```

## Retrieval Strategy

Use `search_skills` when the topic is known but the path is not, then call `get_skill` for full content. Use `list_documents` to browse collections and the typed getters for known templates, checklists, playbooks, and Spec Kit guidance. To load project context, call `list_documents(collection="contexts")`, select a returned path, and pass it to `get_context`, for example `get_context(path="contexts/spring-boot-api.md")`.

Keyword search is the stable baseline. A future semantic or hybrid implementation should preserve these tool contracts and:

- retain deterministic keyword fallback
- evaluate relevance on a versioned query set
- expose enough score provenance to debug ranking
- preserve Markdown-only indexing and path boundaries
- avoid sending private content to an embedding provider without an explicit policy

## Related Documents

- [Skills catalog](../skills/README.md)
- [Templates catalog](../templates/README.md)
- [Checklists catalog](../checklists/README.md)
- [Project contexts](../contexts/README.md)
- [Assistant adapters](../adapters/README.md)
- [Root index](../INDEX.md)
