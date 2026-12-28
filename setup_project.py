"""Interactive entry point for local projects."""

import sys
from pathlib import Path
from install import ACTIONS, HOSTS, VERSION, choose, run


def main():
    print(f'AI 影视工作室 / AI Film Studio v{VERSION}')
    raw = input('项目路径 / Existing project folder: ').strip()
    if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in ("'", '"'):
        raw = raw[1:-1]
    if not raw.strip():
        raise ValueError('Missing project path')
    project = Path(raw).expanduser().resolve()
    if not project.is_dir():
        raise ValueError(f'Project not found: {project}')
    try:
        default = choose(project, 'auto')
    except ValueError:
        default = ''
    hint = f' [{default}]' if default else ''
    host = input(' / '.join(HOSTS) + hint + ': ').strip().lower() or default
    if host not in HOSTS:
        raise ValueError('Unknown host')

    suggested = run(project, host, 'plan')
    print('plan 预检 / install 安装 / verify 校验 / update 更新 / uninstall 卸载')
    action = input(f'操作 / Action [{suggested}]: ').strip().lower() or suggested
    if action not in ACTIONS:
        raise ValueError('Unknown action')
    if action == 'plan':
        return
    if action != 'verify':
        print(action, host, project/HOSTS[host]/'skills')
        if input('确认 / Continue? [y/N] ').strip().lower() != 'y':
            print('已取消 / Cancelled')
            return
    run(project, host, action, quiet=True)
    if action in ('install', 'update'):
        run(project, host, 'verify', quiet=True)
        print('校验通过，请重新打开项目 / Verified. Reopen the project.')
    else:
        print(action, 'OK')


if __name__ == '__main__':
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        sys.exit('\n已取消 / Cancelled')
    except (ValueError, OSError) as error:
        sys.exit(f'Stopped: {error}')
