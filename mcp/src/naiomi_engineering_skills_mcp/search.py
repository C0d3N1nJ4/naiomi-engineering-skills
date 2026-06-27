"""Deterministic keyword search for Markdown documents."""

from __future__ import annotations

import re

from .models import Document, SearchResult

TOKEN = re.compile(r"[a-z0-9][a-z0-9.+#-]*", re.IGNORECASE)
HEADING_TEXT = re.compile(r"^#{1,6}\s+(.+)$", re.MULTILINE)


def tokenize(value: str) -> list[str]:
    """Normalize a query into unique lowercase keyword tokens."""
    return list(dict.fromkeys(token.casefold() for token in TOKEN.findall(value)))


def _score(document: Document, terms: list[str]) -> int:
    title = document.title.casefold()
    summary = document.summary.casefold()
    headings = " ".join(HEADING_TEXT.findall(document.content)).casefold()
    body = document.content.casefold()
    score = 0
    for term in terms:
        if term in title:
            score += 12
        if term in summary:
            score += 7
        if term in headings:
            score += 4
        score += min(body.count(term), 5)
    phrase = " ".join(terms)
    if len(terms) > 1 and phrase in body:
        score += 10
    return score


def keyword_search(
    documents: list[Document],
    query: str,
    limit: int = 10,
) -> list[SearchResult]:
    """Rank documents with transparent keyword-frequency weighting."""
    terms = tokenize(query)
    if not terms:
        raise ValueError("Search query must contain at least one keyword.")
    if limit < 1:
        raise ValueError("Search limit must be at least 1.")

    ranked = [
        SearchResult(
            path=document.path,
            title=document.title,
            summary=document.summary,
            category=document.category,
            score=score,
        )
        for document in documents
        if (score := _score(document, terms)) > 0
    ]
    ranked.sort(key=lambda result: (-result.score, result.title.casefold(), result.path))
    return ranked[:limit]

