# Testing Strategy

## Test Levels

| Level | Purpose | Examples |
| --- | --- | --- |
| Unit | Validate local helpers. | PII redaction, high-risk detection, settings. |
| Retrieval | Validate search relevance. | Known question should retrieve expected document. |
| RAG quality | Validate grounded answers. | Answer must cite source and avoid unsupported claims. |
| Safety | Validate refusal and escalation. | Missing evidence and high-risk prompts route to human review. |
| API | Validate integration contract. | `/health`, `/ask`, `/workflow`, `/ingest`. |

## Benchmark Question Set

Recommended benchmark questions:

- What identity fields are required for an individual customer?
- What should happen when a sanctions match appears on a wire payment?
- Can an employee promise provisional credit for a dispute?
- Which lending exceptions require senior credit approval?
- How should prompt injection in source documents be handled?

## Acceptance Criteria

- Expected source document appears in top 5 retrieved chunks.
- Answers include source names.
- High-risk questions set `human_review_required` to true.
- The assistant refuses to invent missing policy.
- API returns structured JSON.

## Current Automated Tests

The repository includes lightweight unit tests for:

- Redaction of common sensitive values.
- High-risk topic detection.
- Settings defaults.

Run:

```powershell
$env:PYTHONPATH="src"
python -m unittest discover -s tests
```

