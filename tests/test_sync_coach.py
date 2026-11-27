import importlib
import os
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


with patch.dict(os.environ, {"NOTION_TOKEN": "test-token", "NOTION_PAGE_IDS": "first,second"}):
    sync_coach = importlib.import_module("sync_coach")


class GenerateSkillFileTests(unittest.TestCase):
    def test_generates_coach_analyst_skill_with_notion_knowledge(self):
        knowledge = {"first": "\n## Tactique\nConseil A\n", "second": "\n## Appuis\nConseil B\n"}
        with tempfile.TemporaryDirectory() as temporary_directory:
            output_file = Path(temporary_directory) / "skills.md"
            with patch.object(sync_coach, "OUTPUT_FILE", str(output_file)), \
                    patch.object(sync_coach, "ROOT_IDS", ["first", "second"]), \
                    patch.object(sync_coach, "extract_any_target", side_effect=knowledge.get) as extract, \
                    patch("builtins.print"):
                sync_coach.generate_skill_file()

            generated = output_file.read_text(encoding="utf-8")

        self.assertEqual(extract.call_count, 2)
        self.assertIn("name: badminton-super-coach-analyst", generated)
        self.assertIn("## Contexte et analyse des situations", generated)
        self.assertIn("## Progression du joueur", generated)
        self.assertIn("Pour une séance demandée", generated)
        self.assertIn("recherche sur Internet lorsque l'outil utilisé le permet", generated)
        self.assertIn("Cite les sources Internet réellement consultées avec des liens", generated)
        self.assertIn("Si la recherche Internet n'est pas disponible", generated)
        self.assertTrue(generated.endswith(knowledge["first"] + "\n" + knowledge["second"]))

        checked_in = (Path(__file__).resolve().parents[1] / "output" / "skills.md").read_text(encoding="utf-8")
        generated_header = generated.split("# Base de Connaissances Badminton (Source : Notion)", 1)[0]
        checked_in_header = checked_in.split("# Base de Connaissances Badminton (Source : Notion)", 1)[0]
        normalize_timestamp = lambda header: re.sub(r'last_synced: "[^"]+"', 'last_synced: "<date>"', header)
        self.assertEqual(normalize_timestamp(generated_header), normalize_timestamp(checked_in_header))


if __name__ == "__main__":
    unittest.main()
