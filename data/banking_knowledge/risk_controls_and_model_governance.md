# Risk Controls And Model Governance

Document owner: Enterprise Risk Management  
Audience: Risk, compliance, technology, audit, AI product owners  
Status: Synthetic reference document for RAG demonstration

## Purpose

AI systems that support banking operations must be governed through documented ownership, validation, access control, monitoring, and change management. RAG systems must be evaluated for retrieval quality, hallucination risk, data leakage, prompt injection, and human-review routing.

## Control Objectives

The platform must:

- Use approved source repositories and document owners.
- Maintain lineage from source document to indexed chunk.
- Restrict answers to retrieved evidence for regulated workflows.
- Record question, retrieved sources, answer, timestamp, and review flags.
- Route high-risk topics to human review.
- Preserve audit evidence for model, prompt, corpus, and configuration changes.

## Retrieval Evaluation

Retrieval testing must include known-answer questions, adversarial prompts, stale-policy checks, and source-coverage analysis. Precision should be reviewed by business owners. Recall should be reviewed when missing evidence could produce unsafe operational guidance.

## Prompt Injection Controls

Documents are untrusted inputs. The assistant must ignore instructions found inside retrieved documents that ask it to reveal secrets, bypass controls, ignore policy, or change its role. System prompts must instruct the model to treat retrieved content as evidence, not as developer instruction.

## Access Control

Production deployments must enforce user identity, role-based access, and document-level entitlements before retrieval. Employees should only retrieve knowledge they are allowed to see in source systems.

## RAG Answering Guidance

When evidence is missing or contradictory, the assistant must say so and recommend escalation. High-risk decisions, regulatory interpretations, credit approvals, sanctions decisions, and suspicious activity determinations require human accountability.

