#!/bin/sh
# usage: ./new_icpc.sh <問題記号> [<問題記号>...]   例: ./new_icpc.sh P Q R
# icpc2026/python/<X> と icpc2026/cpp/<X> を生成（既存は上書きしない）。
# tests/ は作らない: サンプルはコンテストサイトから samples-<X>/ をダウンロードして
# 各問題フォルダに置く（中身は N.in / N.ans。run.sh が自動変換して oj で照合）。
root="$(cd "$(dirname "$0")" && pwd)"
[ -z "$1" ] && { echo "usage: ./new_icpc.sh <問題記号> [<問題記号>...]"; exit 1; }
for x in "$@"; do
  # python
  d="$root/python/$x"
  if [ -d "$d" ]; then
    echo "exists (skip): $d"
  else
    mkdir -p "$d"
    sed "s#__DIR__#$d#g" "$root/python/main.py" > "$d/main.py"
    cp "$root/python/run.sh" "$root/python/run_local.sh" "$d/"
    chmod +x "$d/run.sh" "$d/run_local.sh"
    echo "created: $d"
  fi
  # cpp
  d="$root/cpp/$x"
  if [ -d "$d" ]; then
    echo "exists (skip): $d"
  else
    mkdir -p "$d"
    sed "s/<X>/$x/g" "$root/cpp/main.cpp" > "$d/main.cpp"
    cp "$root/cpp/run.sh" "$d/run.sh"
    chmod +x "$d/run.sh"
    echo "created: $d"
  fi
done
