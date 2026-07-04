try:
    from github import Github, GithubException  # type: ignore
except ModuleNotFoundError:  # pragma: no cover - fallback for missing dependency
    Github = None  # type: ignore[assignment]
    GithubException = Exception  # type: ignore[assignment]

from app.core.config import settings
from app.models.schemas import FileInfo


# Only index useful source-code files
ALLOWED_EXTENSIONS = {
    ".py", ".js", ".ts", ".tsx", ".jsx", ".java", ".go", ".rs",
    ".cpp", ".c", ".h", ".md", ".yaml", ".yml", ".json", ".sql",
}

# Prevent huge files from slowing ingestion
MAX_FILE_SIZE_BYTES = 200_000


class GitHubService:
    def __init__(self):
        if Github is None:
            self.client = None
            return

        self.client = (
            Github(settings.github_token)
            if settings.github_token
            else Github()
        )

    def _parse_repo_url(self, repo_url: str) -> str:
        """
        Converts:
        https://github.com/owner/repo
        → owner/repo
        """
        cleaned = repo_url.rstrip("/")
        cleaned = cleaned.replace("https://github.com/", "")
        cleaned = cleaned.replace("http://github.com/", "")
        parts = cleaned.split("/")

        if len(parts) < 2:
            raise ValueError(f"Invalid GitHub repository URL: {repo_url}")

        return f"{parts[0]}/{parts[1]}"

    def _should_index_file(self, path: str) -> bool:
        ext = "." + path.split(".")[-1] if "." in path else ""
        basename = path.split("/")[-1]
        return ext in ALLOWED_EXTENSIONS or basename == "README"

    def fetch_repo_files(self, repo_url: str):
        """
        Returns:
            repo_name: str
            files: List[FileInfo]
            skipped: List[str]
        """
        if self.client is None:
            raise RuntimeError("PyGithub is not installed. Install dependencies to enable GitHub ingestion.")

        repo_name = self._parse_repo_url(repo_url)

        try:
            repo = self.client.get_repo(repo_name)
        except GithubException as e:
            raise RuntimeError(f"GitHub API error: {e}")

        files = []
        skipped = []

        # Start with root directory
        root_contents = repo.get_contents("")
        if isinstance(root_contents, list):
            stack = list(root_contents)
        else:
            stack = [root_contents]

        while stack:
            item = stack.pop()
            if not item:
                continue

            if item.type == "dir":
                contents = repo.get_contents(item.path)
                if isinstance(contents, list):
                    stack.extend(contents)
                else:
                    stack.append(contents)
                continue

            # Check extension
            if not self._should_index_file(item.path):
                continue

            ext = "." + item.path.split(".")[-1] if "." in item.path else ""

            # Skip large files
            if item.size > MAX_FILE_SIZE_BYTES:
                skipped.append(item.path)
                continue

            # Decode file content safely
            try:
                content = item.decoded_content.decode("utf-8", errors="ignore")
            except Exception:
                skipped.append(item.path)
                continue

            files.append(
                FileInfo(
                    path=item.path,
                    content=content,
                    size=item.size,
                    language=ext.replace(".", "")
                )
            )

        return repo_name, files, skipped


# Singleton instance used by API routes
github_service = GitHubService()