from pydantic import BaseModel, Field
from typing import List, Optional


class RepoRequest(BaseModel):
    repo_url: str


class QARequest(BaseModel):
    question: str
    files: List[dict] = Field(default_factory=list)


class QAResponse(BaseModel):
    answer: str


class AgentRequest(BaseModel):
    question: str
    files: List[dict] = Field(default_factory=list)
    repo_name: str = "repo"


class AgentResponse(BaseModel):
    answer: str


class PatchRequest(BaseModel):
    file_path: str
    original: str
    replacement: str


class PatchResponse(BaseModel):
    patch: str


class ValidationRequest(BaseModel):
    code: str


class ValidationResponse(BaseModel):
    issues: List[str] = Field(default_factory=list)


class CorrectionRequest(BaseModel):
    file_path: str
    original: str
    replacement: str


class CorrectionResponse(BaseModel):
    success: bool
    file_path: str
    issues: List[str] = Field(default_factory=list)


class RetrievalRequest(BaseModel):
    query: str
    files: List[dict] = Field(default_factory=list)
    repo_name: str = "repo"


class RetrievalResponse(BaseModel):
    results: List[dict] = Field(default_factory=list)


class RepoRecord(BaseModel):
    repo_name: str
    files_indexed: int
    skipped_files: List[str] = Field(default_factory=list)


class JobRecord(BaseModel):
    job_id: str
    status: str
    repo_name: str


class FileInfo(BaseModel):
    path: str
    content: str
    size: int
    language: Optional[str] = None


class RepoIngestResponse(BaseModel):
    repo_name: str
    total_files: int
    files_indexed: int
    skipped_files: List[str] = Field(default_factory=list)