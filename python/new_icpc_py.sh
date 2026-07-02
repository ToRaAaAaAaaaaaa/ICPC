#!/bin/sh
# usage: ./new_icpc_py.sh <contest> <letter>   例: ./new_icpc_py.sh icpc2026 m
# 統合テンプレ + run.sh + run_local.sh + tests/ を生成（既存は上書きしない）。
# マスターは icpc2026/python/{main.py,run.sh,run_local.sh}。
base="$HOME/Library/Preferences/atcoder-cli-nodejs"
master="$base/icpc2026/python"
contest="$1"; x="$2"
[ -z "$contest" ] || [ -z "$x" ] && { echo "usage: ./new_icpc_py.sh <contest> <letter>"; exit 1; }
dir="$base/$contest/python/$x"
[ -d "$dir" ] && { echo "exists (skip): $dir"; exit 0; }
mkdir -p "$dir/tests"
: > "$dir/tests/sample-1.in"
: > "$dir/tests/sample-1.out"
sed "s#__DIR__#$dir#g" "$master/main.py" > "$dir/main.py"
cp "$master/run.sh" "$master/run_local.sh" "$dir/"
chmod +x "$dir/run.sh" "$dir/run_local.sh"
echo "created: $dir"
