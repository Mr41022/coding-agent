from __future__ import annotations

from pathlib import Path
from typing import Dict, List


class PatchService:
    """Generates simple patch suggestions and applies safe text replacements."""

    def suggest_patch(self, file_path: str, original: str, replacement: str) -> str:
        if not original:
            return f"No patch generated for {file_path}."
        return f"--- {file_path}\n+++ {file_path}\n@@\n-{original}\n+{replacement}"

    def apply_patch(self, file_path: str, original: str, replacement: str) -> Dict[str, object]:
        path = Path(file_path)
        if not path.exists():
            return {"success": False, "error": "file_not_found"}

        current_text = path.read_text(encoding="utf-8")
        if original not in current_text:
            return {"success": False, "error": "pattern_not_found"}

        updated_text = current_text.replace(original, replacement, 1)
        path.write_text(updated_text, encoding="utf-8")
        return {"success": True, "file_path": file_path}


patch_service = PatchService()
