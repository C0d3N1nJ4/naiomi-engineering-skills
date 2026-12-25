"""FastMCP server exposing the Naiomi engineering knowledge base."""

from __future__ import annotations

from typing import Any

from mcp.server.fastmcp import FastMCP

from .config import COLLECTIONS, Settings
from .loaders import (
    DocumentNotFoundError,
    UnsafePathError,
    iter_documents,
    load_document,
    normalize_requested_path,
)
from .models import error_result
from .search import keyword_search
from .recommendations import STRATEGY, recommend
from .packs import load_skill_packs, select_skill_pack

mcp = FastMCP(
    "Naiomi Engineering Skills",
    instructions=(
        "Read-only access to curated engineering skills, templates, checklists, "
        "playbooks, project contexts, and Spec Kit guidance. Search before loading "
        "documents when the exact path is unknown."
    ),
)


def _settings() -> Settings:
    return Settings.load()


def _get(collection: str, path: str) -> dict[str, Any]:
    try:
        relative = normalize_requested_path(collection, path)
        return {"ok": True, "document": load_document(_settings(), collection, relative).result()}
    except (DocumentNotFoundError, UnsafePathError, ValueError) as exc:
        return error_result(str(exc))
    except (OSError, UnicodeError):
        return error_result("The document could not be read.")


@mcp.tool()
def search_skills(query: str, category: str | None = None, limit: int = 10) -> dict[str, Any]:
    """Keyword-search skill Markdown by title, summary, headings, and content.

    Use this first when you know a topic but not the exact skill path. An optional
    skill category such as `security`, `java`, or `spec-kit` narrows the search.
    """
    try:
        settings = _settings()
        bounded_limit = min(limit, settings.max_results)
        documents = iter_documents(settings, "skills", category)
        results = keyword_search(documents, query, bounded_limit)
        return {
            "ok": True,
            "query": query,
            "count": len(results),
            "results": [result.result() for result in results],
        }
    except ValueError as exc:
        return error_result(str(exc))
    except (OSError, UnicodeError):
        return error_result("The skill index could not be read.")


@mcp.tool()
def recommend_skills(
    task: str,
    context_path: str | None = None,
    pack_id: str | None = None,
    limit: int = 5,
) -> dict[str, Any]:
    """Rank skills for a task with optional project context and role-pack scope.

    Results contain metadata, matched task terms, context boost and usage
    boundaries. Scores are ranking signals, not confidence probabilities.
    Use get_skill for the full guidance of selected results.
    """
    try:
        settings = _settings()
        documents = iter_documents(settings, "skills")
        context = None
        if context_path is not None:
            context = load_document(
                settings, "contexts", normalize_requested_path("contexts", context_path)
            )
        if pack_id is not None:
            pack = select_skill_pack(settings.repository_root, pack_id)
            allowed = {f"skills/{skill_id}.md" for skill_id in pack.skill_ids}
            documents = [document for document in documents if document.path in allowed]
        results = recommend(documents, task, context=context, limit=min(limit, settings.max_results))
        return {
            "ok": True,
            "strategy": STRATEGY,
            "context_path": context.path if context else None,
            "pack_id": pack_id,
            "count": len(results),
            "results": results,
        }
    except (DocumentNotFoundError, UnsafePathError, ValueError) as exc:
        return error_result(str(exc))
    except (OSError, UnicodeError):
        return error_result("Skill recommendations could not be generated.")


@mcp.tool()
def get_skill(path: str) -> dict[str, Any]:
    """Get the full Markdown for one skill using a search result path."""
    return _get("skills", path)


@mcp.tool()
def get_template(path: str) -> dict[str, Any]:
    """Get a reusable Markdown template by name or repository-relative path."""
    return _get("templates", path)


@mcp.tool()
def get_checklist(path: str) -> dict[str, Any]:
    """Get a review or readiness checklist by name or repository-relative path."""
    return _get("checklists", path)


@mcp.tool()
def get_playbook(path: str) -> dict[str, Any]:
    """Get an operational playbook by name or repository-relative path."""
    return _get("playbooks", path)


