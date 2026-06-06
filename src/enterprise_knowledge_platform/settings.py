from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]


def _load_local_env(path: Path) -> None:
    if not path.exists():
        return
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key:
            os.environ.setdefault(key, value)


_load_local_env(PROJECT_ROOT / ".env")


def _path_from_env(name: str, default: Path) -> Path:
    raw_value = os.getenv(name)
    if raw_value:
        candidate = Path(raw_value)
        return candidate if candidate.is_absolute() else PROJECT_ROOT / candidate
    return default


def _int_from_env(name: str, default: int) -> int:
    raw_value = os.getenv(name)
    if not raw_value:
        return default
    try:
        return int(raw_value)
    except ValueError as exc:
        raise ValueError(f"{name} must be an integer, got {raw_value!r}") from exc


@dataclass(frozen=True)
class Settings:
    project_root: Path
    document_dir: Path
    persist_directory: Path
    collection_name: str
    chat_model: str
    embedding_model: str
    chunk_size: int
    chunk_overlap: int
    retriever_k: int


def get_settings() -> Settings:
    return Settings(
        project_root=PROJECT_ROOT,
        document_dir=_path_from_env(
            "BANKING_RAG_DOCUMENT_DIR", PROJECT_ROOT / "data" / "banking_knowledge"
        ),
        persist_directory=_path_from_env(
            "CHROMA_PERSIST_DIRECTORY", PROJECT_ROOT / "runtime" / "chroma"
        ),
        collection_name=os.getenv(
            "CHROMA_COLLECTION_NAME", "banking_enterprise_knowledge"
        ),
        chat_model=os.getenv("RAG_CHAT_MODEL", "gpt-4o-mini"),
        embedding_model=os.getenv("RAG_EMBEDDING_MODEL", "text-embedding-3-small"),
        chunk_size=_int_from_env("RAG_CHUNK_SIZE", 1000),
        chunk_overlap=_int_from_env("RAG_CHUNK_OVERLAP", 180),
        retriever_k=_int_from_env("RAG_RETRIEVER_K", 5),
    )
