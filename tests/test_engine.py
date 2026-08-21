"""
Unit and integration tests for SocialPlanner engine.
"""
import unittest
import tempfile
import shutil
from pathlib import Path
from engine.storage import StorageEngine
from engine.ai_context import AIContextEngine

class TestSocialPlanner(unittest.TestCase):
    def setUp(self):
        # Use a temporary directory for tests
        self.test_dir = tempfile.mkdtemp()
        self.storage = StorageEngine(data_dir=self.test_dir)
        self.ai_engine = AIContextEngine(storage=self.storage)

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_post_lifecycle(self):
        # Create
        post_data = {
            "title": "Testovací post o focení v dešti",
            "formula_id": "4_foto_vs_realita",
            "category": "story_70",
            "status": "draft",
            "hook": "Na fotce klid, v reálu déšť a vítr.",
            "story_body": "Tohle je tělo příběhu.",
            "web_cta": "martinvision.cz"
        }
        saved = self.storage.save_post(post_data)
        self.assertIn("id", saved)
        post_id = saved["id"]

        # Read
        fetched = self.storage.get_post(post_id)
        self.assertIsNotNone(fetched)
        self.assertEqual(fetched["title"], "Testovací post o focení v dešti")
        self.assertEqual(fetched["hook"], "Na fotce klid, v reálu déšť a vítr.")
        self.assertEqual(fetched["story_body"], "Tohle je tělo příběhu.")

        # List
        all_posts = self.storage.list_posts()
        self.assertEqual(len(all_posts), 1)

        # Delete
        deleted = self.storage.delete_post(post_id)
        self.assertTrue(deleted)
        self.assertIsNone(self.storage.get_post(post_id))

    def test_brand_files(self):
        self.storage.save_brand_file("test_brand", {"title": "Test Brand"}, "# Brand Obsah")
        knowledge = self.storage.get_brand_knowledge()
        self.assertIn("test_brand", knowledge)
        self.assertEqual(knowledge["test_brand"]["content"], "# Brand Obsah")

    def test_ai_prompt_generation(self):
        # Ensure base data
        self.storage.save_brand_file("identity", {}, "Martin Vision je o paměti.")
        prompt = self.ai_engine.generate_master_system_prompt()
        self.assertIn("Martin Vision", prompt)
        self.assertIn("ZLATÉ PRAVIDLO", prompt)

        single_prompt = self.ai_engine.generate_single_post_prompt(
            formula_id="1_jedna_fotografie",
            topic="Náhodný snímek u řeky",
            photo_desc="Západ slunce a silueta"
        )
        self.assertIn("Náhodný snímek u řeky", single_prompt)
        self.assertIn("CO MÁŠ VYGENEROVAT", single_prompt)

if __name__ == "__main__":
    unittest.main()