@mcp.tool()
def get_context(path: str) -> dict[str, Any]:
    """Get project-specific engineering guidance by name or repository-relative path."""
    return _get("contexts", path)


@mcp.tool()
def list_skill_packs() -> dict[str, Any]:
    """List curated engineering role packs and their skill counts."""
    try:
        packs = load_skill_packs(_settings().repository_root)
        return {"ok": True, "count": len(packs), "packs": [pack.metadata() for pack in packs.values()]}
    except ValueError as exc:
        return error_result(str(exc))
    except (OSError, UnicodeError):
        return error_result("The skill pack catalog could not be read.")


@mcp.tool()
def get_skill_pack(pack_id: str) -> dict[str, Any]:
    """Get an ordered pack of skill metadata and paths; load selected content with get_skill."""
    try:
        settings = _settings()
        pack = select_skill_pack(settings.repository_root, pack_id)
        documents = [
            {"id": skill_id, **load_document(settings, "skills", f"{skill_id}.md").metadata()}
            for skill_id in pack.skill_ids
        ]
        return {"ok": True, "pack": {**pack.metadata(), "skills": documents}}
    except (DocumentNotFoundError, UnsafePathError, ValueError) as exc:
        return error_result(str(exc))
    except (OSError, UnicodeError):
        return error_result("The skill pack could not be read.")


@mcp.tool()
def list_categories() -> dict[str, Any]:
    """List document collections and skill categories with Markdown counts."""
    try:
        settings = _settings()
        documents = iter_documents(settings)
        collections: dict[str, int] = {name: 0 for name in COLLECTIONS}
        skill_categories: dict[str, int] = {}
        for document in documents:
            collections[document.collection] += 1
            if document.collection == "skills":
                skill_categories[document.category] = skill_categories.get(document.category, 0) + 1
        return {
            "ok": True,
            "collections": collections,
            "skill_categories": dict(sorted(skill_categories.items())),
        }
    except (OSError, UnicodeError):
        return error_result("Document categories could not be listed.")


@mcp.tool()
def list_documents(
    collection: str | None = None,
    category: str | None = None,
) -> dict[str, Any]:
    """List Markdown document metadata, optionally by collection and category.

    Valid collections are skills, templates, checklists, playbooks, and contexts.
    Content is omitted; use the matching `get_*` tool to load a document.
    """
    try:
        if collection is not None and collection not in COLLECTIONS:
            return error_result(f"Unknown collection: {collection}")
        documents = iter_documents(_settings(), collection, category)
        return {
            "ok": True,
            "count": len(documents),
            "documents": [document.metadata() for document in documents],
        }
    except ValueError as exc:
        return error_result(str(exc))
    except (OSError, UnicodeError):
        return error_result("Documents could not be listed.")


@mcp.tool()
def get_spec_guidance(topic: str | None = None) -> dict[str, Any]:
    """Get Spec Kit guidance, or keyword-search it by a topic such as testing.

    With no topic, returns metadata for all Spec Kit guidance. When one exact
    Markdown filename or repository path is supplied, returns its full content.
    Otherwise returns ranked keyword matches.
    """
    try:
        settings = _settings()
        documents = iter_documents(settings, "skills", "spec-kit")
        if topic is None or not topic.strip():
            return {
                "ok": True,
                "count": len(documents),
                "documents": [document.metadata() for document in documents],
            }

        candidate = topic.strip()
        if candidate.casefold().endswith(".md"):
            relative = normalize_requested_path("skills", candidate)
            if relative.startswith("spec-kit/"):
                return _get("skills", relative)
            return _get("skills", f"spec-kit/{relative}")

        results = keyword_search(documents, candidate, settings.max_results)
        return {
            "ok": True,
            "query": candidate,
            "count": len(results),
            "results": [result.result() for result in results],
        }
    except ValueError as exc:
        return error_result(str(exc))
    except (OSError, UnicodeError):
        return error_result("Spec Kit guidance could not be read.")


def main() -> None:
    """Run the MCP server over standard input/output."""
    mcp.run()


if __name__ == "__main__":
    main()

