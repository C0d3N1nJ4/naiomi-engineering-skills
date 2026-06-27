"""Configuration and repository boundaries."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


COLLECTIONS: dict[str, str] = {
    "skills": "skills",
    "templates": "templates",
    "checklists": "checklists",
    "playbooks": "playbooks",
    "contexts": "contexts",
}
REQUIRED_COLLECTIONS = ("skills", "templates", "checklists", "contexts")


def _is_knowledge_base_root(path: Path) -> bool:
    return all((path / collection).is_dir() for collection in REQUIRED_COLLECTIONS)


@dataclass(frozen=True)
class Settings:
    """Resolved server settings."""

    repository_root: Path
    max_results: int = 50

    @classmethod
    def load(cls) -> "Settings":
        configured_root = os.getenv("NAIOMI_SKILLS_ROOT")
        if configured_root:
            root = Path(configured_root).expanduser().resolve()
            if not _is_knowledge_base_root(root):
                raise RuntimeError(
                    "NAIOMI_SKILLS_ROOT must point to a knowledge-base checkout "
                    "containing skills, templates, checklists, and contexts."
                )
        else:
            package_path = Path(__file__).resolve()
            root = next(
                (parent for parent in package_path.parents if _is_knowledge_base_root(parent)),
                None,
            )
            if root is None:
                raise RuntimeError(
                    "Knowledge-base checkout not found. Set NAIOMI_SKILLS_ROOT "
                    "to the repository root."
                )
        return cls(repository_root=root)

    def collection_root(self, collection: str) -> Path:
        """Return a configured collection root without accepting arbitrary paths."""
        relative = COLLECTIONS.get(collection)
        if relative is None:
            raise ValueError(f"Unknown collection: {collection}")
        return (self.repository_root / relative).resolve()
