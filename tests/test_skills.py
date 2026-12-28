import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents/skills"
MAIN = SKILLS / "ai-film-studio"
REF = MAIN / "references"
MANUAL = {"film-" + name for name in ("research", "case-study", "knowledge-base",
                                       "training", "evaluation", "skill-evolution")}


class Skills(unittest.TestCase):
    def setUp(self):
        self.docs = {f.parent.name: f.read_text(encoding="utf-8")
                     for f in SKILLS.glob("*/SKILL.md")}

    def test_count(self):
        self.assertEqual(len(self.docs), 29)
        self.assertTrue(MANUAL <= self.docs.keys())

    def test_metadata(self):
        for name, doc in self.docs.items():
            with self.subTest(name=name):
                self.assertRegex(name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
                self.assertLessEqual(len(name), 64)
                header = doc.split("---\n", 2)[1]
                key, description = header.splitlines()
                self.assertEqual(key, "name: " + name)
                self.assertTrue(description.startswith("description: "))
                # This repository uses a JSON-compatible quoted YAML scalar.
                value = json.loads(description[len("description: "):])
                self.assertTrue(1 <= len(value.strip()) <= 1024)
                self.assertIn("## English", doc)

    def test_manual(self):
        self.assertIn("仅收到明确更新指令", self.docs["ai-film-studio"])
        for name in MANUAL:
            self.assertIn("仅在用户明确要求", self.docs[name])
            self.assertIn("不启动定时任务", self.docs[name])

    def test_sources(self):
        index = (REF/"learning-sources.md").read_text(encoding="utf-8")
        for i in range(1, 4):
            self.assertRegex(index, rf"S{i}.*https://")
        for chapter, prefix, count in [("story", "N", 8), ("visual", "V", 9),
                                       ("generation", "M", 4), ("post", "K", 9),
                                       ("production", "B", 8)]:
            name = chapter + "-craft.md"
            self.assertIn(name, index)
            self.assertIn(name, self.docs["ai-film-studio"])
            chapter_text = (REF/name).read_text(encoding="utf-8")
            for i in range(1, count + 1):
                self.assertRegex(chapter_text, rf"\b{prefix}{i}\b.*https://")

    def test_roles(self):
        roster = (REF/"roles.md").read_text(encoding="utf-8")
        chat = (ROOT/"CHAT.md").read_text(encoding="utf-8")
        self.assertEqual(set(re.findall(r"`(film-[a-z-]+)`", roster)),
                         set(self.docs) - {"ai-film-studio"})
        for name, doc in self.docs.items():
            with self.subTest(role=name):
                self.assertIn(name, chat)
                if name != "ai-film-studio" and name not in MANUAL:
                    self.assertIn("-craft.md", doc)
                    self.assertIn("## 示例", doc)
                    self.assertIn("## 交接", doc)

    def test_relative_links(self):
        for path in SKILLS.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if "://" not in link:
                    destination = (path.parent / link.split("#")[0]).resolve()
                    self.assertIn(SKILLS, destination.parents, path)
                    self.assertTrue(destination.is_file(), (path, link))
