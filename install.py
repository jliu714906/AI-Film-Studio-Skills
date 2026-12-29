"""AI Film Studio project installer. Python 3.9+, standard library only."""
import argparse
import hashlib
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

VERSION = '2.3'
ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / '.agents/skills'
HOSTS = dict(codex='.agents', claude='.claude', gemini='.gemini',
             copilot='.github', cursor='.cursor')
MARKER = '.ai-film-studio.json'
ACTIONS = ('plan', 'install', 'verify', 'update', 'uninstall')
IGNORE_CACHE = shutil.ignore_patterns('__pycache__', '*.pyc', '*.pyo')


def require(ok, message):
    if not ok:
        raise ValueError(str(message))


def normal(path):
    require(not path.is_symlink() and not (
        os.name == 'nt' and path.exists() and
        getattr(path.lstat(), 'st_file_attributes', 0) & 1024),
        f'Linked path refused: {path}')


def digest(folder, *, source=False):
    """Ignore build caches only in the distribution. Preserve all project edits."""
    normal(folder)
    require(folder.is_dir(), f'Missing directory: {folder}')
    hashes = {}

    def visit(directory):
        # iterdir raises on unreadable directories instead of silently skipping files.
        for f in sorted(directory.iterdir()):
            if source and IGNORE_CACHE(directory, [f.name]):
                continue
            normal(f)
            key = f.relative_to(folder).as_posix()
            if f.is_dir():
                hashes[key + '/'] = None
                visit(f)
            else:
                require(f.is_file(), f'Unsupported file: {f}')
                hashes[key] = hashlib.sha256(f.read_bytes()).hexdigest()

    visit(folder)
    return hashes


def check_local(folder, recorded):
    require(isinstance(recorded, dict), f'Invalid installation record for {folder}')
    actual = digest(folder)
    changes = []
    for key in sorted(actual.keys() | recorded.keys()):
        if key not in recorded:
            changes.append(f'+ {key}')
        elif key not in actual:
            changes.append(f'- {key}')
        elif actual[key] != recorded[key]:
            changes.append(f'~ {key}')
    if changes:
        details = '\n'.join(changes[:10])
        if len(changes) > 10:
            details += f'\n... {len(changes) - 10} more'
        raise ValueError(f'Local changes in {folder} (+ added, - missing, ~ edited)\n'
                         f'{details}\n请先备份并核对差异。Back up local edits before retrying.')


def choose(project, host):
    if host != 'auto':
        require(host in HOSTS, f'Unknown host: {host}')
        return host
    managed = [k for k, v in HOSTS.items() if (project/v/'skills'/MARKER).is_file()]
    found = managed or [k for k, v in HOSTS.items()
                        if (project/v).is_dir() and (k != 'copilot' or
                        (project/v/'skills').is_dir() or
                        (project/v/'copilot-instructions.md').exists())]
    require(len(found) == 1, f'Cannot infer a unique host ({found}). Specify --host.')
    return found[0]


def run(project, host, action, *, quiet=False):
    require(action in ACTIONS, f'Unknown action: {action}')
    require(str(project).strip(), 'Missing project path')
    project = Path(project).expanduser().resolve()
    require(project.is_dir(), f'Project not found: {project}')
    host = choose(project, host)
    target = project / HOSTS[host] / 'skills'
    marker = target / MARKER
    for path in (target.parent, target, marker):
        normal(path)
    require(project != ROOT and SOURCE not in project.parents and project != SOURCE,
            'Choose a separate target project, not the distribution.')
    normal(SOURCE.parent)
    normal(SOURCE)
    names = sorted(f.parent.name for f in SOURCE.glob('*/SKILL.md'))
    require(len(names) == 29 and 'ai-film-studio' in names, 'Incomplete distribution')
    expected = {name: digest(SOURCE/name, source=True) for name in names}
    for name in names:
        require(('\nname: ' + name + '\n') in (SOURCE/name/'SKILL.md').read_text(encoding='utf8'),
                f'Invalid skill: {name}')
    old = None
    if marker.exists():
        require(marker.is_file(), f'Expected installation record: {marker}')
        old = json.loads(marker.read_text(encoding='utf8'))
        require(isinstance(old, dict) and old.get('host') == host and
                isinstance(old.get('version'), str) and old['version'].strip() and
                isinstance(old.get('files'), dict) and set(old['files']) == set(names),
                'Invalid or incompatible installation manifest')
    if action in ('update', 'uninstall', 'verify'):
        require(old, 'No managed installation. Use install for a new target.')
    for name in names:
        dest = target/name
        normal(dest)
        if old:
            check_local(dest, old['files'][name])
        else:
            require(not dest.exists(), f'Existing unmanaged skill: {dest}')
    current = dict(version=VERSION, host=host, files=expected)
    if not quiet:
        print(host, target, len(names), 'skills')
        if old:
            changed = sum(old['files'][name] != expected[name] for name in names)
            print(f"Installed v{old['version']} | Distribution v{VERSION} | "
                  f"{changed} skills differ")
        else:
            print(f'New installation v{VERSION}')
    if action == 'plan':
        if not old:
            return 'install'
        return 'verify' if current == old else 'update'
    if action == 'verify':
        require(current == old, 'Installed copy differs from this distribution. Review before update.')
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
                shutil.copytree(SOURCE/name, new/name, ignore=IGNORE_CACHE)
                require(digest(new/name) == expected[name], f'Copy error: {name}')
            (new/MARKER).write_text(json.dumps(current, indent=2), encoding='utf8')
        if old:
            for name in names + [MARKER]:
                moved.append(name)
                (target/name).rename(backup/name)
            # Catch local saves made after the initial check, while staging the copy.
            for name in names:
                check_local(backup/name, old['files'][name])
            require(json.loads((backup/MARKER).read_text(encoding='utf8')) == old,
                    'Installation record changed during the operation.')
        if action != 'uninstall':
            for name in names + [MARKER]:
                require(not (target/name).exists(), f'Conflict: {name}')
                added.append(name)
                (new/name).rename(target/name)
    except BaseException:
        # A keyboard interrupt may arrive immediately after a successful rename.
        try:
            for name in reversed(added):
                if not (new/name).exists():
                    (target/name).rename(new/name)
            for name in reversed(moved):
                if (backup/name).exists():
                    normal(target/name)
                    require(not (target/name).exists(), f'Rollback conflict: {name}')
                    (backup/name).rename(target/name)
        except BaseException:
            print('Rollback incomplete. Recovery directory:', work, file=sys.stderr)
            raise
        shutil.rmtree(work)
        raise
    shutil.rmtree(work)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('action', choices=ACTIONS)
    cli.add_argument('--project', required=True)
    cli.add_argument('--host', choices=['auto', *HOSTS], default='auto')
    args = cli.parse_args()
    try:
        run(args.project, args.host, args.action)
    except (OSError, ValueError) as exc:
        cli.exit(1, f'Stopped: {exc}\n')
    print(args.action, 'OK')
