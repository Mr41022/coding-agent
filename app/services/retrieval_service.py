from __future__ import annotations

from typing import Any, Dict, List

from app.services.vector_service import vector_service


class RetrievalService:
    """Retrieval layer for retrieving relevant chunks for a query."""

    def __init__(self) -> None:
        self.vector_service = vector_service

    def retrieve(self, query: str, files: List[Dict[str, Any]], repo_name: str = "repo") -> List[Dict[str, Any]]:
        self.vector_service.index_files(files, repo_name=repo_name)
        return self.vector_service.search(query, top_k=5)


retrieval_service = RetrievalService()
