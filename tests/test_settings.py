import unittest

from enterprise_knowledge_platform.settings import get_settings


class SettingsTests(unittest.TestCase):
    def test_default_settings_are_project_relative(self) -> None:
        settings = get_settings()
        self.assertEqual(settings.document_dir.name, "banking_knowledge")
        self.assertEqual(settings.collection_name, "banking_enterprise_knowledge")
        self.assertGreater(settings.chunk_size, settings.chunk_overlap)


if __name__ == "__main__":
    unittest.main()

