from __future__ import annotations

import os
from typing import Any, Dict, List

import requests


class LLMService:
    """A lightweight LLM wrapper that uses OpenAI-compatible APIs when configured."""

    def __init__(self, api_key: str | None = None) -> None:
        self.api_key = api_key or os.getenv("OPENAI_API_KEY") or os.getenv("ANTHROPIC_API_KEY")
        self.base_url = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")

    def generate(self, prompt: str, context: List[Dict[str, Any]] | None = None) -> str:
        context_text = "\n\n".join(item.get("text", "") for item in context or [])

        if not self.api_key:
            return (
                "LLM not configured. Add OPENAI_API_KEY or ANTHROPIC_API_KEY to enable full agent responses. "
                f"Context summary: {context_text[:500]}"
            )

        try:
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
                    "messages": [
                        {"role": "system", "content": "You are a helpful coding assistant."},
                        {"role": "user", "content": f"Prompt: {prompt}\n\nContext:\n{context_text[:4000]}"},
                    ],
                    "temperature": 0.2,
                },
                timeout=30,
            )
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]
        except Exception as exc:
            return f"LLM request failed: {exc}" 


llm_service = LLMService()
