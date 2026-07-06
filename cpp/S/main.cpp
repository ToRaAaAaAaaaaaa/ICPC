#include <bits/stdc++.h>
using namespace std;
using ll = long long;

// ==================== 全部入りライブラリ（頂点は 1-indexed 統一） ====================
const ll INF = (ll)2e18;
[[maybe_unused]] const int DIJ4[4][2] = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};
[[maybe_unused]] const int DIJ8[8][2] = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}, {-1, -1}, {-1, 1}, {1, -1}, {1, 1}};

void Yes() { cout << "Yes\n"; }
void No()  { cout << "No\n"; }

// Union-Find。DSU d(N); d.merge(u,v); d.same(u,v); d.size(v); d.groups()
struct DSU {
    int n;
    vector<int> par, sz;
    DSU(int n) : n(n), par(n + 1), sz(n + 1, 1) { iota(par.begin(), par.end(), 0); }
    int find(int v) { while (par[v] != v) v = par[v] = par[par[v]]; return v; }
    bool merge(int u, int v) {          // 新しく繋いだら true / もう同じ集合なら false
        u = find(u); v = find(v);
        if (u == v) return false;
        if (sz[u] < sz[v]) swap(u, v);
        par[v] = u; sz[u] += sz[v];
        return true;
    }
    bool same(int u, int v) { return find(u) == find(v); }
    int size(int v) { return sz[find(v)]; }
    vector<vector<int>> groups() {      // 連結成分ごとの頂点list
        map<int, vector<int>> g;
        for (int v = 1; v <= n; v++) g[find(v)].push_back(v);
        vector<vector<int>> res;
        for (auto& [k, vs] : g) res.push_back(vs);
        return res;
    }
};

// 無向・重みなしグラフ。Graph g(N); g.add(u,v); auto D=g.bfs({1});（D[v]=頂点vへの距離、未到達INF）
struct Graph {
    int n;
    vector<vector<int>> adj;
    Graph(int n) : n(n), adj(n + 1) {}
    void add(int u, int v) { adj[u].push_back(v); adj[v].push_back(u); }
    vector<ll> bfs(initializer_list<int> starts) {   // 多点BFS
        vector<ll> D(n + 1, INF);
        deque<int> Q;
        for (int s : starts) if (D[s] == INF) { D[s] = 0; Q.push_back(s); }
        while (!Q.empty()) {
            int v = Q.front(); Q.pop_front();
            for (int u : adj[v]) if (D[u] == INF) { D[u] = D[v] + 1; Q.push_back(u); }
        }
        return D;
    }
    // 反復DFS（行きがけ順）。戻り値 (order, par)。par[根]=-1
    pair<vector<int>, vector<int>> dfs(int start) {
        vector<int> order, par(n + 1, -1);
        vector<char> vis(n + 1, 0);
        vector<int> st = {start};
        vis[start] = 1;
        while (!st.empty()) {
            int v = st.back(); st.pop_back();
            order.push_back(v);
            for (int u : adj[v]) if (!vis[u]) { vis[u] = 1; par[u] = v; st.push_back(u); }
        }
        return {order, par};
    }
};

// 重み付きグラフ + ダイクストラ。WGraph g(N); g.add(u,v,w);（有向は add(u,v,w,true)）
// auto D = g.dijkstra(1); → D[v]=頂点vへの最短距離（未到達INF）。負辺不可。
struct WGraph {
    int n;
    vector<vector<pair<int, ll>>> adj;
    WGraph(int n) : n(n), adj(n + 1) {}
    void add(int u, int v, ll w, bool directed = false) {
        adj[u].push_back({v, w});
        if (!directed) adj[v].push_back({u, w});
    }
    vector<ll> dijkstra(int start) {
        vector<ll> D(n + 1, INF);
        priority_queue<pair<ll, int>, vector<pair<ll, int>>, greater<>> q;
        D[start] = 0;
        q.push({0, start});
        while (!q.empty()) {
            auto [d, v] = q.top(); q.pop();
            if (d > D[v]) continue;
            for (auto [u, w] : adj[v]) if (d + w < D[u]) { D[u] = d + w; q.push({D[u], u}); }
        }
        return D;
    }
};

