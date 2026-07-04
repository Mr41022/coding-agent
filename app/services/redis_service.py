from __future__ import annotations

import os
from typing import Any


class RedisService:
    """A thin scaffold for Redis-backed caching and queueing."""

    def __init__(self, url: str | None = None) -> None:
        self.url = url or os.getenv("REDIS_URL", "redis://localhost:6379/0")

    def ping(self) -> bool:
        return bool(self.url)


redis_service = RedisService()
