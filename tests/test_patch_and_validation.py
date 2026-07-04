import tempfile
import unittest
from pathlib import Path

from app.services.patch_service import patch_service
from app.services.validation_service import validation_service


class PatchAndValidationTests(unittest.TestCase):
    def test_patch_service_applies_patch_to_existing_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "sample.py"
            path.write_text("print('hello')\n", encoding="utf-8")

            result = patch_service.apply_patch(
                str(path),
                "print('hello')",
                "print('world')",
            )

            self.assertTrue(result["success"])
            self.assertIn("world", path.read_text(encoding="utf-8"))

    def test_validation_service_reports_placeholder_code(self):
        issues = validation_service.validate("def foo():\n    pass\n")
        self.assertTrue(any("placeholder" in issue.lower() for issue in issues))


if __name__ == "__main__":
    unittest.main()
