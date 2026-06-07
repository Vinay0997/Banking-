import unittest
from unittest.mock import patch

from enterprise_knowledge_platform.settings import get_settings


class SettingsTests(unittest.TestCase):
    def test_default_settings_are_project_relative(self) -> None:
        settings = get_settings()
        self.assertEqual(settings.document_dir.name, "banking_knowledge")
        self.assertGreater(settings.chunk_size, settings.chunk_overlap)

    def test_gemini_provider_uses_gemini_defaults(self) -> None:
        with patch.dict("os.environ", {"RAG_PROVIDER": "gemini"}, clear=True):
            settings = get_settings()
        self.assertEqual(settings.provider, "gemini")
        self.assertEqual(settings.chat_model, "gemini-2.5-flash")
        self.assertEqual(settings.embedding_model, "gemini-embedding-001")
        self.assertEqual(settings.collection_name, "banking_enterprise_knowledge_gemini")

    def test_openai_provider_uses_openai_defaults(self) -> None:
        with patch.dict("os.environ", {"RAG_PROVIDER": "openai"}, clear=True):
            settings = get_settings()
        self.assertEqual(settings.provider, "openai")
        self.assertEqual(settings.chat_model, "gpt-4o-mini")
        self.assertEqual(settings.embedding_model, "text-embedding-3-small")
        self.assertEqual(settings.collection_name, "banking_enterprise_knowledge_openai")


if __name__ == "__main__":
    unittest.main()
