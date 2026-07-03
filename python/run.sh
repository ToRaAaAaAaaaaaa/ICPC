#!/bin/sh
# ジャッジ忠実: PyPy + 標準ライブラリのみ（DOMjudge と同等）。
# 使い方: コンテストサイトから samples-<問題> をダウンロードして、この問題フォルダに
#         置いてから ./run.sh を実行（例: icpc2026/python/P/samples-P/ に 1.in, 1.ans ...）。
# 中身が N.in / N.ans なので、.ans を .out に変換した .tests-oj/ を作って oj t に渡す。
d="$(cd "$(dirname "$0")" && pwd)"
cd "$d" || exit 1
X="$(basename "$d")"
S="samples-$X"
if [ ! -d "$S" ]; then
  S="$(ls -d samples-* 2>/dev/null | head -1)"   # 名前違いでも samples-* があれば拾う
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
oj t -c "uv run --python pypy python main.py" -d ./.tests-oj/
