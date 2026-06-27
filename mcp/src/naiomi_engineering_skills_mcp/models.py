"""Structured values returned by loaders, search, and MCP tools."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class Document:
    """A loaded Markdown document."""

    path: str
    collection: str
    category: str
    title: str
    summary: str
    content: str

    def metadata(self) -> dict[str, str]:
        return {
            "path": self.path,
            "collection": self.collection,
            "category": self.category,
            "title": self.title,
            "summary": self.summary,
        }

    def result(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class SearchResult:
    """A ranked keyword-search result."""

    path: str
    title: str
    summary: str
    category: str
    score: int

    def result(self) -> dict[str, str | int]:
        return asdict(self)


def error_result(message: str) -> dict[str, str | bool]:
    """Return a predictable, non-sensitive tool error."""
    return {"ok": False, "error": message}

