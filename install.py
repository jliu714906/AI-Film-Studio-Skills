"""AI Film Studio project installer. Python 3.9+, standard library only."""
import argparse
import hashlib
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

VERSION = '2.2'
ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / '.agents/skills'
HOSTS = dict(codex='.agents', claude='.claude', gemini='.gemini',
             copilot='.github', cursor='.cursor')
MARKER = '.ai-film-studio.json'


def require(ok, message):
    if not ok:
        raise ValueError(str(message))


def normal(path):
    require(not path.is_symlink() and not (
        os.name == 'nt' and path.exists() and
        getattr(path.lstat(), 'st_file_attributes', 0) & 1024),
        f'Linked path refused: {path}')


def digest(folder):
    normal(folder)
    require(folder.is_dir(), f'Missing directory: {folder}')
    hashes = {}
    for f in sorted(folder.rglob('*')):
        normal(f)
        key = f.relative_to(folder).as_posix()
        if f.is_dir():
            hashes[key + '/'] = None
        else:
            require(f.is_file(), f'Unsupported file: {f}')
            hashes[key] = hashlib.sha256(f.read_bytes()).hexdigest()
    return hashes


def choose(project, host):
    if host != 'auto':
        return host
    managed = [k for k, v in HOSTS.items() if (project/v/'skills'/MARKER).is_file()]
    found = managed or [k for k, v in HOSTS.items()
                        if (project/v).is_dir() and (k != 'copilot' or
                        (project/v/'skills').is_dir() or
                        (project/v/'copilot-instructions.md').exists())]
    require(len(found) == 1, f'Cannot infer a unique host ({found}). Specify --host.')
    return found[0]


def run(project, host, action):
    project = Path(project).expanduser().resolve()
    require(project.is_dir(), f'Project not found: {project}')
    host = choose(project, host)
    target = project / HOSTS[host] / 'skills'
    marker = target / MARKER
    for path in (target.parent, target, marker):
        normal(path)
    require(project != ROOT and SOURCE not in project.parents and project != SOURCE,
            'Choose a separate target project, not the distribution.')
    names = sorted(f.parent.name for f in SOURCE.glob('*/SKILL.md'))
    require(len(names) == 29 and 'ai-film-studio' in names, 'Incomplete distribution')
    expected = {name: digest(SOURCE/name) for name in names}
    for name in names:
        require(('\nname: ' + name + '\n') in (SOURCE/name/'SKILL.md').read_text(encoding='utf8'),
                f'Invalid skill: {name}')
    old = None
    if marker.exists():
        old = json.loads(marker.read_text(encoding='utf8'))
        require(isinstance(old, dict) and old.get('host') == host and
                isinstance(old.get('files'), dict) and set(old['files']) == set(names),
                'Invalid or incompatible installation manifest')
    if action in ('update', 'uninstall', 'verify'):
        require(old, 'No managed installation. Use install for a new target.')
    for name in names:
        dest = target/name
        normal(dest)
        if old:
            require(digest(dest) == old['files'][name], f'Local change or missing file: {dest}')
        else:
            require(not dest.exists(), f'Existing unmanaged skill: {dest}')
    print(host, target, len(names), 'skills')
    current = dict(version=VERSION, host=host, files=expected)
    if action == 'plan':
        return
    if action == 'verify':
        require(current == old, 'Installed copy differs from this distribution.')
        return
    if action == 'install' and old:
        require(current == old, 'Use update to change versions.')
        return
    target.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix='.film-', dir=target.parent))
    new, backup = work/'new', work/'backup'
    moved, added = [], []
    try:
        new.mkdir()
        backup.mkdir()
        if action != 'uninstall':
            for name in names:
                shutil.copytree(SOURCE/name, new/name)
                require(digest(new/name) == expected[name], f'Copy error: {name}')
            (new/MARKER).write_text(json.dumps(current, indent=2), encoding='utf8')
        if old:
            for name in names + [MARKER]:
                (target/name).rename(backup/name)
                moved.append(name)
        if action != 'uninstall':
            for name in names + [MARKER]:
                require(not (target/name).exists(), f'Conflict: {name}')
                (new/name).rename(target/name)
                added.append(name)
    except BaseException:
        print('Recovery directory:', work, file=sys.stderr)
        for name in reversed(added):
            (target/name).rename(new/name)
        for name in reversed(moved):
            (backup/name).rename(target/name)
        raise
    shutil.rmtree(work)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('action', choices=['plan', 'install', 'verify', 'update', 'uninstall'])
    cli.add_argument('--project', required=True)
    cli.add_argument('--host', choices=['auto', *HOSTS], default='auto')
    args = cli.parse_args()
    try:
        run(args.project, args.host, args.action)
    except (OSError, ValueError) as exc:
        cli.exit(1, f'Stopped: {exc}\n')
    print(args.action, 'OK')
