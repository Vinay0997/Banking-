from __future__ import annotations

from dataclasses import dataclass

from enterprise_knowledge_platform.guardrails import is_high_risk_question
from enterprise_knowledge_platform.rag_chain import BankingRAGService, RagAnswer


INTENT_KEYWORDS = {
    "compliance": ["kyc", "aml", "sanctions", "suspicious", "regulatory"],
    "payments": ["wire", "ach", "payment", "dispute", "chargeback"],
    "lending": ["loan", "credit", "collateral", "underwriting"],
    "operations": ["ticket", "case", "sla", "handoff", "workflow"],
}


@dataclass(frozen=True)
class WorkflowResult:
    intent: str
    answer: RagAnswer
    next_action: str
    automation_notes: list[str]


def classify_intent(question: str) -> str:
    normalized = question.casefold()
    scores = {
        intent: sum(1 for keyword in keywords if keyword in normalized)
        for intent, keywords in INTENT_KEYWORDS.items()
    }
    best_intent, score = max(scores.items(), key=lambda item: item[1])
    return best_intent if score else "general_knowledge"


def recommend_action(intent: str, high_risk: bool) -> str:
    if high_risk:
        return "Create a human-review case and route to the accountable control owner."
    if intent == "compliance":
        return "Attach retrieved evidence to a compliance operations ticket."
    if intent == "payments":
        return "Open a payments operations case with source policy citations."
    if intent == "lending":
        return "Route to credit operations for policy validation before customer action."
    if intent == "operations":
        return "Create an internal knowledge workflow task with SLA and owner."
    return "Return the grounded answer and log the interaction for knowledge analytics."


class AgenticBankingWorkflow:
    """Small orchestrator that wraps RAG with banking workflow decisions."""

    def __init__(self, rag_service: BankingRAGService | None = None) -> None:
        self.rag_service = rag_service or BankingRAGService()

    def run(self, question: str) -> WorkflowResult:
        intent = classify_intent(question)
        answer = self.rag_service.ask(question)
        high_risk = is_high_risk_question(question) or answer.human_review_required
        notes = [
            f"Intent classified as {intent}.",
            "Retrieved evidence must stay attached to any downstream case.",
        ]
        if high_risk:
            notes.append("Automation stopped before customer-facing action.")

        return WorkflowResult(
            intent=intent,
            answer=answer,
            next_action=recommend_action(intent, high_risk),
            automation_notes=notes,
        )

