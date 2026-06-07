# Architecture

## Logical View

```mermaid
flowchart LR
    A["Approved banking documents"] --> B["LangChain document loaders"]
    B --> C["Recursive text splitter"]
    C --> D["Gemini or OpenAI embeddings"]
    D --> E["ChromaDB persistent collection"]
    U["Employee question"] --> R["MMR retriever"]
    E --> R
    R --> P["Grounded banking prompt"]
    P --> L["Gemini or OpenAI chat model"]
    L --> G["Guardrails and review flag"]
    G --> O["Answer with citations"]
    G --> W["Agentic workflow next action"]
```

## Components

| Component | File | Responsibility |
| --- | --- | --- |
| Settings | `src/enterprise_knowledge_platform/settings.py` | Environment-backed configuration. |
| Document loader | `src/enterprise_knowledge_platform/document_loader.py` | File discovery, loading, metadata enrichment, chunking. |
| Vector store | `src/enterprise_knowledge_platform/vectorstore.py` | Gemini/OpenAI embeddings and ChromaDB persistence. |
| RAG chain | `src/enterprise_knowledge_platform/rag_chain.py` | Retrieval, prompt construction, LLM invocation, answer packaging. |
| Guardrails | `src/enterprise_knowledge_platform/guardrails.py` | PII redaction and high-risk topic detection. |
| Workflow | `src/enterprise_knowledge_platform/agentic_workflow.py` | Intent classification and operational next-action recommendation. |
| CLI | `src/enterprise_knowledge_platform/cli.py` | Developer and analyst command-line access. |
| API | `src/enterprise_knowledge_platform/api.py` | FastAPI endpoints for integration. |

## Runtime View

1. The ingestion command loads source documents from `data/banking_knowledge`.
2. Documents are split into chunks with source metadata.
3. Chunks are embedded and stored in ChromaDB under `runtime/chroma`.
4. A question comes through CLI or API.
5. The RAG service redacts common sensitive values before retrieval.
6. The retriever selects diverse chunks with MMR.
7. Retrieved chunks are formatted into the prompt.
8. The LLM answers using only context.
9. The response returns answer text, sources, and human-review flag.
10. The workflow wrapper recommends case routing or escalation.

## Deployment Pattern

Prototype:

- Local Python process.
- Local ChromaDB persistence.
- Gemini API for embeddings and chat model by default, with OpenAI available as an optional provider.
- Synthetic markdown/CSV documents.

Production:

- Containerized API service.
- Private ChromaDB server or managed vector store.
- Centralized document ingestion pipeline.
- Enterprise secrets management.
- Identity-aware retrieval service.
- Audit log sink.
- Human review queue integration.

## Data Flow Controls

- No real customer data is stored in the repository.
- The prompt instructs the model not to invent regulated facts.
- Retrieved source names are returned with every answer.
- High-risk terms trigger human review.
- Production design requires entitlement filtering before retrieval.
