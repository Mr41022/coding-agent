import unittest

from app.services.vector_service import VectorService


class VectorServiceTests(unittest.TestCase):
    def test_index_and_search_returns_relevant_chunk(self):
        service = VectorService()
        docs = [
            {"path": "app/main.py", "content": "def health():\n    return {'status': 'ok'}"},
            {"path": "app/api/routes.py", "content": "router = APIRouter()\n@router.get('/health')"},
        ]

        service.index_files(docs, repo_name="demo/repo")
        results = service.search("health endpoint", top_k=3)

        self.assertTrue(results)
        self.assertIn("health", results[0]["text"].lower())


if __name__ == "__main__":
    unittest.main()
