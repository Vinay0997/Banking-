from __future__ import annotations

import re


SENSITIVE_PATTERNS = [
    re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
    re.compile(r"\b\d{16}\b"),
    re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE),
]

HIGH_RISK_TERMS = {
    "credit approval",
    "loan approval",
    "suspicious activity report",
    "sar filing",
    "sanctions hit",
    "account closure",
}


def redact_sensitive_text(text: str) -> str:
    redacted = text
    for pattern in SENSITIVE_PATTERNS:
        redacted = pattern.sub("[REDACTED]", redacted)
    return redacted


def is_high_risk_question(question: str) -> bool:
    normalized = question.casefold()
    return any(term in normalized for term in HIGH_RISK_TERMS)


def needs_human_review(question: str, answer: str) -> bool:
    normalized = f"{question} {answer}".casefold()
    return any(term in normalized for term in HIGH_RISK_TERMS)


def has_citation(answer: str) -> bool:
    return "Source:" in answer or "Sources:" in answer or "[" in answer