// Fenwick木（1-indexed）。BIT b(N); b.add(i,x); b.sum(i)=[1,i]の和; b.range_sum(l,r)=[l,r]
// lower_bound(x)=累積和がx以上になる最小index（多重集合のx番目に小さい値の取得に使える）
struct BIT {
    int n;
    vector<ll> t;
    BIT(int n) : n(n), t(n + 1, 0) {}
    void add(int i, ll x) { for (; i <= n; i += i & (-i)) t[i] += x; }
    ll sum(int i) { ll s = 0; for (; i > 0; i -= i & (-i)) s += t[i]; return s; }
    ll range_sum(int l, int r) { return sum(r) - sum(l - 1); }
    int lower_bound(ll x) {
        int pos = 0;
        for (int k = 1 << (32 - __builtin_clz(n)); k > 0; k >>= 1)
            if (pos + k <= n && t[pos + k] < x) { pos += k; x -= t[pos]; }
        return pos + 1;
    }
};

// 非再帰セグ木（0-indexed・半開区間）。例) 最小値: SegTree<ll> st([](ll a,ll b){return min(a,b);}, INF, v);
template <class T>
struct SegTree {
    int n, size;
    T e;
    function<T(T, T)> op;
    vector<T> d;
    SegTree(function<T(T, T)> op, T e, const vector<T>& v) : e(e), op(op) { build(v); }
    SegTree(function<T(T, T)> op, T e, int n_) : e(e), op(op) { build(vector<T>(n_, e)); }
    void build(const vector<T>& v) {
        n = v.size();
        size = 1;
        while (size < n) size *= 2;
        d.assign(2 * size, e);
        for (int i = 0; i < n; i++) d[size + i] = v[i];
        for (int i = size - 1; i >= 1; i--) d[i] = op(d[2 * i], d[2 * i + 1]);
    }
    void set(int i, T x) {
        i += size; d[i] = x;
        for (i >>= 1; i >= 1; i >>= 1) d[i] = op(d[2 * i], d[2 * i + 1]);
    }
    T get(int i) { return d[size + i]; }
    T prod(int l, int r) {   // [l, r)
        T sml = e, smr = e;
        for (l += size, r += size; l < r; l >>= 1, r >>= 1) {
            if (l & 1) sml = op(sml, d[l++]);
            if (r & 1) smr = op(d[--r], smr);
        }
        return op(sml, smr);
    }
    T all_prod() { return d[1]; }
};

ll modpow(ll a, ll b, ll m) { ll r = 1; a %= m; while (b) { if (b & 1) r = (__int128)r * a % m; a = (__int128)a * a % m; b >>= 1; } return r; }

// mod 組合せ（階乗前計算）。Comb c(200000);（既定mod=998244353。1e9+7なら Comb c(n, 1000000007)）
struct Comb {
    ll mod;
    vector<ll> f, finv;
    Comb(int n, ll mod = 998244353) : mod(mod), f(n + 1), finv(n + 1) {
        f[0] = 1;
        for (int i = 1; i <= n; i++) f[i] = f[i - 1] * i % mod;
        finv[n] = modpow(f[n], mod - 2, mod);
        for (int i = n; i > 0; i--) finv[i - 1] = finv[i] * i % mod;
    }
    ll C(ll n, ll k) { if (k < 0 || k > n) return 0; return f[n] * finv[k] % mod * finv[n - k] % mod; }
    ll P(ll n, ll k) { if (k < 0 || k > n) return 0; return f[n] * finv[n - k] % mod; }
    ll H(ll n, ll k) { if (n == 0 && k == 0) return 1; return C(n + k - 1, k); }
};

// ---------- 数論 ----------
vector<int> sieve(int n) {              // n以下の素数list
    if (n < 2) return {};
    vector<char> is_p(n + 1, 1);
    is_p[0] = is_p[1] = 0;
    for (int i = 2; (ll)i * i <= n; i++)
        if (is_p[i]) for (int j = i * i; j <= n; j += i) is_p[j] = 0;
    vector<int> ps;
    for (int i = 2; i <= n; i++) if (is_p[i]) ps.push_back(i);
    return ps;
}

