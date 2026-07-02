#!/bin/sh
# usage: ./new.sh <python|cpp> <letter>     例: ./new.sh cpp m
# 既存フォルダは上書きしない（作業を保護）。無ければマスターテンプレから生成する。
lang="$1"
x="$2"
root="$HOME/Library/Preferences/atcoder-cli-nodejs/icpc2026"

case "$lang" in
  python) ext=py ;;
  cpp)    ext=cpp ;;
  *) echo "usage: ./new.sh <python|cpp> <letter>"; exit 1 ;;
esac

if [ -z "$x" ]; then
  echo "usage: ./new.sh <python|cpp> <letter>"; exit 1
fi

base="$root/$lang/$x"
if [ -d "$base" ]; then
  echo "exists (skip): $base"
  exit 0
fi

mkdir -p "$base/tests"
sed "s/<X>/$x/g" "$root/$lang/main.$ext" > "$base/main.$ext"
echo "created: $base"
