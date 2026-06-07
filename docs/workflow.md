# Workflow

## Ingestion Workflow

```mermaid
flowchart TD
    A["Knowledge owner approves document"] --> B["Document stored in source folder"]
    B --> C["Loader reads markdown, text, CSV, or PDF"]
    C --> D["Metadata added: source, type, index"]
    D --> E["Text splitter creates chunks"]
    E --> F["Gemini or OpenAI embedding created"]
    F --> G["Chunk stored in ChromaDB"]
    G --> H["Collection ready for retrieval"]
```

## Question Answering Workflow

```mermaid
sequenceDiagram
    participant User as Employee
    participant API as CLI or FastAPI
    participant RAG as BankingRAGService
    participant Chroma as ChromaDB
    participant LLM as Gemini or OpenAI chat model
    participant Workflow as Agentic Workflow

    User->>API: Ask banking knowledge question
    API->>RAG: Redact and retrieve
    RAG->>Chroma: MMR similarity search
    Chroma-->>RAG: Source chunks
    RAG->>LLM: Grounded prompt with context
    LLM-->>RAG: Answer
    RAG-->>Workflow: Answer and source metadata
    Workflow-->>API: Intent, answer, next action, review flag
    API-->>User: Cited answer
```

## Agentic Automation Workflow

The workflow intentionally stays conservative for banking. It does not complete regulated actions by itself. It classifies the inquiry, runs RAG, evaluates review needs, and recommends the next operational step.

| Step | Automation | Human Gate |
| --- | --- | --- |
| Intake | Receive question from CLI or API. | Authentication required in production for account-specific data. |
| Intent classification | Keyword-based domain routing. | Business owner validates taxonomy. |
| Retrieval | ChromaDB returns source chunks. | Missing or stale evidence triggers escalation. |
| Draft answer | LLM summarizes evidence. | High-risk topics require review. |
| Case recommendation | Workflow suggests queue and action. | Compliance, credit, legal, or risk owner approves regulated decisions. |

## Example Workflow Scenario

Question: "What should operations do when a wire payment is flagged for sanctions review?"

Expected behavior:

1. Intent classified as `compliance` or `payments`.
2. Payments and sanctions document retrieved.
3. Assistant says to place payment on hold, avoid release confirmation, attach evidence, and route to Financial Crimes Compliance.
4. Human review is required because sanctions decisions cannot be automated.
5. Next action recommends compliance case creation.
