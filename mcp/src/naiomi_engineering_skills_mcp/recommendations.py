"""Explainable task-first skill discovery using canonical Markdown metadata."""

from __future__ import annotations

import math
import posixpath
import re
from collections import Counter
from typing import Any

from .config import Settings
from .loaders import iter_documents, load_document, normalize_requested_path
from .models import Document
from .packs import select_skill_pack

STRATEGY = "metadata-weighted-keyword-v2"
TOKEN = re.compile(r"[a-z0-9]+")
SECTION = re.compile(r"^## (.+?)\s*$")
FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})(.*)$")
LINK = re.compile(r"\]\(([^)\s]+)\)")
STOP_WORDS = set("""
a an and are as at be been being but by can could do does for from had has have
how i if in into is it its me my of on or our please should so than that the
their them then there these they this those to use using was we were what when
where which who will with would you your want need help create implement build
add make write review improve project skill skills guide guidance guideline guidelines
""".split())
ALIASES = {
    "authenticate": "authentication",
    "authenticating": "authentication",
    "authorize": "authorization",
    "authorise": "authorization",
    "authorisation": "authorization",
    "idempotent": "idempotency",
    "testing": "test",
    "tested": "test",
    "validating": "validation",
    "validate": "validation",
    "validated": "validation",
    "logging": "log",
    "webmvctest": "mvc",
}
FIELD_WEIGHTS = {"title": 9, "when_to_use": 6, "purpose": 5, "implementation": 1}


def _terms(text: str) -> set[str]:
    """Normalize whole words, common inflections and explicit domain aliases."""
    result: set[str] = set()
    normalized = text.casefold()
    normalized = re.sub(r"\boauth[\s-]*2(?:\.0)?\b", "oauth2", normalized)
    normalized = re.sub(r"\bopenid[\s-]+connect\b", "oidc", normalized)
    for token in TOKEN.findall(normalized):
        if token in STOP_WORDS:
            continue
        if token.endswith("ies") and len(token) > 4:
            token = token[:-3] + "y"
        elif token.endswith("s") and len(token) > 3 and not token.endswith(("ss", "us", "is")):
            token = token[:-1]
        token = ALIASES.get(token, token)
        if token not in STOP_WORDS:
            result.add(token)
    return result


def _sections(markdown: str) -> dict[str, str]:
    """Extract level-two sections without treating fenced examples as headings."""
    sections: dict[str, list[str]] = {}
    active: str | None = None
    fence: str | None = None
    for line in markdown.splitlines():
        marker = FENCE.match(line)
        if fence is not None:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
            continue
        if marker:
            fence = marker[1]
            continue
        heading = SECTION.match(line)
        if heading:
            active = heading[1]
            sections.setdefault(active, [])
        elif active is not None:
            sections[active].append(line)
    return {key: "\n".join(lines).strip() for key, lines in sections.items()}


def _context_links(context: Document | None) -> set[str]:
    """Only explicit canonical skill references can boost a task match."""
    if context is None:
        return set()
    section = _sections(context.content).get("Useful Skills To Consult", "")
    linked: set[str] = set()
    for target in LINK.findall(section):
        if not target.startswith("../skills/"):
            continue
        path = posixpath.normpath(posixpath.join(posixpath.dirname(context.path), target.split("#", 1)[0]))
        if path.startswith("skills/") and path.endswith(".md"):
            linked.add(path)
    return linked


def _metadata(document: Document) -> tuple[dict[str, set[str]], dict[str, str]]:
    sections = _sections(document.content)
    implementation = "\n".join(sections.get(name, "") for name in (
        "Core Principles", "Recommended Practices", "Example Implementation Guidance",
        "Testing Advice", "Review Checklist",
    ))
    fields = {
        "title": _terms(document.title),
        "purpose": _terms(sections.get("Purpose", document.summary)),
        "when_to_use": _terms(sections.get("When To Use This", "")),
        "implementation": _terms(implementation),
    }
    return fields, sections


def recommend(
    documents: list[Document],
    task: str,
    *,
    context: Document | None = None,
    limit: int = 5,
) -> list[dict[str, Any]]:
    """Rank task-relevant skills and explain matches without external services."""
    if not task.strip() or len(task) > 4000:
        raise ValueError("Task must contain 1–4000 characters.")
    terms = _terms(task)
    if not terms:
        raise ValueError("Task must contain at least one meaningful keyword.")
    if limit < 1:
        raise ValueError("Recommendation limit must be at least 1.")

    metadata = [
        (document, *_metadata(document)) for document in documents
        if document.collection == "skills" and document.path != "skills/README.md"
    ]
    frequencies: Counter[str] = Counter()
    for _, fields, _ in metadata:
        frequencies.update(set().union(*fields.values()))
    linked = _context_links(context)
    ranked: list[dict[str, Any]] = []
    has_task_anchor = False

    for document, fields, sections in metadata:
        matches = {field: sorted(terms & tokens) for field, tokens in fields.items()}
        matched_terms = set().union(*(set(values) for values in matches.values()))
        if not matched_terms:
            continue
        # A multi-word request needs corroborating evidence in at least one
        # candidate, or an explicit title match. A lone ambiguous metadata
        # term (e.g. hydration) is insufficient to establish task relevance.
        if matches["title"] or len(matched_terms) >= 2 or len(terms) == 1:
            has_task_anchor = True
        # Count each task term once, using its strongest field. Rare terms carry
        # more weight; long documents cannot win by repeating a keyword.
        task_score = sum(
            max(FIELD_WEIGHTS[field] for field, values in matches.items() if term in values)
            * (1 + math.log((len(metadata) + 1) / (frequencies[term] + 1)))
            for term in sorted(matched_terms)
        )
        context_linked = document.path in linked
        context_boost = task_score * 0.15 if context_linked else 0.0
        ranked.append({
            **document.metadata(),
            "id": document.path.removeprefix("skills/").removesuffix(".md"),
            "score": round(task_score + context_boost, 4),
            "task_score": round(task_score, 4),
            "context_boost": round(context_boost, 4),
            "matched_terms": {key: values for key, values in matches.items() if values},
            "context_linked": context_linked,
            "when_to_use": sections.get("When To Use This", ""),
            "when_not_to_use": sections.get("When Not To Use This", ""),
        })

    if not has_task_anchor:
        return []
    ranked.sort(key=lambda result: (-result["score"], result["path"]))
    return ranked[:limit]


def recommend_for_task(
    settings: Settings,
    task: str,
    *,
    context_path: str | None = None,
    pack_id: str | None = None,
    limit: int = 5,
) -> dict[str, Any]:
    """Apply the same context and pack scope for MCP and offline evaluations."""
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
        "strategy": STRATEGY,
        "context_path": context.path if context else None,
        "pack_id": pack_id,
        "count": len(results),
        "results": results,
    }
