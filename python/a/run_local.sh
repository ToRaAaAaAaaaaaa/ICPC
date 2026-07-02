#!/bin/sh
# ローカル利便版: PyPy + sortedcontainers + ac-library-python(移植版) を有効化。
# 注意: これらは本番 DOMjudge には存在しないので提出コードでは使えない。
#   - ACL: 提出前に `python -m atcoder main.py -o submit.py` で1ファイルに埋め込む
#   - sortedcontainers: 自前実装か回避する
d="$(cd "$(dirname "$0")" && pwd)"
cd "$d" && oj t -c "uv run --python pypy --with sortedcontainers --with 'git+https://github.com/not522/ac-library-python' python main.py" -d ./tests/
