# Adversarial worst case for Lemma M: new edge uv, d_u=x, d_v=y; each old neighbour w independently chosen
# with the degree z that maximises the loss f(x,z)-f(x+1,z). Margin = gain - sum of worst losses.
# Plus explicit constructions (hubs with leaves / with degree-2 neighbours).
import networkx as nx
from mpmath import mp, mpf, sqrt
mp.dps = 40
def f(x, y): return sqrt(mpf(x*x + y*y) / (x + y - 2))
def maxloss(x, Z=3000):
    best = mpf(0); bz = None
    for z in list(range(1, Z)) + [10**6, 10**9, 10**12]:
        if x + z < 3: continue
        l = f(x, z) - f(x + 1, z)
        if l > best: best = l; bz = z
    return best, bz
ML = {x: maxloss(x) for x in range(1, 41)}
worst = None
for x in range(0, 41):
    for y in range(x, 41):
        if x == 0 and y == 0: continue
        lx = ML[x][0] if x else 0; ly = ML[y][0] if y else 0
        margin = f(x + 1, y + 1) - x*lx - y*ly
        if worst is None or margin < worst[0]: worst = (margin, x, y)
print("worst abstract margin (x,y<=40):", mp.nstr(worst[0], 10), worst[1:])
for x in [1, 2, 3, 5, 10, 20, 40]:
    print(" x", x, "max single loss", mp.nstr(ML[x][0], 8), "at z", ML[x][1], " x*loss", mp.nstr(x*ML[x][0], 6), " sqrt(x/6)", mp.nstr(sqrt(mpf(x)/6), 6))
def aso(G):
    s = mpf(0)
    for u, v in G.edges():
        du, dv = G.degree(u), G.degree(v)
        if du + dv == 2: return None
        s += f(du, dv)
    return s
def gain(G, u, v):
    A = aso(G); H = G.copy(); H.add_edge(u, v); return aso(H) - A
res = []
for m in [1, 2, 3, 5, 10, 30, 100]:
    for L in [5, 50, 300]:
        # u: degree-m vertex each neighbour is a hub with L leaves; v: same. Edge u-v.
        G = nx.Graph(); c = [0]
        def new():
            c[0] += 1; return c[0]
        def hubbed(m):
            u = new()
            for _ in range(m):
                h = new(); G.add_edge(u, h)
                for _ in range(L): G.add_edge(h, new())
            return u
        u = hubbed(m); v = hubbed(m)
        res.append((gain(G, u, v), "u,v deg %d, each nbr hub w/ %d leaves" % (m, L)))
        # u a leaf of hub... u isolated + v leaf of big hub
        G = nx.star_graph(L); G.add_node(10**6)
        res.append((gain(G, 10**6, 1), "isolated to leaf of star K1,%d" % L))
        res.append((gain(G, 1, 2), "leaf-leaf in star K1,%d" % L))
        # two hubs each adjacent to L degree-2 vertices (paths), join hubs
        G = nx.Graph()
        for h in ("A", "B"):
            for i in range(L): G.add_edge(h, (h, i)); G.add_edge((h, i), (h, i, 'x'))
        res.append((gain(G, "A", "B"), "two hubs w/ %d pendant P2s" % L))
        # leaf u (pendant path end) to a hub
        G = nx.path_graph(4); nx.add_star(G, ["H"] + [("l", i) for i in range(L)])
        res.append((gain(G, 0, "H"), "pendant-path end to hub of %d leaves" % L))
res.sort(key=lambda r: r[0])
for r in res[:6]: print(" construction gain", mp.nstr(r[0], 10), r[1])
print("constructions tested", len(res), "min gain", mp.nstr(res[0][0], 10))
