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
        self.test_dir = tempfile.mkdtemp()
        self.storage = StorageEngine(data_dir=self.test_dir)
        self.ai_engine = AIContextEngine(storage=self.storage)

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_post_lifecycle_with_links(self):
        # Create
        post_data = {
            "title": "Testovací post o tvorbě v terénu",
            "formula_id": "4_foto_vs_realita",
            "category": "story_70",
            "status": "draft",
            "hook": "Na fotce klid, v reálu déšť a vítr.",
            "story_body": "Tohle je tělo příběhu.",
            "web_cta": "mojeznacka.cz",
            "links": ["4_foto_vs_realita", "hook_1"]
        }
        saved = self.storage.save_post(post_data)
        self.assertIn("id", saved)
        post_id = saved["id"]

        # Read
        fetched = self.storage.get_post(post_id)
        self.assertIsNotNone(fetched)
        self.assertEqual(fetched["title"], "Testovací post o tvorbě v terénu")
        self.assertEqual(fetched["hook"], "Na fotce klid, v reálu déšť a vítr.")
        self.assertEqual(fetched["story_body"], "Tohle je tělo příběhu.")
        self.assertEqual(fetched["links"], ["4_foto_vs_realita", "hook_1"])

        # Interconnections list
        conns = self.storage.get_interconnections()
        self.assertEqual(len(conns), 1)
        self.assertEqual(conns[0]["links"], ["4_foto_vs_realita", "hook_1"])

        # Delete
        deleted = self.storage.delete_post(post_id)
        self.assertTrue(deleted)
        self.assertIsNone(self.storage.get_post(post_id))

    def test_brand_files_and_bundle_export(self):
        self.storage.save_brand_file("identity", {"brand": "Alpha Vision", "website": "alphavision.com"}, "# Alpha Vision Filozofie")
        knowledge = self.storage.get_brand_knowledge()
        self.assertIn("identity", knowledge)
        self.assertEqual(knowledge["identity"]["meta"]["brand"], "Alpha Vision")

        # Master prompt uses dynamic brand
        prompt = self.ai_engine.generate_master_system_prompt()
        self.assertIn("ALPHA VISION", prompt)
        self.assertIn("ZLATÉ PRAVIDLO", prompt)

        # Context bundle
        bundle = self.ai_engine.export_context_bundle_markdown()
        self.assertIn("Alpha Vision", bundle)
        self.assertIn("alphavision.com", bundle)

if __name__ == "__main__":
    unittest.main()

