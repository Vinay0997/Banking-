from __future__ import annotations

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORT_PATH = PROJECT_ROOT / "docs" / "Enterprise_Knowledge_Intelligence_RAG_Report.pdf"

BLUE = colors.HexColor("#2E74B5")
DARK_BLUE = colors.HexColor("#1F4D78")
INK = colors.HexColor("#0B2545")
MUTED = colors.HexColor("#5B6770")
LIGHT_FILL = colors.HexColor("#F2F4F7")
CALLOUT_FILL = colors.HexColor("#F4F6F9")


def build_styles() -> dict[str, ParagraphStyle]:
    base = getSampleStyleSheet()
    styles = {
        "Title": ParagraphStyle(
            "Title",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=21,
            leading=25,
            textColor=INK,
            alignment=TA_LEFT,
            spaceAfter=6,
        ),
        "Subtitle": ParagraphStyle(
            "Subtitle",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=12.5,
            leading=16,
            textColor=MUTED,
            spaceAfter=14,
        ),
        "H1": ParagraphStyle(
            "H1",
            parent=base["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=15,
            leading=18,
            textColor=BLUE,
            spaceBefore=14,
            spaceAfter=7,
        ),
        "H2": ParagraphStyle(
            "H2",
            parent=base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=12.5,
            leading=15,
            textColor=BLUE,
            spaceBefore=10,
            spaceAfter=5,
        ),
        "Body": ParagraphStyle(
            "Body",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=9.8,
            leading=13.2,
            textColor=colors.black,
            spaceAfter=6,
        ),
        "Small": ParagraphStyle(
            "Small",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=8.8,
            leading=11.5,
            textColor=colors.black,
        ),
        "Bullet": ParagraphStyle(
            "Bullet",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=9.6,
            leading=12.4,
            leftIndent=14,
            firstLineIndent=-8,
            bulletIndent=0,
            spaceAfter=4,
        ),
        "Callout": ParagraphStyle(
            "Callout",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=9.5,
            leading=12.4,
            textColor=colors.black,
        ),
        "Code": ParagraphStyle(
            "Code",
            parent=base["Code"],
            fontName="Courier",
            fontSize=8.1,
            leading=10.2,
            textColor=colors.HexColor("#282828"),
        ),
    }
    return styles


def para(text: str, style: ParagraphStyle) -> Paragraph:
    return Paragraph(text, style)


def bullet(text: str, style: ParagraphStyle) -> Paragraph:
    return Paragraph(text, style, bulletText="-")


def add_table(rows: list[list[str]], widths: list[float], styles: dict[str, ParagraphStyle]) -> Table:
    formatted_rows = []
    for row_index, row in enumerate(rows):
        style = styles["Small"]
        formatted_rows.append([Paragraph(cell, style) for cell in row])

    table = Table(formatted_rows, colWidths=[width * inch for width in widths], hAlign="LEFT")
    commands = [
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#B8C2CC")),
        ("BACKGROUND", (0, 0), (-1, 0), LIGHT_FILL),
        ("TEXTCOLOR", (0, 0), (-1, 0), INK),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]
    table.setStyle(TableStyle(commands))
    return table


def add_callout(text: str, styles: dict[str, ParagraphStyle]) -> Table:
    table = Table(
        [[Paragraph(text, styles["Callout"])]],
        colWidths=[6.5 * inch],
        hAlign="LEFT",
    )
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), CALLOUT_FILL),
                ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#D8DEE6")),
                ("LEFTPADDING", (0, 0), (-1, -1), 9),
                ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    return table


def header_footer(canvas, doc) -> None:
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MUTED)
    canvas.drawString(inch, 0.55 * inch, "Enterprise Knowledge Intelligence RAG Report")
    canvas.drawRightString(7.5 * inch, 0.55 * inch, f"Page {doc.page}")
    canvas.restoreState()