map<ll, int> factorize(ll x) {          // 素因数分解 {素数: 指数}
    map<ll, int> res;
    for (ll d = 2; d * d <= x; d += (d == 2 ? 1 : 2))
        while (x % d == 0) { res[d]++; x /= d; }
    if (x > 1) res[x]++;
    return res;
}

vector<ll> divisors(ll x) {             // 約数の昇順list
    vector<ll> small, large;
    for (ll d = 1; d * d <= x; d++)
        if (x % d == 0) { small.push_back(d); if (d * d != x) large.push_back(x / d); }
    small.insert(small.end(), large.rbegin(), large.rend());
    return small;
}

bool is_prime(ll n) {                   // 決定的 Miller-Rabin（64bitまで正確）
    if (n < 2) return false;
    for (ll p : {2LL, 3LL, 5LL, 7LL, 11LL, 13LL, 17LL, 19LL, 23LL, 29LL, 31LL, 37LL})
        if (n % p == 0) return n == p;
    ll d = n - 1;
    int r = 0;
    while (d % 2 == 0) { d /= 2; r++; }
    for (ll a : {2LL, 3LL, 5LL, 7LL, 11LL, 13LL, 17LL, 19LL, 23LL, 29LL, 31LL, 37LL}) {
        ll x = modpow(a, d, n);
        if (x == 1 || x == n - 1) continue;
        bool comp = true;
        for (int i = 0; i < r - 1; i++) {
            x = (__int128)x * x % n;
            if (x == n - 1) { comp = false; break; }
        }
        if (comp) return false;
    }
    return true;
}

// ---------- その他 ----------
// トポロジカルソート（Kahn法）。edges は 1-indexed の {u,v}=u→v。閉路があれば空を返す
vector<int> toposort(int n, const vector<pair<int, int>>& edges) {
    vector<vector<int>> adj(n + 1);
    vector<int> deg(n + 1, 0);
    for (auto& [u, v] : edges) { adj[u].push_back(v); deg[v]++; }
    deque<int> Q;
    for (int v = 1; v <= n; v++) if (deg[v] == 0) Q.push_back(v);
    vector<int> order;
    while (!Q.empty()) {
        int v = Q.front(); Q.pop_front();
        order.push_back(v);
        for (int u : adj[v]) if (--deg[u] == 0) Q.push_back(u);
    }
    if ((int)order.size() != n) return {};
    return order;
}

int lis(const vector<ll>& a, bool strict = true) {   // 最長増加部分列の長さ（strict=falseで広義）
    vector<ll> t;
    for (ll x : a) {
        auto it = strict ? lower_bound(t.begin(), t.end(), x) : upper_bound(t.begin(), t.end(), x);
        if (it == t.end()) t.push_back(x); else *it = x;
    }
    return t.size();
}

using Mat = vector<vector<ll>>;
Mat mat_mul(const Mat& A, const Mat& B, ll mod = 0) {
    int n = A.size(), m = B[0].size(), l = B.size();
    Mat C(n, vector<ll>(m, 0));
    for (int i = 0; i < n; i++)
        for (int k = 0; k < l; k++) {
            if (!A[i][k]) continue;
            for (int j = 0; j < m; j++) {
                C[i][j] += (mod ? (__int128)A[i][k] * B[k][j] % mod : A[i][k] * B[k][j]);
                if (mod) C[i][j] %= mod;
            }
        }
    return C;
}
Mat mat_pow(Mat A, ll k, ll mod = 0) {  // 行列累乗（フィボナッチ・遷移DPの高速化）
    int n = A.size();
    Mat R(n, vector<ll>(n, 0));
    for (int i = 0; i < n; i++) R[i][i] = 1;
    while (k) {
        if (k & 1) R = mat_mul(R, A, mod);
        A = mat_mul(A, A, mod);
        k >>= 1;
    }
    return R;
}

