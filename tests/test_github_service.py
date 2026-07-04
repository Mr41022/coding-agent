import unittest

from app.services.github_service import GitHubService


class GitHubServiceTests(unittest.TestCase):
    def test_parse_repo_url(self):
        service = GitHubService()
        self.assertEqual(
            service._parse_repo_url("https://github.com/owner/repo"),
            "owner/repo",
        )

    def test_allows_readme_without_extension(self):
        service = GitHubService()
        self.assertTrue(service._should_index_file("README"))


if __name__ == "__main__":
    unittest.main()
