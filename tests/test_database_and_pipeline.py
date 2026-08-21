"""
Tests for SQLite database and 6-Pillar Content Creator Pipeline.
"""
import unittest
import tempfile
import shutil
from pathlib import Path
from engine.db import Database
from engine.pipeline import ContentPipeline

class TestDatabaseAndPipeline(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.mkdtemp()
        self.db_path = Path(self.test_dir) / "test_planner.db"
        self.db = Database(db_path=self.db_path)

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_database_initialization_and_seed(self):
        posts = self.db.get_all_posts()
        self.assertGreaterEqual(len(posts), 3)

    def test_post_creation_and_update(self):
        new_post = {
            "title": "Nový příběh ze svatby",
            "status": "draft",
            "category": "story",
            "target_date": "2026-09-01",
            "pillar_story": "Pršelo celé odpoledne.",
            "pillar_emotion": "Báli se, že svatba bude zkažená.",
            "pillar_insight": "Nejkrásnější emoce vznikly pod jedním deštníkem.",
            "pillar_visual": "Výsledná fotografie: Pár v dešti",
            "pillar_brand": "V naší práci miluji zachycovat nefalšovanou radost.",
            "pillar_web": "mojeznacka.cz",
            "links": ["5_pribeh_cloveka", "hook_2"]
        }
        post_id = self.db.save_post(new_post)
        self.assertIsNotNone(post_id)

        fetched = self.db.get_post_by_id(post_id)
        self.assertEqual(fetched["title"], "Nový příběh ze svatby")
        self.assertIn("Pršelo celé odpoledne.", fetched["full_post_text"])
        self.assertIn("hook_2", fetched["links"])

        # Update status
        self.db.update_post_status(post_id, "ready")
        updated = self.db.get_post_by_id(post_id)
        self.assertEqual(updated["status"], "ready")

        # Delete
        self.assertTrue(self.db.delete_post(post_id))
        self.assertIsNone(self.db.get_post_by_id(post_id))

    def test_pipeline_assembly_and_balance(self):
        story = "Včera jsem našel starou fotku."
        emotion = "Chtěl jsem ji smazat, protože byla neostrá."
        insight = "Až dnes vidím, že ostrost neznamená nic proti vzpomínce."
        brand = "Naši tvorbu stavíme na paměti."
        web = "mojeznacka.cz"

        assembled = ContentPipeline.assemble_post(story, emotion, insight, brand, web)
        self.assertIn("Včera jsem našel starou fotku.", assembled)
        self.assertIn("mojeznacka.cz", assembled)

        val_part = f"{story} {emotion} {insight}"
        brand_part = f"{brand} {web}"
        pct_val, pct_brand = ContentPipeline.calculate_balance_ratio(val_part, brand_part)
        self.assertGreaterEqual(pct_val, 60)

    def test_settings_persistence(self):
        self.db.set_setting("theme", "light")
        self.assertEqual(self.db.get_setting("theme"), "light")
        self.db.set_setting("theme", "dark")
        self.assertEqual(self.db.get_setting("theme"), "dark")

if __name__ == "__main__":
    unittest.main()

