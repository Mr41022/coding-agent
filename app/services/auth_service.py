from __future__ import annotations

from typing import Optional


class AuthService:
    """Simple API key auth scaffold for multi-user readiness."""

    def __init__(self, api_key: Optional[str] = None) -> None:
        self.api_key = api_key

    def is_valid(self, provided_key: Optional[str]) -> bool:
        if not self.api_key:
            return True
        return provided_key == self.api_key


auth_service = AuthService()
