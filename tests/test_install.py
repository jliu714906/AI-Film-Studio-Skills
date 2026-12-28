import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import install as i


class Installer(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / '测试 project'
        self.root.mkdir()
        self.dest = self.root/'.agents/skills'

    def cycle(self, host):
        dest = self.root/i.HOSTS[host]/'skills'
        dest.mkdir(parents=True)
        (dest/'other').write_text('keep')
        for action in ('plan', 'install', 'install', 'verify', 'update', 'verify'):
            i.run(self.root, 'auto', action)
        self.assertEqual(len(list(dest.glob('*/SKILL.md'))), 29)
        i.run(self.root, host, 'uninstall')
        self.assertEqual(list(dest.iterdir()), [dest/'other'])

    def test_codex(self): self.cycle('codex')
    def test_claude(self): self.cycle('claude')
    def test_gemini(self): self.cycle('gemini')
    def test_cursor(self): self.cycle('cursor')
    def test_copilot(self): self.cycle('copilot')

    def test_ambiguous(self):
        for host in ('codex','claude'):
            (self.root/i.HOSTS[host]).mkdir()
        with self.assertRaises(ValueError):
            i.run(self.root, 'auto', 'install')

    def test_manual(self):
        (self.dest/'film-director').mkdir(parents=True)
        with self.assertRaises(ValueError):
            i.run(self.root, 'auto', 'install')
        self.assertEqual(len(list(self.dest.iterdir())), 1)

    def test_modified(self):
        i.run(self.root, 'codex', 'install')
        (self.dest/'film-director/local').touch()
        for action in ('update', 'verify', 'uninstall'):
            with self.assertRaises(ValueError):
                i.run(self.root, 'auto', action)
        self.assertTrue((self.dest/'film-director/local').exists())

    def test_rollback(self):
        i.run(self.root, 'codex', 'install')
        original = Path.rename
        def fail(path, target):
            if path.parent.name == 'new' and path.name == 'film-director':
                raise OSError('test')
            return original(path, target)
        with patch.object(Path, 'rename', fail), self.assertRaises(OSError):
            i.run(self.root, 'codex', 'update')
        i.run(self.root, 'codex', 'verify')
