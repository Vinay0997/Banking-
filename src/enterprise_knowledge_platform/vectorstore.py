from __future__ import annotations

from pathlib import Path
from uuid import NAMESPACE_URL, uuid5

from langchain_chroma import Chroma
from langchain_core.documents import Document

from enterprise_knowledge_platform.document_loader import load_documents, split_documents
from enterprise_knowledge_platform.settings import Settings, get_settings


def build_embeddings(settings: Settings | None = None):
    settings = settings or get_settings()
    if settings.provider == "gemini":
        from langchain_google_genai import GoogleGenerativeAIEmbeddings

        return GoogleGenerativeAIEmbeddings(model=settings.embedding_model)

    from langchain_openai import OpenAIEmbeddings

    return OpenAIEmbeddings(model=settings.embedding_model)


def get_vector_store(settings: Settings | None = None) -> Chroma:
    settings = settings or get_settings()
    settings.persist_directory.mkdir(parents=True, exist_ok=True)
    return Chroma(
        collection_name=settings.collection_name,
        embedding_function=build_embeddings(settings),
        persist_directory=str(settings.persist_directory),
    )


def _stable_chunk_id(document: Document, fallback_index: int) -> str:
    source = document.metadata.get("source", "unknown-source")
    chunk_index = document.metadata.get("chunk_index", fallback_index)
    page = document.metadata.get("page", "")
    fingerprint = f"{source}:{page}:{chunk_index}:{document.page_content[:120]}"
    return str(uuid5(NAMESPACE_URL, fingerprint))


def ingest_knowledge_base(settings: Settings | None = None) -> dict[str, int | str]:
    settings = settings or get_settings()
    raw_documents = load_documents(settings.document_dir)
    chunks = split_documents(
        raw_documents,
        chunk_size=settings.chunk_size,
        chunk_overlap=settings.chunk_overlap,
    )
    vector_store = get_vector_store(settings)
    ids = [_stable_chunk_id(doc, index) for index, doc in enumerate(chunks)]
    if chunks:
        vector_store.add_documents(chunks, ids=ids)

    return {
        "source_documents": len(raw_documents),
        "chunks_indexed": len(chunks),
        "provider": settings.provider,
        "embedding_model": settings.embedding_model,
        "collection_name": settings.collection_name,
        "persist_directory": str(Path(settings.persist_directory)),
    }
