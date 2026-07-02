'''
cd "/Users/tora/Library/Preferences/atcoder-cli-nodejs/icpc2026/python/k" && ./run.sh
# ↑ ジャッジ忠実(PyPy/標準ライブラリのみ)。sortedcontainers や ACL が要る時は ./run_local.sh
'''

import sys
from collections import deque, defaultdict
from heapq import heappop, heappush
from bisect import bisect_left, bisect_right
import math


class BinarySearch:
    @staticmethod
    def meguru(ng, ok, check):
        """整数のめぐる式二分探索。check(x)==True となる境界(ok側)を返す。
        単調に False -> True なら ok>ng、True -> False なら ok<ng で呼ぶ。
        例) 「条件を満たす最小の x」「条件を満たす最大の x」など。"""
        while abs(ok - ng) > 1:
            mid = (ok + ng) // 2
            if check(mid):
                ok = mid
            else:
                ng = mid
        return ok

    @staticmethod
    def real(ng, ok, check, loop=100):
        """実数版。回数固定で回す（誤差問題向け）。"""
        for _ in range(loop):
            mid = (ok + ng) / 2
            if check(mid):
                ok = mid
            else:
                ng = mid
        return ok

    @staticmethod
    def count_in(a, left, right):
        """ソート済み a で left<=x<=right の個数"""
        return bisect_right(a, right) - bisect_left(a, left)


class BFS:
    """幅優先探索。グリッド(平坦化)と隣接リストの両対応。
    abc460/d スタイル: H=h+2,W=w+2 の番兵パディングで1次元化し、
    境界判定なし・多点スタート・未訪問は INF 番兵で判定する。
    print は使わず、結果は距離配列で返す（出力は呼び出し側の output() で）。"""
    INF = 1 << 60

    @staticmethod
    def grid(a, starts, h, w, diag=False, wall=ord("#")):
        """h*w グリッドを番兵パディングして多点BFS。
        a      : 各行の bytes（data[...] をそのまま渡す。a[i][j] が ord 値）
        starts : スタート (i, j) の列挙（0-indexed・元グリッド基準）
        diag   : True で8方向、False で4方向
        wall   : 壁とみなす ord 値（既定 '#'）。壁と番兵枠には入らない。
        戻り値 : (D, W)。元の (i, j) の距離は D[(i + 1) * W + (j + 1)]、未到達は INF。"""
        INF = BFS.INF
        H, W = h + 2, w + 2
        size = H * W
        D = [INF] * size
        block = bytearray(size)                 # 1 なら侵入禁止（壁 or 番兵枠）
        for i in range(W):                      # 上下の番兵枠
            block[i] = 1
            block[(H - 1) * W + i] = 1
        for i in range(H):                      # 左右の番兵枠
            block[i * W] = 1
            block[i * W + W - 1] = 1
        for i in range(h):                      # 壁
            base = (i + 1) * W + 1
            row = a[i]
            for j in range(w):
                if row[j] == wall:
                    block[base + j] = 1
        flat_dirs = [-1, -W - 1, -W, -W + 1, 1, W + 1, W, W - 1] if diag else [-1, -W, 1, W]
        Q = deque()
        for i, j in starts:
            pos = (i + 1) * W + (j + 1)
            if not block[pos]:
                D[pos] = 0
                Q.append(pos)
        while Q:
            pos = Q.popleft()
            d = D[pos] + 1
            for fd in flat_dirs:
                npos = pos + fd
                if D[npos] == INF and not block[npos]:
                    D[npos] = d
                    Q.append(npos)
        return D, W

    @staticmethod
    def graph(adj, starts, n):
        """隣接リスト adj（adj[v] が v の隣接頂点 list）で多点BFS。0-indexed。
        starts : スタート頂点の列挙
        戻り値 : 距離 list D（未到達は INF）。連結成分のサイズは D[v] != INF の個数。"""
        INF = BFS.INF
        D = [INF] * n
        Q = deque()
        for s in starts:
            if D[s] == INF:
                D[s] = 0
                Q.append(s)
        while Q:
            v = Q.popleft()
            d = D[v] + 1
            for u in adj[v]:
                if D[u] == INF:
                    D[u] = d
                    Q.append(u)
        return D


def output(a):
    return sys.stdout.write(a)
def Yes():
    return output("".join("Yes") + "\n")
def No():
    return output("".join("No") + "\n")
def Print(a):
    return output("".join(a) + "\n")
def two_pointers(l, r, A):
    return A[r+1] - A[l]


# --- 入力: AtcoderUV互換 nexts/nextstr と 添字アクセス data を「1回読み」で両立 ---
_data = sys.stdin.buffer.read().split()
_it = iter(_data)
def nexts(n):
    return [int(next(_it)) for _ in range(n)]     # 整数を n 個
def nextstr(n):
    return [next(_it).decode() for _ in range(n)] # 文字列を n 個
data = _data
num = 0
