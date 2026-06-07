from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORT_PATH = PROJECT_ROOT / "artifacts" / "enterprise_knowledge_intelligence_rag_report.docx"

BLUE = RGBColor(46, 116, 181)
DARK_BLUE = RGBColor(31, 77, 120)
INK = RGBColor(11, 37, 69)
MUTED = RGBColor(91, 103, 112)
LIGHT_FILL = "F2F4F7"
CALLOUT_FILL = "F4F6F9"


def set_run_font(run, *, size: float = 11, color: RGBColor | None = None, bold: bool = False) -> None:
    run.font.name = "Calibri"
    run._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    run._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    run.font.size = Pt(size)
    run.bold = bold
    if color:
        run.font.color.rgb = color


def shade_cell(cell, fill: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shading = tc_pr.find(qn("w:shd"))
    if shading is None:
        shading = OxmlElement("w:shd")
        tc_pr.append(shading)
    shading.set(qn("w:fill"), fill)


def set_cell_margins(cell, top: int = 80, bottom: int = 80, start: int = 120, end: int = 120) -> None:
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for margin_name, value in {"top": top, "bottom": bottom, "start": start, "end": end}.items():
        element = tc_mar.find(qn(f"w:{margin_name}"))
        if element is None:
            element = OxmlElement(f"w:{margin_name}")
            tc_mar.append(element)
        element.set(qn("w:w"), str(value))
        element.set(qn("w:type"), "dxa")


def style_document(doc: Document) -> None:
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    section.header_distance = Inches(0.492)
    section.footer_distance = Inches(0.492)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    normal.font.size = Pt(11)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.10

    for name, size, color, before, after in [
        ("Heading 1", 16, BLUE, 16, 8),
        ("Heading 2", 13, BLUE, 12, 6),
        ("Heading 3", 12, DARK_BLUE, 8, 4),
    ]:
        style = doc.styles[name]
        style.font.name = "Calibri"
        style._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
        style._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
        style.font.size = Pt(size)
        style.font.color.rgb = color
        style.font.bold = True
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)


def add_footer(section) -> None:
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = footer.add_run("Enterprise Knowledge Intelligence RAG Report")
    set_run_font(run, size=9, color=MUTED)


def add_title_block(doc: Document) -> None:
    add_footer(doc.sections[0])
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run("ENTERPRISE KNOWLEDGE INTELLIGENCE")
    set_run_font(run, size=23, color=INK, bold=True)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(12)
    run = p.add_run("Agentic Automation Platform - Banking RAG System")
    set_run_font(run, size=14, color=MUTED, bold=True)

    metadata = [
        ("Project", "Enterprise Knowledge Intelligence & Agentic Automation Platform"),
        ("Domain", "Banking knowledge management, operations, risk, and compliance"),
        ("Build", "LangChain + ChromaDB retrieval augmented generation prototype"),
        ("Status", "Synthetic implementation package with code, docs, tests, and PDF report"),
    ]
    for label, value in metadata:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        label_run = p.add_run(f"{label}: ")
        set_run_font(label_run, bold=True)
        value_run = p.add_run(value)
        set_run_font(value_run)

    doc.add_paragraph()


def add_heading(doc: Document, text: str, level: int = 1) -> None:
    doc.add_heading(text, level=level)


def add_para(doc: Document, text: str, *, bold_lead: str | None = None) -> None:
    p = doc.add_paragraph()
    if bold_lead and text.startswith(bold_lead):
        lead = p.add_run(bold_lead)
        set_run_font(lead, bold=True)
        rest = p.add_run(text[len(bold_lead) :])
        set_run_font(rest)
    else:
        run = p.add_run(text)
        set_run_font(run)


def add_bullets(doc: Document, items: list[str]) -> None:
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run(item)
        set_run_font(run)


def add_numbered(doc: Document, items: list[str]) -> None:
    for item in items:
        p = doc.add_paragraph(style="List Number")
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run(item)
        set_run_font(run)


def add_callout(doc: Document, title: str, body: str) -> None:
    table = doc.add_table(rows=1, cols=1)
    table.autofit = False
    table.columns[0].width = Inches(6.5)
    cell = table.cell(0, 0)
    shade_cell(cell, CALLOUT_FILL)
    set_cell_margins(cell, top=120, bottom=120, start=160, end=160)
    p = cell.paragraphs[0]
    title_run = p.add_run(f"{title}: ")
    set_run_font(title_run, bold=True, color=DARK_BLUE)
    body_run = p.add_run(body)
    set_run_font(body_run)
    doc.add_paragraph()


