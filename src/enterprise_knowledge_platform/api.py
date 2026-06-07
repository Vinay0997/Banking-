from __future__ import annotations

import re
from dataclasses import asdict
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from enterprise_knowledge_platform.agentic_workflow import AgenticBankingWorkflow
from enterprise_knowledge_platform.rag_chain import BankingRAGService
from enterprise_knowledge_platform.settings import get_settings
from enterprise_knowledge_platform.vectorstore import ingest_knowledge_base


WEB_DIR = Path(__file__).resolve().parent / "web"

app = FastAPI(
    title="Enterprise Knowledge Intelligence API",
    description="Banking RAG and agentic automation API powered by LangChain and ChromaDB.",
    version="0.1.0",
)
app.mount("/assets", StaticFiles(directory=WEB_DIR), name="assets")


class AskRequest(BaseModel):
    question: str = Field(..., min_length=3)


def _safe_error_detail(error: Exception) -> str:
    detail = f"{type(error).__name__}: {error}"
    detail = re.sub(r"(AIza[0-9A-Za-z_-]{10,})", "[REDACTED_GOOGLE_API_KEY]", detail)
    detail = re.sub(r"(sk-[0-9A-Za-z_-]{10,})", "[REDACTED_OPENAI_API_KEY]", detail)
    detail = re.sub(r"(sk-proj-[0-9A-Za-z_-]{10,})", "[REDACTED_OPENAI_API_KEY]", detail)
    return detail


def _raise_api_error(error: Exception) -> None:
    raise HTTPException(status_code=500, detail=_safe_error_detail(error)) from error


@app.get("/", include_in_schema=False)
def web_app() -> FileResponse:
    return FileResponse(WEB_DIR / "index.html")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/config")
def config() -> dict[str, str | int]:
    settings = get_settings()
    return {
        "provider": settings.provider,
        "chat_model": settings.chat_model,
        "embedding_model": settings.embedding_model,
        "collection_name": settings.collection_name,
        "retriever_k": settings.retriever_k,
    }


@app.post("/ingest")
def ingest() -> dict[str, int | str]:
    try:
        return ingest_knowledge_base()
    except Exception as error:
        _raise_api_error(error)


@app.post("/ask")
def ask(request: AskRequest) -> dict[str, object]:
    try:
        return asdict(BankingRAGService().ask(request.question))
    except Exception as error:
        _raise_api_error(error)


@app.post("/workflow")
def workflow(request: AskRequest) -> dict[str, object]:
    try:
        return asdict(AgenticBankingWorkflow().run(request.question))
    except Exception as error:
        _raise_api_error(error)
