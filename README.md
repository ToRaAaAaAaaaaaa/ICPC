# ICPC2026 国内予選 環境

**本番: 2026/7/3(金) 16:30–19:30 / DOMjudge / 9問以上・難易度順 / 1チーム3名・計算機1台**

Python はあなたのテンプレと相方の AtcoderUV を **uv 軸で統合**。C++ は従来どおり（別方式）。

## ⚠ 本番の重要制約（必読）
- **提出はソースのみ、ジャッジ環境で実行。ジャッジに無いライブラリは使用不可。**
  Python は**標準ライブラリのみ（PyPy 3.11.11）**。→ `sortedcontainers` も `ac-library-python` も**そのままでは提出不可**。
  - ACL移植版を使うなら提出前に `uv run python -m atcoder main.py -o submit.py` で**1ファイルに埋め込む**。import は `from atcoder.dsu import DSU` の形。
  - `sortedcontainers` は自前実装か回避。
- **競技中は生成AI（Copilot/ChatGPT/Claude 等）禁止。** 準備は本番前に完結させること（当日は相談不可）。
- マシンへのファイル/ソフトの**事前ロードは許可**。紙資料の持込も可。
- C++: ジャッジは g++13 `-std=gnu++20 -O2 -static`。終了コード0必須・stdin/stdout・stderr無視・ファイルI/O禁止。

## 構成
```
icpc2026/
├── judging-notes-ja.pdf          # 審判仕様
├── python/  a…l/                 # main.py(統合テンプレ) + run.sh + run_local.sh + tests/
│   └── (マスター: main.py, run.sh, run_local.sh, new_icpc_py.sh)
└── cpp/     a…l/                 # main.cpp + tests/（従来方式・無変更）
```

## Python の使い方
1. `tests/` に `sample-1.in` / `sample-1.out`（連番）を貼る。
2. 実行（PyPy・oj で照合）:
   - **`./run.sh`** … 本番同等（PyPy＋標準ライブラリのみ）。**まずこれで通す**。不使用ライブラリに依存していればここで落ちて気づける。
   - **`./run_local.sh`** … ローカル利便版（`sortedcontainers`・ACL移植版が使える）。※本番では使えない依存に注意。
   - どちらも中身は `oj t -c "uv run --python pypy [...] python main.py" -d ./tests/`。相方は `./run.sh`、あなたは main.py 冒頭のコマンドでもOK。
3. テンプレ同梱: `nexts(n)`/`nextstr(n)`（AtcoderUV互換）, 添字用 `data`, `BinarySearch`(meguru/real/count_in), `BFS`(grid/graph), `output/Yes/No/Print`, `two_pointers`。入力は1回読みで両スタイル併用可。
4. 問題追加: `./python/new_icpc_py.sh <contest> <letter>`（例 `icpc2026 m`。既存は上書きしない）。

## C++ の使い方（従来どおり・無変更）
`cpp/<問題>/main.cpp` 末尾のコマンドで compile && oj t（`bits/stdc++.h` シム同梱）。詳細は各 main.cpp のコメント参照。

## メモ
- `oj` が PATH に無ければフルパス: `/Users/tora/Library/Python/3.9/bin/oj`
- 初回 `uv run --python pypy` は PyPy を取得（要ネット、本番前に一度実行して温めておくと安心）。
