# Global sanity: n<=7 all graphs (networkx atlas) ; n<=12 all part vectors + random non-complete k-partite graphs.
import itertools, random, networkx as nx
from mpmath import mp, mpf, sqrt
mp.dps = 30
def f(x, y): return sqrt(mpf(x*x + y*y) / (x + y - 2))
def aso(G):
    return sum(f(G.degree(u), G.degree(v)) for u, v in G.edges())
def has_k2(G): return any(len(c) == 2 for c in nx.connected_components(G))
def chrom(G):
    n = G.number_of_nodes()
    if G.number_of_edges() == 0: return 1
    nodes = list(G.nodes())
    for k in range(2, n + 1):
        col = {}
        def bt(i):
            if i == len(nodes): return True
            v = nodes[i]
            for c in range(k):
                if all(col.get(u) != c for u in G[v]):
                    col[v] = c
                    if bt(i + 1): return True
                    del col[v]
            return False
        if bt(0): return k
def turan(n, k): return nx.complete_multipartite_graph(*[n//k + (1 if i < n % k else 0) for i in range(k) if n//k + (1 if i < n % k else 0) > 0])
# exhaustive n<=7
bad = 0
for n in range(3, 8):
    graphs = [G for G in nx.graph_atlas_g() if G.number_of_nodes() == n and not has_k2(G)]
    data = [(aso(G), chrom(G), G) for G in graphs]
    for k in range(2, n + 1):
        T = turan(n, k); aT = aso(T)
        cand = [(a, G) for a, c, G in data if c <= k]
        mx = max(a for a, _ in cand)
        winners = [G for a, G in cand if a > aT - mpf(10)**-20]
        if not (abs(mx - aT) < mpf(10)**-20 and len(winners) == 1 and nx.is_isomorphic(winners[0], T)):
            bad += 1; print("FAIL exhaustive", n, k)
    print(f"n={n}: {len(graphs)} graphs (no K2 comp), Turan unique max for all k=2..{n}", flush=True)
# n<=12: part vectors and random subgraphs
random.seed(7)
for n in range(3, 13):
    for k in range(2, n + 1):
        tv = sorted([n//k + (1 if i < n % k else 0) for i in range(k)])
        aT = aso(turan(n, k)); second = None
        for s in itertools.combinations_with_replacement(range(n + 1), k):
            if sum(s) != n or sorted(s) == tv: continue
            parts = [x for x in s if x]
            if len(parts) < 2: continue
            a = aso(nx.complete_multipartite_graph(*parts))
            if a >= aT: bad += 1; print("FAIL vector", n, k, s)
            second = a if second is None or a > second else second
        for _ in range(60):   # random non-complete k-partite graphs
            col = [random.randrange(k) for _ in range(n)]
            p = random.choice([0.5, 0.8, 0.95])
            G = nx.Graph(); G.add_nodes_from(range(n))
            G.add_edges_from((u, v) for u in range(n) for v in range(u + 1, n) if col[u] != col[v] and random.random() < p)
            if G.number_of_edges() == 0 or has_k2(G): continue
            if aso(G) >= aT and not nx.is_isomorphic(G, turan(n, k)): bad += 1; print("FAIL random", n, k)
    print(f"n={n}: all vectors k=2..{n} strictly below Turan; random subgraphs ok", flush=True)
print("TOTAL FAILURES:", bad)
