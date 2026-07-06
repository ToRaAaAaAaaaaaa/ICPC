'''
cd "/Users/tora/Library/Preferences/atcoder-cli-nodejs/icpc2026/python/S" && ./run.sh
# ↑ samples-<問題>/ (N.in / N.ans) をこのフォルダに置いてから実行（.ans は自動で .out に変換される）。
#   ジャッジ忠実(PyPy/標準ライブラリのみ)。sortedcontainers や ACL が要る時は ./run_local.sh
'''

from argparse import ONE_OR_MORE
import sys
from collections import deque, defaultdict, Counter
from heapq import heappop, heappush, heapify
from bisect import bisect_left, bisect_right, insort
from itertools import permutations, combinations, product, accumulate
import math
from tkinter import N

sys.setrecursionlimit(1 << 20)   # 再帰を書くなら。基本は反復推奨（PyPyは深い再帰に弱い）
INF = 1 << 60
DIJ4 = [(-1, 0), (1, 0), (0, -1), (0, 1)]
DIJ8 = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]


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


class Graph:
    """無向グラフ。AtCoderの1-indexed入力をそのまま add(u, v) に渡す（内部で0-indexed化）。
    g = Graph(N) → ループで g.add(u, v) → g.bfs(1) / g.dfs(1)"""

    def __init__(self, n):
        self.n = n
        self.adj = [[] for _ in range(n)]

    def add(self, u, v):
        """辺 (u, v) を両方向に張る。u, v は1-indexed"""
        u -= 1
        v -= 1
        self.adj[u].append(v)
        self.adj[v].append(u)

    def bfs(self, *starts):
        """多点BFS。starts はスタート頂点の番号（1-indexed）。
        g.bfs(1) → 頂点1から各頂点への最短距離。g.bfs(1, 3) → 頂点1と3の多点スタート。
        戻り値 D は0-indexed（頂点vの距離は D[v-1]、未到達は BFS.INF）"""
        return BFS.graph(self.adj, [s - 1 for s in starts], self.n)

    def dfs(self, start):
        """反復DFS（行きがけ順）。start は1-indexed。
        戻り値 (order, par): order は訪問順の頂点番号(1-indexed)リスト、
        par は0-indexedの親配列（根と未到達は -1）"""
        s = start - 1
        par = [-1] * self.n
        visited = [False] * self.n
        visited[s] = True
        order = []
        stack = [s]
        while stack:
            v = stack.pop()
            order.append(v + 1)
            for u in self.adj[v]:
                if not visited[u]:
                    visited[u] = True
                    par[u] = v
                    stack.append(u)
        return order, par


class DSU:
    """Union-Find（1-indexed）。d = DSU(N); d.merge(u, v); d.same(u, v); d.size(v); d.groups()
    merge は「新しく繋いだら True / もう同じ集合なら False」を返す。"""

    def __init__(self, n):
        self.n = n
        self.par = list(range(n + 1))
        self.sz = [1] * (n + 1)

    def find(self, v):
        p = self.par
        while p[v] != v:
            p[v] = p[p[v]]
            v = p[v]
        return v

    def merge(self, u, v):
        u = self.find(u)
        v = self.find(v)
        if u == v:
            return False
        if self.sz[u] < self.sz[v]:
            u, v = v, u
        self.par[v] = u
        self.sz[u] += self.sz[v]
        return True

    def same(self, u, v):
        return self.find(u) == self.find(v)

    def size(self, v):
        return self.sz[self.find(v)]

    def groups(self):
        """連結成分ごとの頂点list（1-indexed）"""
        g = defaultdict(list)
        for v in range(1, self.n + 1):
            g[self.find(v)].append(v)
        return list(g.values())


class WGraph:
    """重み付きグラフ（1-indexed）。g = WGraph(N); g.add(u, v, w)（無向。有向は directed=True）。
    g.dijkstra(s) → 距離list D（0-indexed: 頂点vの距離は D[v-1]、未到達は INF）。負辺は不可。"""

    def __init__(self, n):
        self.n = n
        self.adj = [[] for _ in range(n)]

    def add(self, u, v, w, directed=False):
        u -= 1
        v -= 1
        self.adj[u].append((v, w))
        if not directed:
            self.adj[v].append((u, w))

    def dijkstra(self, start):
        D = [INF] * self.n
        s = start - 1
        D[s] = 0
        q = [(0, s)]
        while q:
            d, v = heappop(q)
            if d > D[v]:
                continue
            for u, w in self.adj[v]:
                nd = d + w
                if nd < D[u]:
                    D[u] = nd
                    heappush(q, (nd, u))
        return D


