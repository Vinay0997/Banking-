from __future__ import annotations

from dataclasses import asdict
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from enterprise_knowledge_platform.agentic_workflow import AgenticBankingWorkflow
from enterprise_knowledge_platform.rag_chain import BankingRAGService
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


@app.get("/", include_in_schema=False)
def web_app() -> FileResponse:
    return FileResponse(WEB_DIR / "index.html")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/ingest")
def ingest() -> dict[str, int | str]:
    return ingest_knowledge_base()


@app.post("/ask")
def ask(request: AskRequest) -> dict[str, object]:
    return asdict(BankingRAGService().ask(request.question))


@app.post("/workflow")
def workflow(request: AskRequest) -> dict[str, object]:
    return asdict(AgenticBankingWorkflow().run(request.question))
