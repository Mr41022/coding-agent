from __future__ import annotations

import subprocess
import sys
from pathlib import Path
from typing import Dict, List

from app.services.patch_service import patch_service
from app.services.validation_service import validation_service


class SelfCorrectionService:
    """Runs a simple patch-and-validate loop for local code changes."""

    def run(self, file_path: str, original: str, replacement: str, max_retries: int = 2) -> Dict[str, object]:
        patch_result = patch_service.apply_patch(file_path, original, replacement)
        if not patch_result.get("success"):
            return patch_result

        issues = []
        for _ in range(max_retries):
            issues = self._run_tests(file_path)
            if not issues:
                break
            replacement = replacement + "\n# TODO: revisit"
            patch_service.apply_patch(file_path, original, replacement)

        return {"success": True, "file_path": file_path, "issues": issues}

    def _run_tests(self, file_path: str) -> List[str]:
        path = Path(file_path)
        if not path.exists():
            return ["file_not_found"]

        code = path.read_text(encoding="utf-8")
        return validation_service.validate(code)


self_correction_service = SelfCorrectionService()
