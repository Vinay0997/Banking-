# Data Governance

## Source Document Governance

The prototype corpus is synthetic. A production system must ingest only approved content from governed repositories. Every source should include owner, effective date, review date, business domain, risk tier, and audience.

## Data Classification

| Data Type | Prototype Handling | Production Handling |
| --- | --- | --- |
| Public implementation docs | Stored in repo. | Stored in repo or internal wiki. |
| Internal policies | Synthetic examples only. | Governed repository with owner approval. |
| Customer data | Not used. | Avoid indexing unless explicitly approved and protected. |
| PII | Redaction helper included. | Tokenization, encryption, access control, logging policy. |
| Embeddings | Local runtime folder ignored by Git. | Encrypted store with lifecycle management. |

## Access Control

Production retrieval must enforce employee identity and document-level entitlements before vector search or at retrieval-filter time. A contact center user should not retrieve credit committee notes unless their role allows it.

## Audit Logging

Production audit events should include:

- User identifier.
- Question timestamp.
- Retrieved source document IDs and chunk IDs.
- Prompt version.
- Model and embedding version.
- Answer text.
- Human-review flag.
- Downstream case or ticket identifier.

## Retention

Logs containing customer data or employee activity must follow bank retention and privacy policies. The prototype does not store question logs by default.

## Model Governance

The model governance process should review:

- Retrieval evaluation benchmark.
- Prompt changes.
- Corpus changes.
- High-risk topic routing accuracy.
- Prompt-injection test results.
- Incident and override history.

