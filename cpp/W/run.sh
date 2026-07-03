#!/bin/sh
# C++: コンパイル → samples-<問題>/ (N.in/N.ans) を .tests-oj/ に変換 → oj t で照合。
# 使い方: samples-<問題> をこの問題フォルダに置いてから ./run.sh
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
# 本番ジャッジは g++13 -std=gnu++20 -O2 -static（mac では -static 不可のため外している）
g++ -std=gnu++20 -O2 -I "$d/../include" -o "$d/a.out" "$d/main.cpp" && oj t -c "$d/a.out" -d ./.tests-oj/
