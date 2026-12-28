"""Interactive entry point for local projects."""

import sys
from pathlib import Path
from install import HOSTS, choose, run

if __name__ == '__main__':
    try:
        raw = input('项目路径 / Existing project folder: ').strip().strip('"')
        if not raw:
            raise ValueError('Missing project path')
        project = Path(raw).expanduser().resolve()
        try:
            host = choose(project, 'auto')
        except ValueError:
            host = input(' / '.join(HOSTS) + ': ').strip().lower()
        if host not in HOSTS:
            raise ValueError('Unknown host')
        action = input('install [Enter] / verify / update / uninstall: ').strip() or 'install'
        if action not in ('install','verify','update','uninstall'):
            raise ValueError('Unknown action')
        print(action, host, project/HOSTS[host]/'skills')
        if input('确认 / Continue? [y/N] ').lower() == 'y':
            run(project, host, action)
            print('OK')
    except (ValueError, OSError) as error:
        sys.exit(f'Stopped: {error}')
