from __future__ import annotations

from typing import List


class ValidationService:
    """Checks simple code quality heuristics and syntax-adjacent issues."""

    def validate(self, code: str) -> List[str]:
        issues: List[str] = []
        if "TODO" in code.upper():
            issues.append("Contains TODO marker")
        if "pass" in code.lower() and "raise" not in code.lower():
            issues.append("Contains placeholder pass statement")
        if code.count("def ") > 0 and "return" not in code:
            issues.append("Function body may be missing a return")
        return issues


validation_service = ValidationService()
