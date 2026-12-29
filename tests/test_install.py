import io
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import install as i
import setup_project


class Installer(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / '测试 project'
        self.root.mkdir()
        self.dest = self.root/'.agents/skills'
        stdout = patch('sys.stdout', new_callable=io.StringIO)
        self.output = stdout.start()
        self.addCleanup(stdout.stop)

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
        self.assertEqual(list(self.dest.parent.glob('.film-*')), [])

    def test_interrupted_uninstall_restores_backup(self):
        i.run(self.root, 'codex', 'install')
        original = Path.rename

        def interrupt(path, target):
            original(path, target)
            if path.parent == self.dest and path.name == i.MARKER:
                raise KeyboardInterrupt

        with patch.object(Path, 'rename', interrupt), self.assertRaises(KeyboardInterrupt):
            i.run(self.root, 'auto', 'uninstall')
        i.run(self.root, 'auto', 'verify')

    def test_save_during_update_is_preserved(self):
        i.run(self.root, 'codex', 'install')
        original = Path.rename
        edited = self.dest/'film-director'/'SKILL.md'

        def save(path, target):
            if path == edited.parent:
                edited.write_text('saved during update', encoding='utf8')
            return original(path, target)

        with patch.object(Path, 'rename', save), self.assertRaisesRegex(ValueError, '~ SKILL'):
            i.run(self.root, 'auto', 'update')
        self.assertEqual(edited.read_text(encoding='utf8'), 'saved during update')
        self.assertTrue((self.dest/i.MARKER).is_file())

    def test_plan_and_cancel_are_read_only(self):
        self.assertEqual(i.run(self.root, 'codex', 'plan'), 'install')
        answers = [f'"{self.root}"', 'codex', '', 'n']
        with patch('builtins.input', side_effect=answers):
            setup_project.main()
        self.assertEqual(list(self.root.iterdir()), [])

    def test_interactive_upgrade_and_verification(self):
        source = self.root.parent/'previous'
        shutil.copytree(i.SOURCE, source)
        director = Path('film-director/SKILL.md')
        with (source/director).open('a', encoding='utf8') as f:
            f.write('\nold version')
        with patch.object(i, 'SOURCE', source), patch.object(i, 'VERSION', '2.2'):
            i.run(self.root, 'codex', 'install')
        self.assertEqual(i.run(self.root, 'auto', 'plan'), 'update')
        with self.assertRaises(ValueError):
            i.run(self.root, 'auto', 'verify')
        with patch('builtins.input', side_effect=[str(self.root), '', '', 'y']):
            setup_project.main()
        self.assertIn('Verified.', self.output.getvalue())
        self.assertEqual((self.dest/director).read_bytes(), (i.SOURCE/director).read_bytes())
        self.assertEqual(i.run(self.root, 'auto', 'plan'), 'verify')
        with patch('builtins.input', side_effect=[str(self.root), '', '']):
            setup_project.main()
        self.assertIn('verify OK', self.output.getvalue())

    def test_only_source_caches_are_ignored(self):
        source = self.root.parent/'source'
        shutil.copytree(i.SOURCE, source)
        scripts = Path('ai-film-studio/scripts')
        cache = scripts/'__pycache__'
        (source/cache).mkdir(exist_ok=True)
        (source/cache/'local.pyc').touch()
        (source/scripts/'local.pyo').touch()
        with patch.object(i, 'SOURCE', source):
            i.run(self.root, 'codex', 'install')
        i.run(self.root, 'codex', 'verify')
        self.assertFalse((self.dest/cache).exists())
        self.assertFalse((self.dest/scripts/'local.pyo').exists())
        (self.dest/cache).mkdir()
        with self.assertRaisesRegex(ValueError, '__pycache__'):
            i.run(self.root, 'codex', 'uninstall')
        self.assertTrue((self.dest/cache).exists())

    def test_differences_are_identified(self):
        i.run(self.root, 'codex', 'install')
        studio = self.dest/'ai-film-studio'
        (studio/'SKILL.md').write_text('edited', encoding='utf8')
        (studio/'references/roles.md').unlink()
        (studio/'my-notes').touch()
        with self.assertRaises(ValueError) as error:
            i.run(self.root, 'codex', 'update')
        for change in ('~ SKILL.md', '- references/roles.md', '+ my-notes'):
            self.assertIn(change, str(error.exception))

    def test_invalid_installation_record(self):
        i.run(self.root, 'codex', 'install')
        marker = self.dest/i.MARKER
        record = json.loads(marker.read_text(encoding='utf8'))
        record['files']['film-director'] = None
        marker.write_text(json.dumps(record), encoding='utf8')
        with self.assertRaisesRegex(ValueError, 'Invalid installation record'):
            i.run(self.root, 'auto', 'uninstall')
        self.assertTrue((self.dest/'film-director/SKILL.md').is_file())

    def test_linked_target_refused(self):
        other = self.root.parent/'other'
        other.mkdir()
        try:
            self.dest.parent.symlink_to(other, target_is_directory=True)
        except OSError as exc:
            self.skipTest(f'Symlinks unavailable: {exc}')
        with self.assertRaisesRegex(ValueError, 'Linked path'):
            i.run(self.root, 'codex', 'install')
        self.assertEqual(list(other.iterdir()), [])
