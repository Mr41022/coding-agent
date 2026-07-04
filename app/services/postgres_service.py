from __future__ import annotations

import os
from typing import Any


class PostgresService:
    """A thin scaffold for Postgres-backed persistence."""

    def __init__(self, dsn: str | None = None) -> None:
        self.dsn = dsn or os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/ai_agent")

    def ping(self) -> bool:
        return bool(self.dsn)


postgres_service = PostgresService()
