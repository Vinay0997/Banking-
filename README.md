# Enterprise Knowledge Intelligence & Agentic Automation Platform

Banking-domain Retrieval Augmented Generation (RAG) platform built with LangChain and ChromaDB. The project demonstrates how an enterprise bank can centralize policy, risk, operations, product, and customer-service knowledge into a governed assistant that retrieves evidence before answering.

The repository includes:

- A Python RAG application using LangChain, Gemini/OpenAI model integrations, and ChromaDB.
- Synthetic banking knowledge documents for KYC/AML, disputes, lending, payments, risk controls, and operations.
- Business requirements, architecture, workflow, governance, testing, and implementation documentation.
- A generated PDF report at `docs/Enterprise_Knowledge_Intelligence_RAG_Report.pdf`.

> Note: the banking documents in `data/banking_knowledge` are original synthetic examples for this project. They are not copied from a real bank and should not be treated as legal, regulatory, or financial advice.

## Reference Stack

Current LangChain documentation recommends the `langchain-chroma` integration package and `from langchain_chroma import Chroma` for Chroma vector stores. This project follows that pattern.

Core packages:

- `langchain`
- `langchain-chroma`
- `chromadb`
- `langchain-google-genai`
- `langchain-openai`
- `langchain-community`
- `fastapi`
- `gradio`
- `uvicorn`

## Project Structure

```text
.
|-- data/banking_knowledge/       Synthetic source knowledge corpus
|-- docs/                         Business and architecture documentation
|-- scripts/                      Utility scripts
|-- src/enterprise_knowledge_platform/
|   |-- api.py                    FastAPI app
|   |-- cli.py                    Command line interface
|   |-- gradio_app.py             Gradio interface for Colab/local demos
|   |-- document_loader.py        Document loading and chunking
|   |-- rag_chain.py              Retrieval and answer generation
|   |-- vectorstore.py            ChromaDB initialization and ingestion
|   |-- agentic_workflow.py       Inquiry orchestration workflow
|   |-- guardrails.py             Basic banking response safeguards
|   |-- web/                      Browser interface served by FastAPI
|   `-- settings.py               Environment-backed settings
`-- tests/                        Lightweight validation tests
```

## Quick Start

1. Create a virtual environment.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies.

```powershell
pip install -r requirements.txt
```

3. Configure environment variables.

```powershell
Copy-Item .env.example .env
# Edit .env and set GOOGLE_API_KEY for Gemini.
```

4. Ingest the banking knowledge corpus into ChromaDB.

```powershell
python -m enterprise_knowledge_platform.cli ingest
```

5. Ask a question.

```powershell
python -m enterprise_knowledge_platform.cli ask "What should operations do when a wire payment is flagged for sanctions review?"
```

6. Run the API.

```powershell
uvicorn enterprise_knowledge_platform.api:app --reload
```

Open `http://127.0.0.1:8000` for the web interface.
Open `http://127.0.0.1:8000/docs` for the API console.

You can also start the web interface with:

```powershell
.\scripts\run_web.ps1
```

To run the Gradio interface:

```powershell
python -m enterprise_knowledge_platform.gradio_app
```

## Google Colab

Open `notebooks/run_on_colab.ipynb` in Google Colab to run the project from a browser notebook. The notebook includes cells for cloning the repository, installing dependencies, adding the API key through a hidden prompt, ingesting ChromaDB data, testing the CLI workflow, and launching the web interface through Colab's local port viewer.

The default provider is Gemini when `RAG_PROVIDER=gemini` and `GOOGLE_API_KEY` are set. If you switch providers, clear `runtime/chroma` and ingest again because different embedding providers produce different vector dimensions.

For Colab, the easiest UI is Gradio:

```python
import os
os.environ["GRADIO_SHARE"] = "true"
!python -m enterprise_knowledge_platform.gradio_app
```

## Example Questions

- What evidence is required before approving a small-business credit exception?
- How should the bank handle a debit-card dispute intake?
- What happens when a payment hits sanctions screening?
- What are the knowledge governance controls for high-risk answers?
- Which customer-service inquiries should be escalated to compliance?

## RAG Flow

1. Source documents are loaded from `data/banking_knowledge`.
2. LangChain loaders convert markdown, text, CSV, and PDF files into documents.
3. Documents are split into overlapping chunks.
4. Gemini embeddings are written to a local persistent ChromaDB collection by default.
5. User questions are sent to a retriever using MMR search.
6. Retrieved chunks are inserted into a grounded banking prompt.
7. The LLM answers with citations and refusal behavior when evidence is missing.
8. The agentic workflow classifies the inquiry, checks the generated answer, and recommends the next operational action.

## Documentation

- `docs/business_requirements.md`
- `docs/architecture.md`
- `docs/workflow.md`
- `docs/data_governance.md`
- `docs/testing_strategy.md`
- `docs/implementation_notes.md`
- `docs/Enterprise_Knowledge_Intelligence_RAG_Report.pdf`

## Security And Governance Notes

This prototype is designed for local development. A production banking deployment should add:

- Private network isolation for vector database and model traffic.
- Enterprise identity, RBAC, and document-level access controls.
- PII redaction and encryption for source documents, embeddings, traces, and logs.
- Human approval gates for customer-facing, legal, compliance, or credit decisions.
- Model monitoring, retrieval evaluation, prompt-injection testing, and audit trails.
