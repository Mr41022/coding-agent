from __future__ import annotations

import hashlib
import re
from typing import Any, Dict, List, Tuple


class VectorService:
    """A lightweight in-memory vector-like retrieval service for local development."""

    def __init__(self) -> None:
        self._chunks: List[Dict[str, Any]] = []

    def _chunk_text(self, text: str, chunk_size: int = 300) -> List[str]:
        cleaned = re.sub(r"\s+", " ", text).strip()
        if not cleaned:
            return []
        return [cleaned[i : i + chunk_size] for i in range(0, len(cleaned), chunk_size)]

    def index_files(self, files: List[Dict[str, Any]], repo_name: str) -> None:
        for file_info in files:
            content = str(file_info.get("content", ""))
            path = str(file_info.get("path", "unknown"))
            for chunk in self._chunk_text(content):
                self._chunks.append(
                    {
                        "id": hashlib.sha256(f"{repo_name}:{path}:{chunk}".encode("utf-8")).hexdigest(),
                        "repo_name": repo_name,
                        "path": path,
                        "text": chunk,
                    }
                )

    def search(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        if not query:
            return []
        terms = set(re.findall(r"[a-zA-Z0-9_]+", query.lower()))
        scored: List[Tuple[float, Dict[str, Any]]] = []

        for chunk in self._chunks:
            text = chunk["text"].lower()
            score = sum(1 for term in terms if term and term in text)
            if score:
                scored.append((score, chunk))

        scored.sort(key=lambda item: item[0], reverse=True)
        return [chunk for _, chunk in scored[:top_k]]


vector_service = VectorService()
