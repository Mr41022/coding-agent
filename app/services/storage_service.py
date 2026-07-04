from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List


class StorageService:
    """Simple JSON-based persistence for repos and jobs to keep the app functional locally."""

    def __init__(self, base_dir: str | None = None) -> None:
        self.base_dir = Path(base_dir or "data")
        self.base_dir.mkdir(exist_ok=True)
        self.repos_path = self.base_dir / "repos.json"
        self.jobs_path = self.base_dir / "jobs.json"
        self._repos: List[Dict[str, Any]] = self._load_json(self.repos_path)
        self._jobs: List[Dict[str, Any]] = self._load_json(self.jobs_path)

    def _load_json(self, path: Path) -> List[Dict[str, Any]]:
        if not path.exists():
            return []
        try:
            with path.open("r", encoding="utf-8") as handle:
                data = json.load(handle)
                return data if isinstance(data, list) else []
        except Exception:
            return []

    def _save_json(self, path: Path, data: List[Dict[str, Any]]) -> None:
        with path.open("w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2)

    def save_repo(self, repo: Dict[str, Any]) -> Dict[str, Any]:
        existing = [item for item in self._repos if item.get("repo_name") == repo.get("repo_name")]
        if existing:
            self._repos = [item for item in self._repos if item.get("repo_name") != repo.get("repo_name")]
        self._repos.append(repo)
        self._save_json(self.repos_path, self._repos)
        return repo

    def list_repos(self) -> List[Dict[str, Any]]:
        return list(self._repos)

    def save_job(self, job: Dict[str, Any]) -> Dict[str, Any]:
        self._jobs.append(job)
        self._save_json(self.jobs_path, self._jobs)
        return job

    def list_jobs(self) -> List[Dict[str, Any]]:
        return list(self._jobs)


storage_service = StorageService()
