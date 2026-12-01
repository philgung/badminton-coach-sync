import importlib
import json
import os
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch


with patch.dict(os.environ, {"NOTION_TOKEN": "test-token", "NOTION_PAGE_IDS": "first,second"}):
    sync_coach = importlib.import_module("sync_coach")

ROOT = Path(__file__).resolve().parents[1]


class GenerateKnowledgeFileTests(unittest.TestCase):
    def test_generates_knowledge_file_from_notion(self):
        knowledge = {"first": "\n## Tactique\nConseil A\n", "second": "\n## Appuis\nConseil B\n"}
        with tempfile.TemporaryDirectory() as temporary_directory:
            output_file = Path(temporary_directory) / "knowledge" / "connaissances.md"
            with patch.object(sync_coach, "OUTPUT_FILE", str(output_file)), \
                    patch.object(sync_coach, "ROOT_IDS", ["first", "second"]), \
                    patch.object(sync_coach, "extract_any_target", side_effect=knowledge.get) as extract, \
                    patch("builtins.print"):
                sync_coach.generate_knowledge_file()

            generated = output_file.read_text(encoding="utf-8")

        self.assertEqual(extract.call_count, 2)
        self.assertTrue(generated.startswith("<!-- last_synced:"))
        self.assertIn("# Base de Connaissances Badminton (Source : Notion)", generated)
        self.assertTrue(generated.endswith(knowledge["first"] + "\n" + knowledge["second"]))


class PluginStructureTests(unittest.TestCase):
    def test_manifest_is_valid(self):
        manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["name"], "badminton-coach")

    def test_skills_are_declared_and_reference_knowledge(self):
        for name in ("badminton-coach", "badminton-analyste"):
            skill = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertTrue(skill.startswith("---\n"))
            self.assertIn(f"name: {name}\n", skill)
            self.assertIn("description:", skill)
            self.assertIn("${CLAUDE_PLUGIN_ROOT}/knowledge/connaissances.md", skill)
            self.assertIn("${CLAUDE_PLUGIN_ROOT}/knowledge/badminton-base-connaissances.md", skill)
        self.assertTrue((ROOT / "knowledge" / "connaissances.md").is_file())
        self.assertTrue((ROOT / "knowledge" / "badminton-base-connaissances.md").is_file())


class PackagePluginTests(unittest.TestCase):
    def test_archive_contains_plugin_at_root(self):
        import package_plugin
        with tempfile.TemporaryDirectory() as directory:
            archive_file = Path(directory) / "plugin.zip"
            package_plugin.build_archive(ROOT, archive_file)
            with zipfile.ZipFile(archive_file) as archive:
                names = set(archive.namelist())
        self.assertIn(".claude-plugin/plugin.json", names)
        self.assertIn("skills/badminton-coach/SKILL.md", names)
        self.assertIn("skills/badminton-analyste/SKILL.md", names)
        self.assertIn("knowledge/connaissances.md", names)
        self.assertIn("knowledge/badminton-base-connaissances.md", names)
        self.assertFalse(any(n.startswith(("tests/", ".env", "sync_coach")) for n in names))


if __name__ == "__main__":
    unittest.main()