class BIT:
    """Fenwick木（1-indexed）。b = BIT(N); b.add(i, x); b.sum(i)=区間[1,i]の和; b.range_sum(l, r)=[l,r]。
    転倒数や「削除できる集合」の代わり（値を index にして個数を持つ）にも使える。"""

    def __init__(self, n):
        self.n = n
        self.t = [0] * (n + 1)

    def add(self, i, x):
        while i <= self.n:
            self.t[i] += x
            i += i & (-i)

    def sum(self, i):
        s = 0
        while i > 0:
            s += self.t[i]
            i -= i & (-i)
        return s

    def range_sum(self, l, r):
        return self.sum(r) - self.sum(l - 1)

    def lower_bound(self, x):
        """累積和が x 以上になる最小の index（多重集合の x 番目に小さい値の取得に使える）"""
        pos = 0
        k = 1 << (self.n.bit_length())
        while k > 0:
            if pos + k <= self.n and self.t[pos + k] < x:
                pos += k
                x -= self.t[pos]
            k >>= 1
        return pos + 1


class SegTree:
    """非再帰セグ木（0-indexed・半開区間）。
    st = SegTree(op, e, N) か SegTree(op, e, list)。st.set(i, x); st.get(i); st.prod(l, r)=[l,r); st.all_prod()
    例) 最小値: SegTree(min, INF, a) / 和: SegTree(lambda x, y: x + y, 0, a)"""

    def __init__(self, op, e, v):
        self.op = op
        self.e = e
        if isinstance(v, int):
            v = [e] * v
        self.n = len(v)
        self.size = 1
        while self.size < self.n:
            self.size *= 2
        self.d = [e] * (2 * self.size)
        for i in range(self.n):
            self.d[self.size + i] = v[i]
        for i in range(self.size - 1, 0, -1):
            self.d[i] = op(self.d[2 * i], self.d[2 * i + 1])

    def set(self, i, x):
        i += self.size
        self.d[i] = x
        i >>= 1
        while i:
            self.d[i] = self.op(self.d[2 * i], self.d[2 * i + 1])
            i >>= 1

    def get(self, i):
        return self.d[self.size + i]

    def prod(self, l, r):
        sml = smr = self.e
        l += self.size
        r += self.size
        while l < r:
            if l & 1:
                sml = self.op(sml, self.d[l])
                l += 1
            if r & 1:
                r -= 1
                smr = self.op(self.d[r], smr)
            l >>= 1
            r >>= 1
        return self.op(sml, smr)

    def all_prod(self):
        return self.d[1]


class Comb:
    """mod 組合せ（階乗前計算）。c = Comb(2 * 10**5)（既定mod=998244353。1e9+7なら mod=10**9+7）。
    c.C(n, k)=nCk, c.P(n, k)=nPk, c.H(n, k)=重複組合せ nHk"""

    def __init__(self, n, mod=998244353):
        self.mod = mod
        f = [1] * (n + 1)
        for i in range(1, n + 1):
            f[i] = f[i - 1] * i % mod
        inv = [1] * (n + 1)
        inv[n] = pow(f[n], -1, mod)
        for i in range(n, 0, -1):
            inv[i - 1] = inv[i] * i % mod
        self.f = f
        self.finv = inv

    def C(self, n, k):
        if k < 0 or k > n:
            return 0
        return self.f[n] * self.finv[k] % self.mod * self.finv[n - k] % self.mod

    def P(self, n, k):
        if k < 0 or k > n:
            return 0
        return self.f[n] * self.finv[n - k] % self.mod

    def H(self, n, k):
        if n == 0 and k == 0:
            return 1
        return self.C(n + k - 1, k)