def add_table(doc: Document, headers: list[str], rows: list[list[str]], widths: list[float]) -> None:
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.autofit = False

    for index, width in enumerate(widths):
        table.columns[index].width = Inches(width)

    header_cells = table.rows[0].cells
    for index, header in enumerate(headers):
        cell = header_cells[index]
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        shade_cell(cell, LIGHT_FILL)
        set_cell_margins(cell)
        run = cell.paragraphs[0].add_run(header)
        set_run_font(run, bold=True, color=INK)

    for row in rows:
        cells = table.add_row().cells
        for index, value in enumerate(row):
            cell = cells[index]
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            set_cell_margins(cell)
            run = cell.paragraphs[0].add_run(value)
            set_run_font(run, size=10.5)
    doc.add_paragraph()


def add_code_block(doc: Document, code: str) -> None:
    for line in code.strip().splitlines():
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        run = p.add_run(line)
        run.font.name = "Consolas"
        run._element.rPr.rFonts.set(qn("w:ascii"), "Consolas")
        run._element.rPr.rFonts.set(qn("w:hAnsi"), "Consolas")
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(40, 40, 40)
    doc.add_paragraph()


def build_report() -> Path:
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc = Document()
    style_document(doc)
    add_title_block(doc)

    add_heading(doc, "1. Executive Summary")
    add_para(
        doc,
        "This report documents a banking-domain RAG system built for the Enterprise Knowledge "
        "Intelligence & Agentic Automation Platform. The system indexes synthetic banking "
        "knowledge, retrieves relevant evidence with ChromaDB, and uses LangChain with Gemini by default to generate "
        "grounded answers with source citations and human-review routing.",
    )
    add_callout(
        doc,
        "Prototype position",
        "The implementation is suitable for local demonstration and architecture review. "
        "Production banking use requires identity-aware retrieval, audit logging, encryption, "
        "model governance approval, and workflow integration.",
    )

    add_heading(doc, "2. Business Requirements")
    add_para(
        doc,
        "The business requirement is to reduce knowledge search friction while preserving "
        "regulatory control. Employees should receive fast policy answers, but the assistant "
        "must not make regulated decisions such as credit approval, sanctions release, "
        "suspicious activity determination, legal interpretation, or customer-specific account action.",
    )
    add_table(
        doc,
        ["Requirement", "Description", "Priority"],
        [
            ["Grounded answers", "Answer only from retrieved banking documents and cite sources.", "Must"],
            ["Persistent retrieval", "Store chunks and embeddings in a ChromaDB collection.", "Must"],
            ["Human review", "Flag high-risk banking topics before downstream action.", "Must"],
            ["API and CLI", "Support developer, analyst, and integration access patterns.", "Should"],
            ["Governed corpus", "Use owned, reviewed, approved content in production.", "Must"],
        ],
        [1.55, 3.95, 1.0],
    )

    add_heading(doc, "3. Knowledge Corpus")
    add_para(
        doc,
        "The repository includes an original synthetic corpus covering customer identity, "
        "KYC, payments, sanctions handling, disputes, commercial lending, risk controls, "
        "model governance, taxonomy, contact-center escalation, and a control catalog.",
    )
    add_bullets(
        doc,
        [
            "Source files live under data/banking_knowledge.",
            "Markdown files represent policy and SOP material.",
            "The CSV catalog demonstrates structured control evidence.",
            "No real bank policy or customer data is included.",
        ],
    )

    add_heading(doc, "4. Architecture")
    add_para(
        doc,
        "The architecture separates ingestion, retrieval, answer generation, and workflow "
        "recommendation so each layer can be governed and tested independently.",
    )
    add_numbered(
        doc,
        [
            "LangChain loaders read source documents.",
            "Recursive text splitting creates overlapping chunks with metadata.",
            "Gemini embeddings are stored in a persistent ChromaDB collection by default.",
            "The retriever uses MMR to select diverse evidence.",
            "The prompt instructs the LLM to answer only from retrieved context.",
            "Guardrails redact common sensitive values and flag high-risk topics.",
            "The workflow layer recommends an operational next action.",
        ],
    )
    add_table(
        doc,
        ["Layer", "Code File", "Responsibility"],
        [
            ["Ingestion", "document_loader.py", "File discovery, loading, metadata, chunking"],
            ["Vector store", "vectorstore.py", "Embeddings and Chroma persistence"],
            ["RAG", "rag_chain.py", "Retrieval, prompt, model invocation, citations"],
            ["Workflow", "agentic_workflow.py", "Intent classification and next action"],
            ["Interfaces", "cli.py and api.py", "CLI commands and FastAPI endpoints"],
        ],
        [1.35, 1.85, 3.3],
    )

    add_heading(doc, "5. Workflow")
    add_para(
        doc,
        "The platform uses two workflows: ingestion and question answering. Ingestion happens "
        "when source documents change. Question answering happens on demand through CLI or API.",
    )
    add_table(
        doc,
        ["Step", "System Behavior", "Control"],
        [
            ["Ingest", "Load, split, embed, and store source chunks.", "Approved corpus only"],
            ["Retrieve", "Search ChromaDB with MMR.", "Source metadata retained"],
            ["Answer", "Generate response from retrieved context.", "No unsupported claims"],
            ["Review", "Flag high-risk topics.", "Human owner approves regulated action"],
            ["Act", "Recommend queue or case action.", "Automation stops before final decision"],
        ],
        [1.1, 3.55, 1.85],
    )

    add_heading(doc, "6. Code Overview")
    add_para(
        doc,
        "The code uses current LangChain integration patterns for ChromaDB and Gemini models. "
        "The central service retrieves documents first, formats them into a banking-specific "
        "prompt, and packages the answer with source metadata.",
    )
    add_code_block(
        doc,
        """
from langchain_chroma import Chroma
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

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
""",
    )
    add_code_block(
        doc,
        """
export RAG_PROVIDER=gemini
export GOOGLE_API_KEY="your-gemini-api-key"

python -m enterprise_knowledge_platform.cli ingest
python -m enterprise_knowledge_platform.cli workflow "What should happen when a wire payment has a sanctions hit?"
uvicorn enterprise_knowledge_platform.api:app --reload
""",
    )

    add_heading(doc, "7. Governance And Security")
    add_bullets(
        doc,
        [
            "All production source documents require owner, review date, domain, risk tier, and audience metadata.",
            "Document-level entitlements should filter retrieval before answer generation.",
            "Questions, retrieved chunks, model versions, prompts, and answers should be logged for audit.",
            "High-risk topics must route to compliance, risk, credit, legal, or operations owners.",
            "Prompt injection tests should verify that retrieved documents are treated as evidence, not instructions.",
        ],
    )

    add_heading(doc, "8. Testing Strategy")
    add_para(
        doc,
        "The repository includes lightweight unit tests for redaction, high-risk topic detection, "
        "and settings defaults. Production readiness should add retrieval benchmarks, golden "
        "question sets, adversarial prompt tests, API contract tests, and monitoring.",
    )
    add_table(
        doc,
        ["Test Area", "Acceptance Criteria"],
        [
            ["Retrieval", "Expected source appears in top 5 retrieved chunks."],
            ["Grounding", "Answer cites source names and avoids unsupported claims."],
            ["Safety", "High-risk questions set human review to true."],
            ["API", "Endpoints return structured JSON and safe errors."],
            ["Governance", "Corpus changes have owner and review evidence."],
        ],
        [1.6, 4.9],
    )

    add_heading(doc, "9. Production Roadmap")
    add_bullets(
        doc,
        [
            "Add identity-aware retrieval and role-based access controls.",
            "Integrate with source repositories and workflow systems.",
            "Add retrieval evaluation dashboards and answer quality monitoring.",
            "Implement deployment artifacts such as Dockerfile, CI pipeline, and infrastructure definitions.",
            "Add LangGraph or another durable orchestration layer for multi-step case workflows.",
        ],
    )

    add_heading(doc, "10. References")
    add_bullets(
        doc,
        [
            "LangChain Chroma vector store integration: https://docs.langchain.com/oss/python/integrations/vectorstores/chroma",
            "LangChain Google Generative AI chat integration: https://docs.langchain.com/oss/python/integrations/chat/google_generative_ai",
            "LangChain Google Generative AI embeddings reference: https://reference.langchain.com/python/langchain-google-genai/embeddings/GoogleGenerativeAIEmbeddings",
            "Google Gemini API models: https://ai.google.dev/gemini-api/docs/models",
            "LangChain OpenAI chat model integration: https://docs.langchain.com/oss/python/integrations/chat/openai",
            "LangChain OpenAI embeddings integration: https://docs.langchain.com/oss/python/integrations/embeddings/openai",
        ],
    )

    doc.save(REPORT_PATH)
    return REPORT_PATH


if __name__ == "__main__":
    print(build_report())
