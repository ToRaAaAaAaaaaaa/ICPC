# ICPC2026 国内予選 環境

**本番: 2026/7/3(金) 16:30–19:30 / DOMjudge / 難易度順 / 1チーム3名・計算機1台**

問題は **P Q R S T U V W** の8つ。サンプルはコンテストサイトから **`samples-<問題>`**（中身は `N.in` / `N.ans`）をダウンロードして各問題フォルダに置く。`run.sh` が `.ans` → `.out` 変換を自動でやって `oj` で照合する。

## ⚠ 本番の重要制約（必読）
- **提出はソースのみ、ジャッジ環境で実行。ジャッジに無いライブラリは使用不可。**
  Python は**標準ライブラリのみ（PyPy 3.11.11）**。→ `sortedcontainers` も `ac-library-python` も**そのままでは提出不可**。
  - ACL移植版を使うなら提出前に `uv run python -m atcoder main.py -o submit.py` で**1ファイルに埋め込む**。import は `from atcoder.dsu import DSU` の形。
  - `sortedcontainers` は自前実装か回避。
- **競技中は生成AI（Copilot/ChatGPT/Claude 等）禁止。**
- C++: ジャッジは g++13 `-std=gnu++20 -O2 -static`。終了コード0必須・stdin/stdout・stderr無視・ファイルI/O禁止。

## 構成
```
icpc2026/
├── judging-notes-ja.pdf          # 審判仕様
├── new_icpc.sh                   # 問題追加: ./new_icpc.sh <記号>...（python/cpp 両方生成）
├── python/  P…W/                 # main.py(統合テンプレ) + run.sh + run_local.sh
│   └── (マスター: main.py, run.sh, run_local.sh)
└── cpp/     P…W/                 # main.cpp + run.sh（bits/stdc++.h シム同梱）
```
※ `tests/` は無し。**ダウンロードした `samples-<問題>/` を問題フォルダ直下に置く**のが前提。

## 使い方（Python / C++ 共通の流れ）
1. コンテストサイトから `samples-P` 等を落として問題フォルダに置く
   （例: `icpc2026/python/P/samples-P/1.in, 1.ans`）。
2. その問題フォルダで **`./run.sh`**
   - `samples-<問題>/` の `N.in`/`N.ans` を `.tests-oj/`（oj 形式 `N.in`/`N.out`）に自動変換して照合。
   - フォルダ名が違っても `samples-*` があれば拾う。
   - **Python**: PyPy＋標準ライブラリのみ（本番同等）。ライブラリが要る時だけ `./run_local.sh`。
   - **C++**: コンパイル（`-I ../include` シム付き）→ 照合まで一発。コンパイルのみのコマンドは main.cpp 末尾コメントに記載。
3. テンプレ同梱（Python）: `nexts(n)`/`nextstr(n)`, `data`, `BinarySearch`, `BFS`, `Graph`(add/bfs/dfs), `output/Yes/No/Print`, `OR/AND/XOR`。
4. 問題追加: `./new_icpc.sh X`（python/cpp 両方作る。既存は上書きしない）。

## メモ
- `oj` が PATH に無ければフルパス: `/Users/tora/Library/Python/3.9/bin/oj`
- 初回 `uv run --python pypy` は PyPy を取得（要ネット、**本番前に一度 run.sh を実行して温めておく**）。
- `.tests-oj/` は run.sh が毎回作り直す一時フォルダ（git 対象外）。