# ---------- 数論 ----------
def sieve(n):
    """n 以下の素数 list（エラトステネス）"""
    if n < 2:
        return []
    is_p = bytearray([1]) * (n + 1)
    is_p[0] = is_p[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if is_p[i]:
            is_p[i * i::i] = bytearray(len(is_p[i * i::i]))
    return [i for i in range(n + 1) if is_p[i]]


def factorize(x):
    """素因数分解。dict {素数: 指数}（試し割り、x <= 1e12 目安）"""
    res = {}
    d = 2
    while d * d <= x:
        while x % d == 0:
            res[d] = res.get(d, 0) + 1
            x //= d
        d += 1 if d == 2 else 2
    if x > 1:
        res[x] = res.get(x, 0) + 1
    return res


def divisors(x):
    """約数の昇順 list"""
    small = []
    large = []
    d = 1
    while d * d <= x:
        if x % d == 0:
            small.append(d)
            if d * d != x:
                large.append(x // d)
        d += 1
    return small + large[::-1]


def is_prime(n):
    """決定的 Miller-Rabin（64bit まで正確）"""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


# ---------- その他アルゴリズム ----------
def toposort(n, edges):
    """トポロジカルソート（Kahn法）。edges は 1-indexed の (u, v)=u→v のlist。
    戻り値: 頂点番号(1-indexed)の順序list。閉路があれば None"""
    adj = [[] for _ in range(n + 1)]
    deg = [0] * (n + 1)
    for u, v in edges:
        adj[u].append(v)
        deg[v] += 1
    Q = deque(v for v in range(1, n + 1) if deg[v] == 0)
    order = []
    while Q:
        v = Q.popleft()
        order.append(v)
        for u in adj[v]:
            deg[u] -= 1
            if deg[u] == 0:
                Q.append(u)
    return order if len(order) == n else None


def lis(a, strict=True):
    """最長増加部分列の長さ。strict=False で広義単調増加"""
    b = bisect_left if strict else bisect_right
    tails = []
    for x in a:
        i = b(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)


def mat_mul(A, B, mod=0):
    """行列積（mod=0 なら剰余なし）"""
    n, m, l = len(A), len(B[0]), len(B)
    C = [[0] * m for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k in range(l):
            a = Ai[k]
            if a:
                Bk = B[k]
                for j in range(m):
                    Ci[j] += a * Bk[j]
        if mod:
            for j in range(m):
                Ci[j] %= mod
    return C


def mat_pow(A, k, mod=0):
    """行列累乗 A^k（フィボナッチ・遷移DPの高速化）"""
    n = len(A)
    R = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    while k:
        if k & 1:
            R = mat_mul(R, A, mod)
        A = mat_mul(A, A, mod)
        k >>= 1
    return R


# ---------- 幾何（整数座標推奨） ----------
def cross(o, a, b):
    """外積 (a-o)×(b-o)。>0: oから見て a→b は左折（反時計回り）"""
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def dot(o, a, b):
    """内積 (a-o)・(b-o)"""
    return (a[0] - o[0]) * (b[0] - o[0]) + (a[1] - o[1]) * (b[1] - o[1])


def seg_intersect(p1, p2, p3, p4):
    """線分 p1p2 と p3p4 が交わるか（端点接触も True。整数座標なら誤差なし）"""
    d1 = cross(p3, p4, p1)
    d2 = cross(p3, p4, p2)
    d3 = cross(p1, p2, p3)
    d4 = cross(p1, p2, p4)
    if ((d1 > 0 > d2) or (d1 < 0 < d2)) and ((d3 > 0 > d4) or (d3 < 0 < d4)):
        return True

    def on(p, q, r):  # q が線分 pr 上か（一直線前提）
        return min(p[0], r[0]) <= q[0] <= max(p[0], r[0]) and min(p[1], r[1]) <= q[1] <= max(p[1], r[1])
    if d1 == 0 and on(p3, p1, p4):
        return True
    if d2 == 0 and on(p3, p2, p4):
        return True
    if d3 == 0 and on(p1, p3, p2):
        return True
    if d4 == 0 and on(p1, p4, p2):
        return True
    return False


def convex_hull(pts):
    """凸包（Andrew's monotone chain）。反時計回りの頂点list（一直線上の点は含めない）"""
    pts = sorted(set(map(tuple, pts)))
    if len(pts) <= 2:
        return pts
    lo = []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    hi = []
    for p in reversed(pts):
        while len(hi) >= 2 and cross(hi[-2], hi[-1], p) <= 0:
            hi.pop()
        hi.append(p)
    return lo[:-1] + hi[:-1]


def output(a):
    return sys.stdout.write(a)
def Yes():
    return output("".join("Yes") + "\n")
def No():
    return output("".join("No") + "\n")
def Print(a):
    return output("".join(a) + "\n")
def OR(a, b):
    return a | b
def AND(a, b):
    return a & b
def XOR(a, b):
    return a ^ b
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
while True:
    n = int(data[num]);num += 1
    if n == 0:
        break
    JEM = []
    ZERO = []
    BUY = defaultdict(int)
    ALL = []
    subALL = []
    for i in range(n):
        a, b = int(data[num]), int(data[num+1]);num += 2
        if b > 0:
            JEM.append([a, b])
        else:
            ZERO.append([a, b])
        BUY[a] += 1
        ALL.append([a, b])
        subALL.append([b, a])
    JEM.sort()
    ZERO.sort()
    ALL.sort(reverse=True)
    subALL.sort(reverse=True)
    L = JEM + ZERO
    # output(" ".join(map(str, L)) + "\n")
    # output(" ".join(map(str, ALL)) + "\n")
    # output(" ".join(map(str, subALL)) + "\n")
    J = 0
    ans = 0
    P = 0
    sP = 0
    for i in range(n):
        if BUY[L[i][0]] > 0:
            ans += L[i][0]
            BUY[L[i][0]] -= 1
            J += L[i][1]
            flag = False
            while J > 0 and P < n and sP < n and flag == False:
                if BUY[ALL[sP][1]] == 0:
                    sP += 1
                else:
                    J -= 1
                    BUY[subALL[sP][1]] -= 1
                    J += subALL[sP][0]
                    sP += 1
                    while J > 0 and P < n:
                        flag = True
                        if BUY[ALL[P][1]] == 0:
                            P += 1
                        else:
                            J -= 1
                            BUY[ALL[P][0]] -= 1
                            J += ALL[P][1]
                            P += 1

    output("".join(str(ans)) + "\n")
            

