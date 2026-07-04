from __future__ import annotations

from typing import Any, Dict, List

from app.services.vector_service import vector_service


class AgentService:
    """A lightweight agent-style orchestrator for repository Q&A and patch suggestions."""

    def __init__(self) -> None:
        self.vector_service = vector_service

    def answer_question(self, question: str, files: List[Dict[str, Any]], repo_name: str = "repo") -> str:
        self.vector_service.index_files(files, repo_name=repo_name)
        results = self.vector_service.search(question, top_k=3)

        if not results:
            return "I could not find enough repository context to answer that question."

        context = "\n\n".join(item["text"] for item in results)
        return f"Using repository context, I found these relevant snippets:\n\n{context}\n\nAnswer: {question}"


agent_service = AgentService()
