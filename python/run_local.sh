#!/bin/sh
# ローカル利便版: PyPy + sortedcontainers + ac-library-python(移植版)。
# ⚠ これらは本番 DOMjudge に無いので提出コードでは使えない。
#   - ACL: 提出前に `python -m atcoder main.py -o submit.py` で1ファイルに埋め込む
#   - sortedcontainers: 自前実装か回避
# samples-<問題>/ (N.in/N.ans) を .tests-oj/ に変換して oj t に渡す（run.sh と同じ）。
d="$(cd "$(dirname "$0")" && pwd)"
cd "$d" || exit 1
X="$(basename "$d")"
S="samples-$X"
if [ ! -d "$S" ]; then
  S="$(ls -d samples-* 2>/dev/null | head -1)"
fi
if [ -z "$S" ] || [ ! -d "$S" ]; then
  echo "samples フォルダが見つかりません。ダウンロードしてここに置いてください: $d/samples-$X/" >&2
  exit 1
fi
rm -rf .tests-oj
mkdir -p .tests-oj
for f in "$S"/*.in; do
  [ -e "$f" ] || { echo "$S に .in がありません" >&2; exit 1; }
  b="$(basename "$f" .in)"
  cp "$f" ".tests-oj/$b.in"
  if   [ -f "$S/$b.ans" ]; then cp "$S/$b.ans" ".tests-oj/$b.out"
  elif [ -f "$S/$b.out" ]; then cp "$S/$b.out" ".tests-oj/$b.out"
  else echo "警告: $b.ans が見つかりません（$b.in はスキップ）" >&2; rm -f ".tests-oj/$b.in"
  fi
done
oj t -c "uv run --python pypy --with sortedcontainers --with 'git+https://github.com/not522/ac-library-python' python main.py" -d ./.tests-oj/