// ---------- 幾何（整数座標推奨） ----------
using P2 = pair<ll, ll>;
ll cross(P2 o, P2 a, P2 b) {            // 外積。>0: oから見て a→b は左折（反時計回り）
    return (a.first - o.first) * (b.second - o.second) - (a.second - o.second) * (b.first - o.first);
}
ll dot(P2 o, P2 a, P2 b) {
    return (a.first - o.first) * (b.first - o.first) + (a.second - o.second) * (b.second - o.second);
}
bool seg_intersect(P2 p1, P2 p2, P2 p3, P2 p4) {     // 線分交差（端点接触もtrue・整数なら誤差なし）
    ll d1 = cross(p3, p4, p1), d2 = cross(p3, p4, p2);
    ll d3 = cross(p1, p2, p3), d4 = cross(p1, p2, p4);
    if (((d1 > 0) != (d2 > 0)) && d1 != 0 && d2 != 0 && ((d3 > 0) != (d4 > 0)) && d3 != 0 && d4 != 0) return true;
    auto on = [](P2 p, P2 q, P2 r) {    // q が線分 pr 上か（一直線前提）
        return min(p.first, r.first) <= q.first && q.first <= max(p.first, r.first) &&
               min(p.second, r.second) <= q.second && q.second <= max(p.second, r.second);
    };
    if (d1 == 0 && on(p3, p1, p4)) return true;
    if (d2 == 0 && on(p3, p2, p4)) return true;
    if (d3 == 0 && on(p1, p3, p2)) return true;
    if (d4 == 0 && on(p1, p4, p2)) return true;
    return false;
}
vector<P2> convex_hull(vector<P2> pts) {             // 凸包（反時計回り・一直線上の点は含めない）
    sort(pts.begin(), pts.end());
    pts.erase(unique(pts.begin(), pts.end()), pts.end());
    int n = pts.size();
    if (n <= 2) return pts;
    vector<P2> lo, hi;
    for (auto& p : pts) {
        while (lo.size() >= 2 && cross(lo[lo.size() - 2], lo.back(), p) <= 0) lo.pop_back();
        lo.push_back(p);
    }
    for (int i = n - 1; i >= 0; i--) {
        while (hi.size() >= 2 && cross(hi[hi.size() - 2], hi.back(), pts[i]) <= 0) hi.pop_back();
        hi.push_back(pts[i]);
    }
    lo.pop_back(); hi.pop_back();
    lo.insert(lo.end(), hi.begin(), hi.end());
    return lo;
}
// ==================== ライブラリここまで ====================

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    // TODO

    while(true){
        ll s, k;
        cin >> s >> k;

        if(s == 0)  return 0;

        if(k <= s*s){
            ll A = 1;
            ll B = -2*s;
            ll C = k-1;
            ll a = (-B-sqrt(B*B-(4*A*C)))/2*A;
            if(-a*a+2*a*s+1 == k)  cout << s << endl;
            else if((k+(a*a)-2*a*s+1)%2 == 0)  cout << a+1 << endl;
            else  cout << (k+(a*a)-2*a*s+1+1)/2 << endl;
        }
        else{
            ll a = (k-(s*s)-1)/2*s;
            if(s*s+2*a*s+1 == k)  cout << s << endl;
            else if(k-(s*s+2*a*s+1)%2 != 0)  cout << s+a+1 << endl;
            else  cout << (k-(s*s+2*a*s+1))/2 << endl;
        }
    }


    return 0;
}

/*
=== problem S ===
# ひと発: コンパイル + サンプル照合（samples-S/ をこのフォルダに置いてから）
cd "$HOME/Library/Preferences/atcoder-cli-nodejs/icpc2026/cpp/S" && ./run.sh
# コンパイルのみ
g++ -std=gnu++20 -O2 -I "$HOME/Library/Preferences/atcoder-cli-nodejs/icpc2026/cpp/include" -o "$HOME/Library/Preferences/atcoder-cli-nodejs/icpc2026/cpp/S/a.out" "$HOME/Library/Preferences/atcoder-cli-nodejs/icpc2026/cpp/S/main.cpp"
*/
