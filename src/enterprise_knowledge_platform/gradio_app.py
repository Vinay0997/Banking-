from __future__ import annotations

import html
import os
import re

import gradio as gr

from enterprise_knowledge_platform.agentic_workflow import AgenticBankingWorkflow
from enterprise_knowledge_platform.rag_chain import BankingRAGService, SourceReference
from enterprise_knowledge_platform.settings import get_settings
from enterprise_knowledge_platform.vectorstore import ingest_knowledge_base


EXAMPLES = [
    "What should operations do when a wire payment is flagged for sanctions review?",
    "What evidence is required before approving a commercial lending exception?",
    "Can an employee promise provisional credit for a debit-card dispute?",
    "Which customer-service inquiries should be escalated to compliance?",
]


def _safe_error_detail(error: Exception) -> str:
    detail = f"{type(error).__name__}: {error}"
    detail = re.sub(r"(AIza[0-9A-Za-z_-]{10,})", "[REDACTED_GOOGLE_API_KEY]", detail)
    detail = re.sub(r"(sk-[0-9A-Za-z_-]{10,})", "[REDACTED_OPENAI_API_KEY]", detail)
    detail = re.sub(r"(sk-proj-[0-9A-Za-z_-]{10,})", "[REDACTED_OPENAI_API_KEY]", detail)
    return detail


def config_markdown() -> str:
    settings = get_settings()
    return "\n".join(
        [
            f"**Provider:** `{settings.provider}`",
            f"**Chat model:** `{settings.chat_model}`",
            f"**Embedding model:** `{settings.embedding_model}`",
            f"**Collection:** `{settings.collection_name}`",
            f"**Retriever K:** `{settings.retriever_k}`",
        ]
    )


def ingest_documents() -> tuple[str, str]:
    try:
        result = ingest_knowledge_base()
    except Exception as error:
        return f"### Ingestion failed\n\n`{_safe_error_detail(error)}`", config_markdown()

    return (
        "\n".join(
            [
                "### Ingestion complete",
                f"- Source documents: `{result['source_documents']}`",
                f"- Chunks indexed: `{result['chunks_indexed']}`",
                f"- Provider: `{result['provider']}`",
                f"- Embedding model: `{result['embedding_model']}`",
                f"- Collection: `{result['collection_name']}`",
            ]
        ),
        config_markdown(),
    )


def _format_sources(sources: list[SourceReference]) -> str:
    if not sources:
        return "_No sources returned._"

    rows = []
    for source in sources:
        source_name = html.escape(source.source_name)
        source_type = html.escape(source.source_type)
        chunk_index = html.escape(str(source.chunk_index))
        rows.append(f"- `{source_name}` · type `{source_type}` · chunk `{chunk_index}`")
    return "\n".join(rows)


def _format_notes(notes: list[str]) -> str:
    if not notes:
        return "_No automation notes returned._"
    return "\n".join(f"- {html.escape(note)}" for note in notes)


def answer_question(question: str, mode: str) -> tuple[str, str, str, str, str]:
    cleaned_question = question.strip()
    if len(cleaned_question) < 3:
        return (
            "Enter a banking question first.",
            "No next action yet.",
            "Pending.",
            "_No sources yet._",
            "_No notes yet._",
        )

    try:
        if mode == "Workflow":
            result = AgenticBankingWorkflow().run(cleaned_question)
            answer = result.answer
            return (
                answer.answer,
                result.next_action,
                "Yes" if answer.human_review_required else "No high-risk review flag returned.",
                _format_sources(answer.sources),
                _format_notes(result.automation_notes),
            )

        answer = BankingRAGService().ask(cleaned_question)
        return (
            answer.answer,
            "Direct RAG answer only. Choose Workflow for routing guidance.",
            "Yes" if answer.human_review_required else "No high-risk review flag returned.",
            _format_sources(answer.sources),
            "- Direct RAG response generated.\n- Choose Workflow to classify intent and recommend next action.",
        )
    except Exception as error:
        error_text = _safe_error_detail(error)
        return (
            f"### Request failed\n\n`{error_text}`",
            "Check provider, API key, quota, model names, and whether ingestion completed.",
            "Unknown.",
            "_No sources returned because the request failed._",
            "_No notes returned because the request failed._",
        )


def build_demo() -> gr.Blocks:
    with gr.Blocks(
        title="Enterprise Banking Knowledge Intelligence",
        theme=gr.themes.Soft(primary_hue="teal", neutral_hue="slate"),
    ) as demo:
        gr.Markdown(
            """
            # Enterprise Banking Knowledge Intelligence
            Agentic RAG console for banking policy, operations, compliance, payments, disputes, and credit knowledge.
            """
        )

        with gr.Row():
            config = gr.Markdown(config_markdown(), label="Configuration")
            ingest_status = gr.Markdown("Run ingestion before asking questions in a fresh Colab runtime.")

        ingest_button = gr.Button("Run ingestion", variant="secondary")

        with gr.Row():
            question = gr.Textbox(
                label="Question",
                lines=4,
                value=EXAMPLES[0],
                placeholder="Ask a banking operations or compliance question...",
            )
            mode = gr.Radio(
                label="Mode",
                choices=["Workflow", "Ask only"],
                value="Workflow",
            )

        with gr.Row():
            ask_button = gr.Button("Ask", variant="primary")
            clear_button = gr.ClearButton([question], value="Clear")

        gr.Examples(EXAMPLES, inputs=question)

        answer = gr.Markdown(label="Answer")
        with gr.Row():
            next_action = gr.Textbox(label="Next action", lines=3)
            human_review = gr.Textbox(label="Human review", lines=3)

        sources = gr.Markdown(label="Retrieved sources")
        notes = gr.Markdown(label="Automation notes")

        ingest_button.click(
            ingest_documents,
            outputs=[ingest_status, config],
        )
        ask_button.click(
            answer_question,
            inputs=[question, mode],
            outputs=[answer, next_action, human_review, sources, notes],
        )

    return demo


def main() -> None:
    share = os.getenv("GRADIO_SHARE", "false").strip().lower() in {"1", "true", "yes"}
    server_name = os.getenv("GRADIO_SERVER_NAME", "0.0.0.0")
    server_port = int(os.getenv("GRADIO_SERVER_PORT", "7860"))
    build_demo().queue(default_concurrency_limit=1).launch(
        server_name=server_name,
        server_port=server_port,
        share=share,
    )


if __name__ == "__main__":
    main()

