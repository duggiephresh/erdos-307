import sys, subprocess, networkx as nx
from mpmath import mp, mpf, sqrt
mp.dps = 50
def f(x, y): return sqrt(mpf(x*x + y*y) / (x + y - 2))
def aso(G):
    s = mpf(0)
    for u, v in G.edges():
        du, dv = G.degree(u), G.degree(v)
        if du + dv == 2: return None
        s += f(du, dv)
    return s
minrel = None; tests = 0; bad = 0
for n in range(2, int(sys.argv[1]) + 1):
    out = subprocess.run(['geng', '-q', str(n)], capture_output=True, text=True).stdout.split()
    for g6 in out:
        G = nx.from_graph6_bytes(g6.encode()); A = aso(G)
        if A is None: continue
        for u in range(n):
            for v in range(u + 1, n):
                if G.has_edge(u, v) or (G.degree(u) == 0 and G.degree(v) == 0): continue
                H = G.copy(); H.add_edge(u, v); B = aso(H); tests += 1
                if B is None: bad += 1; print("K2 created?", g6, u, v); continue
                d = B - A
                if d <= mpf(10)**-40: bad += 1; print("DECREASE", g6, u, v, d)
                if minrel is None or d < minrel[0]: minrel = (d, g6, u, v)
    print("n", n, "graphs", len(out), "tests so far", tests, "bad", bad,
          "min gain", mp.nstr(minrel[0], 12) if minrel else None, minrel[1:] if minrel else "", flush=True)
