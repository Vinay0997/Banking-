import unittest

from enterprise_knowledge_platform.guardrails import (
    is_high_risk_question,
    needs_human_review,
    redact_sensitive_text,
)


class GuardrailTests(unittest.TestCase):
    def test_redacts_common_sensitive_values(self) -> None:
        text = "Customer email avery@example.com and SSN 123-45-6789"
        self.assertEqual(
            redact_sensitive_text(text),
            "Customer email [REDACTED] and SSN [REDACTED]",
        )

    def test_detects_high_risk_question(self) -> None:
        self.assertTrue(
            is_high_risk_question("Can I bypass review for a sanctions hit?")
        )

    def test_detects_human_review_need(self) -> None:
        self.assertTrue(needs_human_review("Question", "Possible account closure"))


if __name__ == "__main__":
    unittest.main()