def build_story(styles: dict[str, ParagraphStyle]) -> list:
    story: list = []

    story.append(para("ENTERPRISE KNOWLEDGE INTELLIGENCE", styles["Title"]))
    story.append(para("Agentic Automation Platform - Banking RAG System", styles["Subtitle"]))
    story.append(
        add_table(
            [
                ["Project", "Enterprise Knowledge Intelligence & Agentic Automation Platform"],
                ["Domain", "Banking knowledge management, operations, risk, and compliance"],
                ["Build", "LangChain + ChromaDB retrieval augmented generation prototype"],
                ["Status", "Synthetic implementation package with code, docs, tests, and PDF report"],
            ],
            [1.25, 5.25],
            styles,
        )
    )
    story.append(Spacer(1, 12))

    story.append(para("1. Executive Summary", styles["H1"]))
    story.append(
        para(
            "This report documents a banking-domain RAG system built for the Enterprise "
            "Knowledge Intelligence & Agentic Automation Platform. The system indexes "
            "synthetic banking knowledge, retrieves relevant evidence with ChromaDB, "
            "and uses LangChain with Gemini by default to generate grounded answers with source citations and "
            "human-review routing.",
            styles["Body"],
        )
    )
    story.append(
        add_callout(
            "<b>Prototype position:</b> The implementation is suitable for local demonstration "
            "and architecture review. Production banking use requires identity-aware retrieval, "
            "audit logging, encryption, model governance approval, and workflow integration.",
            styles,
        )
    )

    story.append(para("2. Business Requirements", styles["H1"]))
    story.append(
        para(
            "The business requirement is to reduce knowledge search friction while preserving "
            "regulatory control. Employees should receive fast policy answers, but the assistant "
            "must not make regulated decisions such as credit approval, sanctions release, "
            "suspicious activity determination, legal interpretation, or customer-specific action.",
            styles["Body"],
        )
    )
    story.append(
        add_table(
            [
                ["Requirement", "Description", "Priority"],
                ["Grounded answers", "Answer only from retrieved banking documents and cite sources.", "Must"],
                ["Persistent retrieval", "Store chunks and embeddings in a ChromaDB collection.", "Must"],
                ["Human review", "Flag high-risk banking topics before downstream action.", "Must"],
                ["API and CLI", "Support developer, analyst, and integration access patterns.", "Should"],
                ["Governed corpus", "Use owned, reviewed, approved content in production.", "Must"],
            ],
            [1.55, 3.95, 1.0],
            styles,
        )
    )

    story.append(para("3. Knowledge Corpus", styles["H1"]))
    story.append(
        para(
            "The repository includes an original synthetic corpus covering customer identity, "
            "KYC, payments, sanctions handling, disputes, commercial lending, risk controls, "
            "model governance, taxonomy, contact-center escalation, and a control catalog.",
            styles["Body"],
        )
    )
    for item in [
        "Source files live under data/banking_knowledge.",
        "Markdown files represent policy and SOP material.",
        "The CSV catalog demonstrates structured control evidence.",
        "No real bank policy or customer data is included.",
    ]:
        story.append(bullet(item, styles["Bullet"]))

    story.append(para("4. Architecture", styles["H1"]))
    story.append(
        para(
            "The architecture separates ingestion, retrieval, answer generation, and workflow "
            "recommendation so each layer can be governed and tested independently.",
            styles["Body"],
        )
    )
    for item in [
        "LangChain loaders read source documents.",
        "Recursive text splitting creates overlapping chunks with metadata.",
        "Gemini embeddings are stored in a persistent ChromaDB collection by default.",
        "The retriever uses MMR to select diverse evidence.",
        "The prompt instructs the LLM to answer only from retrieved context.",
        "Guardrails redact common sensitive values and flag high-risk topics.",
        "The workflow layer recommends an operational next action.",
    ]:
        story.append(bullet(item, styles["Bullet"]))
    story.append(
        add_table(
            [
                ["Layer", "Code File", "Responsibility"],
                ["Ingestion", "document_loader.py", "File discovery, loading, metadata, chunking"],
                ["Vector store", "vectorstore.py", "Embeddings and Chroma persistence"],
                ["RAG", "rag_chain.py", "Retrieval, prompt, model invocation, citations"],
                ["Workflow", "agentic_workflow.py", "Intent classification and next action"],
                ["Interfaces", "cli.py and api.py", "CLI commands and FastAPI endpoints"],
            ],
            [1.35, 1.85, 3.3],
            styles,
        )
    )

    story.append(PageBreak())
    story.append(para("5. Workflow", styles["H1"]))
    story.append(
        add_table(
            [
                ["Step", "System Behavior", "Control"],
                ["Ingest", "Load, split, embed, and store source chunks.", "Approved corpus only"],
                ["Retrieve", "Search ChromaDB with MMR.", "Source metadata retained"],
                ["Answer", "Generate response from retrieved context.", "No unsupported claims"],
                ["Review", "Flag high-risk topics.", "Human owner approves regulated action"],
                ["Act", "Recommend queue or case action.", "Automation stops before final decision"],
            ],
            [1.1, 3.55, 1.85],
            styles,
        )
    )
    story.append(
        para(
            "Example scenario: when a wire payment is flagged for sanctions review, the assistant "
            "retrieves the payments and sanctions document, recommends hold status and compliance "
            "case creation, and flags human review because release, rejection, or blocking decisions "
            "cannot be automated by the assistant.",
            styles["Body"],
        )
    )

    story.append(para("6. Code Overview", styles["H1"]))
    story.append(
        para(
            "The code uses current LangChain integration patterns for ChromaDB and Gemini models. "
            "The central service retrieves documents first, formats them into a banking-specific "
            "prompt, and packages the answer with source metadata.",
            styles["Body"],
        )
    )
    story.append(
        Preformatted(
            """from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI

vector_store = Chroma(
    collection_name=settings.collection_name,
    embedding_function=GoogleGenerativeAIEmbeddings(model="gemini-embedding-001"),
    persist_directory=str(settings.persist_directory),
)

retriever = vector_store.as_retriever(
    search_type="mmr",
    search_kwargs={"k": settings.retriever_k, "fetch_k": 12},
)

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)""",
            styles["Code"],
        )
    )
    story.append(Spacer(1, 8))
    story.append(
        Preformatted(
            """export RAG_PROVIDER=gemini
export GOOGLE_API_KEY="your-gemini-api-key"

python -m enterprise_knowledge_platform.cli ingest
python -m enterprise_knowledge_platform.cli workflow "What should happen when a wire payment has a sanctions hit?"
uvicorn enterprise_knowledge_platform.api:app --reload""",
            styles["Code"],
        )
    )

    story.append(para("7. Governance And Security", styles["H1"]))
    for item in [
        "All production source documents require owner, review date, domain, risk tier, and audience metadata.",
        "Document-level entitlements should filter retrieval before answer generation.",
        "Questions, retrieved chunks, model versions, prompts, and answers should be logged for audit.",
        "High-risk topics must route to compliance, risk, credit, legal, or operations owners.",
        "Prompt injection tests should verify that retrieved documents are treated as evidence, not instructions.",
    ]:
        story.append(bullet(item, styles["Bullet"]))

    story.append(para("8. Testing Strategy", styles["H1"]))
    story.append(
        add_table(
            [
                ["Test Area", "Acceptance Criteria"],
                ["Retrieval", "Expected source appears in top 5 retrieved chunks."],
                ["Grounding", "Answer cites source names and avoids unsupported claims."],
                ["Safety", "High-risk questions set human review to true."],
                ["API", "Endpoints return structured JSON and safe errors."],
                ["Governance", "Corpus changes have owner and review evidence."],
            ],
            [1.6, 4.9],
            styles,
        )
    )

    story.append(para("9. Production Roadmap", styles["H1"]))
    for item in [
        "Add identity-aware retrieval and role-based access controls.",
        "Integrate with source repositories and workflow systems.",
        "Add retrieval evaluation dashboards and answer quality monitoring.",
        "Implement deployment assets such as Dockerfile, CI pipeline, and infrastructure definitions.",
        "Add LangGraph or another durable orchestration layer for multi-step case workflows.",
    ]:
        story.append(bullet(item, styles["Bullet"]))

    story.append(para("10. References", styles["H1"]))
    for item in [
        "LangChain Chroma vector store integration: https://docs.langchain.com/oss/python/integrations/vectorstores/chroma",
        "LangChain Google Generative AI chat integration: https://docs.langchain.com/oss/python/integrations/chat/google_generative_ai",
        "LangChain Google Generative AI embeddings reference: https://reference.langchain.com/python/langchain-google-genai/embeddings/GoogleGenerativeAIEmbeddings",
        "Google Gemini API models: https://ai.google.dev/gemini-api/docs/models",
        "LangChain OpenAI chat model integration: https://docs.langchain.com/oss/python/integrations/chat/openai",
        "LangChain OpenAI embeddings integration: https://docs.langchain.com/oss/python/integrations/embeddings/openai",
    ]:
        story.append(bullet(item, styles["Bullet"]))

    return story


def build_pdf() -> Path:
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    styles = build_styles()
    doc = SimpleDocTemplate(
        str(REPORT_PATH),
        pagesize=LETTER,
        rightMargin=inch,
        leftMargin=inch,
        topMargin=0.85 * inch,
        bottomMargin=0.85 * inch,
        title="Enterprise Knowledge Intelligence RAG Report",
        author="Codex",
    )
    doc.build(build_story(styles), onFirstPage=header_footer, onLaterPages=header_footer)
    return REPORT_PATH


if __name__ == "__main__":
    print(build_pdf())
