from fastapi import APIRouter, HTTPException
from app.models.schemas import RepoRequest, RepoIngestResponse
from app.services.github_service import github_service

router = APIRouter()


@router.get("/health")
def health_check():
    return {"status": "ok", "service": "ai-coding-agent"}


@router.post("/upload-repo", response_model=RepoIngestResponse)
def upload_repo(payload: RepoRequest):
    """
    Fetches a public GitHub repo's source files.
    Actual embedding/storage happens in Step 3 — for now this just
    proves ingestion works end-to-end.
    """
    try:
        repo_name, files, skipped = github_service.fetch_repo_files(payload.repo_url)
    except (ValueError, RuntimeError) as e:
        raise HTTPException(status_code=400, detail=str(e))

    return RepoIngestResponse(
        repo_name=repo_name,
        total_files=len(files) + len(skipped),
        files_indexed=len(files),
        skipped_files=skipped,
    )