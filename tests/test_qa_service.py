import unittest

from app.services.qa_service import RepoQAService


class RepoQAServiceTests(unittest.TestCase):
    def test_builds_answer_from_relevant_files(self):
        service = RepoQAService()
        files = [
            {
                "path": "app/main.py",
                "content": "def health():\n    return {'status': 'ok'}",
            },
            {
                "path": "app/api/routes.py",
                "content": "router = APIRouter()\n@router.get('/health')",
            },
        ]

        answer = service.build_answer_from_files(
            files,
            "What does the health endpoint do?",
        )

        self.assertIn("health", answer.lower())
        self.assertIn("status", answer.lower())


if __name__ == "__main__":
    unittest.main()
