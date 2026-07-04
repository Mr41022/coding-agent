from typing import Any, Dict, List

from fastapi import APIRouter, HTTPException
from app.models.schemas import (
    AgentRequest,
    AgentResponse,
    CorrectionRequest,
    CorrectionResponse,
    PatchRequest,
    PatchResponse,
    QARequest,
    QAResponse,
    RepoIngestResponse,
    RepoRequest,
    RetrievalRequest,
    ValidationRequest,
    ValidationResponse,
)
from app.services.agent_service import agent_service
from app.services.github_service import github_service
from app.services.llm_service import llm_service
from app.services.patch_service import patch_service
from app.services.qa_service import qa_service
from app.services.retrieval_service import retrieval_service
from app.services.self_correction_service import self_correction_service
from app.services.storage_service import storage_service
from app.services.validation_service import validation_service


router = APIRouter()


@router.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "ai-coding-agent"
    }


@router.post("/upload-repo", response_model=RepoIngestResponse)
def upload_repo(payload: RepoRequest):
    """
    Fetch GitHub repo files and return indexed result.
    """

    try:
        repo_name, files, skipped = github_service.fetch_repo_files(
            payload.repo_url
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

    record = storage_service.save_repo(
        {
            "repo_name": repo_name,
            "files_indexed": len(files),
            "skipped_files": skipped,
        }
    )

    storage_service.save_job(
        {
            "job_id": f"job-{repo_name.replace('/', '-')}",
            "status": "completed",
            "repo_name": repo_name,
        }
    )

    return RepoIngestResponse(
        repo_name=repo_name,
        total_files=len(files) + len(skipped),
        files_indexed=len(files),
        skipped_files=skipped,
    )


@router.post("/ask", response_model=QAResponse)
def ask_question(payload: QARequest):
    """Answer a question using the most relevant ingested repository files."""
    if not payload.files:
        raise HTTPException(status_code=400, detail="No file context provided")

    answer = qa_service.build_answer_from_files(payload.files, payload.question)
    return QAResponse(answer=answer)


@router.post("/agent", response_model=AgentResponse)
def run_agent(payload: AgentRequest):
    answer = agent_service.answer_question(
        payload.question,
        payload.files,
        repo_name=payload.repo_name,
    )
    return AgentResponse(answer=answer)


@router.post("/patch", response_model=PatchResponse)
def suggest_patch(payload: PatchRequest):
    applied = patch_service.apply_patch(payload.file_path, payload.original, payload.replacement)
    patch = patch_service.suggest_patch(payload.file_path, payload.original, payload.replacement)
    if applied.get("success"):
        patch = patch + "\n\nApplied: yes"
    else:
        patch = patch + f"\n\nApplied: no ({applied.get('error')})"
    return PatchResponse(patch=patch)


@router.post("/validate", response_model=ValidationResponse)
def validate_code(payload: ValidationRequest):
    issues = validation_service.validate(payload.code)
    return ValidationResponse(issues=issues)


@router.post("/retrieve")
def retrieve_context(payload: RetrievalRequest):
    results = retrieval_service.retrieve(payload.query, payload.files, repo_name=payload.repo_name)
    return {"results": results}


@router.post("/correct", response_model=CorrectionResponse)
def correct_code(payload: CorrectionRequest):
    result = self_correction_service.run(payload.file_path, payload.original, payload.replacement)
    return CorrectionResponse(**result)


@router.post("/chat", response_model=AgentResponse)
def chat(payload: AgentRequest):
    prompt = f"You are a coding assistant. Answer: {payload.question}"
    context = retrieval_service.retrieve(payload.question, payload.files, repo_name=payload.repo_name)
    llm_reply = llm_service.generate(prompt, context)
    return AgentResponse(answer=llm_reply)


@router.get("/repos")
def list_repos():
    return {"repos": storage_service.list_repos()}


@router.get("/jobs")
def list_jobs():
    return {"jobs": storage_service.list_jobs()}