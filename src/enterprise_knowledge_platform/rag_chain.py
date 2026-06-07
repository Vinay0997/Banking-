from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate

from enterprise_knowledge_platform.guardrails import (
    needs_human_review,
    redact_sensitive_text,
)
from enterprise_knowledge_platform.settings import Settings, get_settings
from enterprise_knowledge_platform.vectorstore import get_vector_store


SYSTEM_PROMPT = """You are an enterprise banking knowledge assistant.

Answer only from the retrieved context. If the context does not contain enough
evidence, say that the knowledge base does not contain enough information and
recommend the safest escalation path. Do not invent regulatory, legal, credit,
or customer-specific facts. Keep the response operational, cite source document
names, and flag any step that needs human compliance, legal, risk, or credit
approval.
"""

HUMAN_PROMPT = """Question:
{question}

Retrieved banking knowledge:
{context}

Return:
1. Short answer
2. Evidence and source names
3. Recommended next action
4. Human review required: yes/no and why
"""


@dataclass(frozen=True)
class SourceReference:
    source_name: str
    source_type: str
    chunk_index: int | str


@dataclass(frozen=True)
class RagAnswer:
    question: str
    answer: str
    sources: list[SourceReference]
    human_review_required: bool


def format_documents_for_prompt(documents: list[Document]) -> str:
    sections: list[str] = []
    for index, document in enumerate(documents, start=1):
        source_name = document.metadata.get("source_name", "unknown")
        source_type = document.metadata.get("source_type", "unknown")
        chunk_index = document.metadata.get("chunk_index", "?")
        sections.append(
            "\n".join(
                [
                    f"[{index}] Source: {source_name}",
                    f"Type: {source_type}; Chunk: {chunk_index}",
                    document.page_content,
                ]
            )
        )
    return "\n\n---\n\n".join(sections)


def extract_sources(documents: list[Document]) -> list[SourceReference]:
    seen: set[tuple[str, str, int | str]] = set()
    sources: list[SourceReference] = []
    for document in documents:
        source = SourceReference(
            source_name=str(document.metadata.get("source_name", "unknown")),
            source_type=str(document.metadata.get("source_type", "unknown")),
            chunk_index=document.metadata.get("chunk_index", "?"),
        )
        key = (source.source_name, source.source_type, source.chunk_index)
        if key not in seen:
            sources.append(source)
            seen.add(key)
    return sources


class BankingRAGService:
    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or get_settings()
        self.vector_store = get_vector_store(self.settings)
        self.retriever = self.vector_store.as_retriever(
            search_type="mmr",
            search_kwargs={"k": self.settings.retriever_k, "fetch_k": 12},
        )
        self.llm = self._build_chat_model()
        self.prompt = ChatPromptTemplate.from_messages(
            [("system", SYSTEM_PROMPT), ("human", HUMAN_PROMPT)]
        )

    def _build_chat_model(self):
        if self.settings.provider == "gemini":
            from langchain_google_genai import ChatGoogleGenerativeAI

            return ChatGoogleGenerativeAI(
                model=self.settings.chat_model,
                temperature=0,
            )

        from langchain_openai import ChatOpenAI

        return ChatOpenAI(model=self.settings.chat_model, temperature=0)

    def retrieve(self, question: str) -> list[Document]:
        return self.retriever.invoke(question)

    def ask(self, question: str) -> RagAnswer:
        safe_question = redact_sensitive_text(question)
        documents = self.retrieve(safe_question)
        context = format_documents_for_prompt(documents)
        message = self.prompt.invoke({"question": safe_question, "context": context})
        response: Any = self.llm.invoke(message)
        answer = response.content if hasattr(response, "content") else str(response)
        safe_answer = redact_sensitive_text(answer)

        return RagAnswer(
            question=safe_question,
            answer=safe_answer,
            sources=extract_sources(documents),
            human_review_required=needs_human_review(safe_question, safe_answer),
        )
