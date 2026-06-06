from __future__ import annotations

from pathlib import Path
from typing import Iterable

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


SUPPORTED_EXTENSIONS = {".md", ".txt", ".csv", ".pdf"}


def discover_source_files(document_dir: Path) -> list[Path]:
    """Return supported files in stable order."""
    if not document_dir.exists():
        raise FileNotFoundError(f"Document directory not found: {document_dir}")

    files = [
        path
        for path in document_dir.rglob("*")
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS
    ]
    return sorted(files, key=lambda path: str(path).lower())


def _load_file(path: Path) -> list[Document]:
    suffix = path.suffix.lower()

    if suffix in {".md", ".txt"}:
        from langchain_community.document_loaders import TextLoader

        docs = TextLoader(str(path), autodetect_encoding=True).load()
    elif suffix == ".csv":
        from langchain_community.document_loaders import CSVLoader

        docs = CSVLoader(str(path)).load()
    elif suffix == ".pdf":
        from langchain_community.document_loaders import PyPDFLoader

        docs = PyPDFLoader(str(path)).load()
    else:
        raise ValueError(f"Unsupported document type: {path}")

    for index, doc in enumerate(docs):
        doc.metadata.update(
            {
                "source": str(path),
                "source_name": path.name,
                "source_type": suffix.lstrip("."),
                "document_index": index,
            }
        )
    return docs


def load_documents(document_dir: Path) -> list[Document]:
    documents: list[Document] = []
    for path in discover_source_files(document_dir):
        documents.extend(_load_file(path))
    return documents


def split_documents(
    documents: Iterable[Document],
    *,
    chunk_size: int,
    chunk_overlap: int,
) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""],
    )
    chunks = splitter.split_documents(list(documents))
    for index, chunk in enumerate(chunks):
        chunk.metadata["chunk_index"] = index
    return chunks

