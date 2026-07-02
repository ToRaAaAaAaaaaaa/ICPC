#!/bin/sh
# ジャッジ忠実: PyPy + 標準ライブラリのみ（DOMjudge 環境と同等）。
# sortedcontainers / ACL が要る時は ./run_local.sh を使う。
d="$(cd "$(dirname "$0")" && pwd)"
cd "$d" && oj t -c "uv run --python pypy python main.py" -d ./tests/
