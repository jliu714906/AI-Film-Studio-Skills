#!/bin/sh
cd "$(dirname "$0")" || exit 1
if ! command -v python3 >/dev/null 2>&1; then
    echo "请先安装 Python 3.9+ / Install Python 3.9+ first." >&2
    exit 1
fi
exec python3 -B setup_project.py
