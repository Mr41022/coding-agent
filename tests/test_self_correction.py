import tempfile
import unittest
from pathlib import Path

from app.services.self_correction_service import self_correction_service


class SelfCorrectionTests(unittest.TestCase):
    def test_self_correction_service_handles_missing_file(self):
        result = self_correction_service.run("does-not-exist.py", "old", "new")
        self.assertFalse(result["success"])


if __name__ == "__main__":
    unittest.main()
