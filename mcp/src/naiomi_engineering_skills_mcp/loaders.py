"""Safe pathlib-based Markdown discovery and loading."""

from __future__ import annotations

import re
from pathlib import Path, PurePosixPath

from .config import COLLECTIONS, Settings
from .models import Document

HEADING = re.compile(r"^#\s+(.+?)\s*$", re.MULTILINE)
MARKDOWN_HEADING = re.compile(r"^#{1,6}\s+.+$", re.MULTILINE)
WHITESPACE = re.compile(r"\s+")


class DocumentNotFoundError(LookupError):
    """Raised when a requested public document cannot be found."""


class UnsafePathError(ValueError):
    """Raised when a requested path crosses a collection boundary."""


def extract_title(content: str, fallback: str) -> str:
    """Extract the first level-one Markdown heading."""
    match = HEADING.search(content)
    return match.group(1).strip() if match else fallback.replace("-", " ").title()


def extract_summary(content: str, limit: int = 240) -> str:
    """Extract the first prose paragraph after Markdown headings."""
    paragraphs = re.split(r"\n\s*\n", content)
    for paragraph in paragraphs:
        candidate = MARKDOWN_HEADING.sub("", paragraph).strip()
        if not candidate or candidate.startswith(("```", "|", "-", "*", ">")):
            continue
        candidate = WHITESPACE.sub(" ", candidate)
        return candidate if len(candidate) <= limit else candidate[: limit - 1].rstrip() + "…"
    return ""


def _safe_markdown_path(root: Path, requested_path: str) -> Path:
    normalized = requested_path.replace("\\", "/").strip()
    relative = PurePosixPath(normalized)
    if not normalized or relative.is_absolute() or ".." in relative.parts:
        raise UnsafePathError("Document path must be a safe relative path.")
    if relative.suffix.lower() != ".md":
        raise UnsafePathError("Only Markdown (.md) documents are available.")

    candidate = (root / Path(*relative.parts)).resolve()
    try:
        candidate.relative_to(root)
    except ValueError as exc:
        raise UnsafePathError("Document path is outside the requested collection.") from exc
    return candidate


def load_document(settings: Settings, collection: str, path: str) -> Document:
    """Load one Markdown document from an allowlisted collection."""
    root = settings.collection_root(collection)
    candidate = _safe_markdown_path(root, path)
    if not candidate.is_file():
        raise DocumentNotFoundError(f"Markdown document not found in {collection}: {path}")
    content = candidate.read_text(encoding="utf-8")
    relative = candidate.relative_to(root).as_posix()
    repository_path = candidate.relative_to(settings.repository_root).as_posix()
    category = relative.split("/", 1)[0] if "/" in relative else collection
    return Document(
        path=repository_path,
        collection=collection,
        category=category,
        title=extract_title(content, candidate.stem),
        summary=extract_summary(content),
        content=content,
    )


def iter_documents(
    settings: Settings,
    collection: str | None = None,
    category: str | None = None,
) -> list[Document]:
    """Discover Markdown documents in deterministic path order."""
    selected = [collection] if collection else list(COLLECTIONS)
    documents: list[Document] = []
    for collection_name in selected:
        root = settings.collection_root(collection_name)
        if not root.is_dir():
            continue
        for path in sorted(root.rglob("*.md")):
            if not path.is_file():
                continue
            relative = path.relative_to(root).as_posix()
            document = load_document(settings, collection_name, relative)
            if category and document.category.casefold() != category.casefold():
                continue
            documents.append(document)
    return documents


def normalize_requested_path(collection: str, path: str) -> str:
    """Allow either collection-relative or repository-relative public paths."""
    normalized = path.replace("\\", "/").strip().removeprefix("./")
    prefix = f"{COLLECTIONS[collection]}/"
    return normalized[len(prefix) :] if normalized.startswith(prefix) else normalized
