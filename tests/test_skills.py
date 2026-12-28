import unittest,re
from pathlib import Path
S=Path(__file__).resolve().parents[1]/'.agents/skills'
class Skills(unittest.TestCase):
 def test_count(self): self.assertEqual(len(list(S.glob('*/SKILL.md'))),29)
 def test_metadata(self):
  for f in S.glob('*/SKILL.md'):
   self.assertTrue(f.read_text(encoding='utf-8').startswith('---\nname: '+f.parent.name+'\ndescription:'))
 def test_manual(self): self.assertIn('仅收到明确更新指令', (S/'ai-film-studio/SKILL.md').read_text(encoding='utf-8'))
 def test_sources(self): self.assertEqual((S/'ai-film-studio/references/learning-sources.md').read_text(encoding='utf-8').count('https://'),3)
 def test_roles(self):
  for f in S.glob('film-*/SKILL.md'): self.assertIn(f.parent.name,(S/'ai-film-studio/references/roles.md').read_text(encoding='utf-8'))
