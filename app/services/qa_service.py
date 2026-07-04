from __future__ import annotations

from typing import Any, Dict, List
import re


class RepoQAService:
    """Simple repository Q&A service for local code understanding."""

    def __init__(self) -> None:
        self._name = "repo-qa-service"

    def _rank_relevant_files(self, files: List[Dict[str, Any]], question: str) -> List[Dict[str, Any]]:
        question_terms = set(re.findall(r"[a-zA-Z0-9_]+", question.lower()))
        scored: List[tuple[float, Dict[str, Any]]] = []

        for file_info in files:
            content = str(file_info.get("content", "")).lower()
            path = str(file_info.get("path", "")).lower()
            score = 0.0

            for term in question_terms:
                if not term:
                    continue
                if term in content:
                    score += 1.5
                if term in path:
                    score += 1.0

            if score > 0:
                scored.append((score, file_info))

        scored.sort(key=lambda item: item[0], reverse=True)
        return [file_info for _, file_info in scored[:5]]

    def build_answer_from_files(self, files: List[Dict[str, Any]], question: str) -> str:
        relevant_files = self._rank_relevant_files(files, question)

        if not relevant_files:
            return "I could not find relevant repository context for that question."

        snippets: List[str] = []
        for file_info in relevant_files:
            path = str(file_info.get("path", "unknown"))
            content = str(file_info.get("content", ""))
            snippet = content.strip().splitlines()[:8]
            snippets.append(f"File: {path}\n" + "\n".join(snippet))

        combined = "\n\n".join(snippets)
        return (
            f"Based on the repository context, here is a concise summary:\n\n{combined}\n\n"
            f"In short, the relevant code appears to address the question about: {question}"
        )


qa_service = RepoQAService()
