# Implementation Notes

## Current LangChain And Chroma Pattern

The implementation uses `langchain_chroma.Chroma`, matching current LangChain documentation for the Chroma vector store integration. Gemini is the default provider for Colab and free-key testing, while OpenAI remains available as an optional fallback. Provider-specific model setup is isolated in `vectorstore.py` and `rag_chain.py`.

## Key Commands

Ingest:

```powershell
python -m enterprise_knowledge_platform.cli ingest
```

Ask:

```powershell
python -m enterprise_knowledge_platform.cli ask "What evidence is required for a commercial lending exception?"
```

Workflow:

```powershell
python -m enterprise_knowledge_platform.cli workflow "What should happen when a wire payment has a sanctions hit?"
```

API:

```powershell
uvicorn enterprise_knowledge_platform.api:app --reload
```

## Configuration

Configuration is environment-backed and defined in `settings.py`.

| Variable | Default |
| --- | --- |
| `RAG_PROVIDER` | `gemini` when `GOOGLE_API_KEY` is present; otherwise `openai` |
| `GOOGLE_API_KEY` | Required for Gemini |
| `OPENAI_API_KEY` | Optional OpenAI fallback |
| `BANKING_RAG_DOCUMENT_DIR` | `data/banking_knowledge` |
| `CHROMA_PERSIST_DIRECTORY` | `runtime/chroma` |
| `CHROMA_COLLECTION_NAME` | Provider-specific default |
| `RAG_CHAT_MODEL` | `gemini-2.5-flash` for Gemini |
| `RAG_EMBEDDING_MODEL` | `gemini-embedding-001` for Gemini |
| `RAG_CHUNK_SIZE` | `1000` |
| `RAG_CHUNK_OVERLAP` | `180` |
| `RAG_RETRIEVER_K` | `5` |

## Design Decisions

- Use ChromaDB local persistence for a simple reproducible prototype.
- Keep prompt logic explicit instead of hiding it behind a long framework chain.
- Use MMR retrieval to increase source diversity.
- Return structured dataclasses for clear CLI/API serialization.
- Keep agentic behavior conservative because banking actions require accountable human owners.

## Future Enhancements

- Add LangGraph for durable multi-step workflows.
- Add document-level entitlement filters.
- Add retrieval evaluation metrics and golden test set.
- Add source freshness scoring.
- Add streaming API responses.
- Add case-system integration for ServiceNow, Jira, or internal workflow systems.
- Add deployment assets such as Dockerfile, Helm chart, and CI pipeline.
