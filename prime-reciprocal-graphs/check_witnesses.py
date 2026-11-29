"""Exact check of the prime reciprocal graph witnesses in witnesses/*.json.

For each witness (a list of primes and a list of edges {p, q}) this script checks, trusting nothing in the file except the
vertex and edge lists:
  1. every vertex is prime (trial division), vertices are distinct, every edge joins two distinct listed vertices,
     no edge is repeated, and every vertex lies on an edge;
  2. the edge sum  sum_{pq in E} 1/(pq)  equals 1 exactly (Fractions);
  3. a breadth-first 2-colouring: either a proper 2-colouring (the graph is bipartite) or an explicit odd cycle;
  4. if the file lists colour classes, that they partition the vertices and no edge lies inside a class;
  5. the vertex sum S = sum_p 1/p, exactly, against the bound S^2 >= 2*chi/(chi - 1) for a proper chi-colouring
     (chi = 2 or 3 as found), which every such graph must satisfy;
  6. the rank over Q of the adjacency matrix (exact integer elimination); for a bipartite graph this is twice the rank of
     the biadjacency matrix, which is a lower bound for the number of complete bipartite subgraphs needed to partition
     the edges (each contributes a rank-one block). The stars at the vertices of the smaller side give the matching
     upper bound when the two numbers agree.
Usage: python3 -I check_witnesses.py witnesses/*.json
"""
import json, sys
from fractions import Fraction
from collections import deque
from math import isqrt


def is_prime(n):
    if n < 2:
        return False
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            return False
    return True


def rank_Q(M):
    """Rank over Q of an integer matrix, by fraction-free (Bareiss) elimination."""
    A = [row[:] for row in M]
    m = len(A); n = len(A[0]) if m else 0
    r = 0; prev = 1
    for c in range(n):
        piv = next((i for i in range(r, m) if A[i][c] != 0), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        for i in range(r + 1, m):
            for j in range(c + 1, n):
                A[i][j] = (A[i][j] * A[r][c] - A[i][c] * A[r][j]) // prev
            A[i][c] = 0
        prev = A[r][c]; r += 1
        if r == m:
            break
    return r


def check(path):
    d = json.load(open(path))
    V = d['primes']; E = [tuple(e) for e in d['edges']]
    print(f'== {path}')
    ok = True
    Vs = set(V)
    ok &= len(Vs) == len(V)
    ok &= all(is_prime(p) for p in V)
    keys = set()
    for p, q in E:
        ok &= (p in Vs and q in Vs and p != q)
        k = (min(p, q), max(p, q)); ok &= k not in keys; keys.add(k)
    adj = {p: set() for p in V}
    for p, q in E:
        adj[p].add(q); adj[q].add(p)
    ok &= all(adj[p] for p in V)
    print(f'  primes: {len(V)} (all prime, distinct: {ok}), max {max(V)}; edges: {len(E)} (distinct, no loops)')
    total = sum(Fraction(1, p * q) for p, q in E)
    print(f'  sum over edges of 1/(pq) = {total}  (equals 1: {total == 1})')
    ok &= total == 1
    # BFS 2-colouring
    col = {}; odd = None
    for s in V:
        if s in col:
            continue
        col[s] = 0; par = {s: None}; Q = deque([s])
        while Q and odd is None:
            u = Q.popleft()
            for v in adj[u]:
                if v not in col:
                    col[v] = 1 - col[u]; par[v] = u; Q.append(v)
                elif col[v] == col[u]:
                    # odd cycle through the BFS tree
                    pu, pv = [u], [v]
                    while pu[-1] is not None: pu.append(par[pu[-1]])
                    while pv[-1] is not None: pv.append(par[pv[-1]])
                    pu, pv = pu[:-1], pv[:-1]
                    common = next(x for x in pu if x in set(pv))
                    cyc = pu[:pu.index(common) + 1] + pv[:pv.index(common)][::-1]
                    odd = cyc; break
        if odd is not None:
            break
    if odd is None:
        A = sorted(p for p in V if col[p] == 0); B = sorted(p for p in V if col[p] == 1)
        print(f'  bipartite: yes (BFS 2-colouring, sides of {len(A)} and {len(B)} primes)')
        chi = 2
    else:
        cyc_ok = len(odd) % 2 == 1 and all((min(a, b), max(a, b)) in keys for a, b in zip(odd, odd[1:] + odd[:1]))
        print(f'  bipartite: no; odd cycle of length {len(odd)}: {odd} (checked: {cyc_ok})')
        ok &= cyc_ok
        chi = None
    if 'colour_classes' in d:
        C = [set(c) for c in d['colour_classes']]
        part = sorted(x for c in C for x in c) == sorted(V)
        proper = all(not any(q in c for q in adj[p]) for c in C for p in c)
        print(f'  listed colour classes: {len(C)}, partition of the vertices: {part}, proper: {proper}')
        ok &= part and proper
        if chi is None:
            chi = len(C)
    S = sum(Fraction(1, p) for p in V)
    need = Fraction(2 * chi, chi - 1)
    print(f'  chromatic number used: {chi} ({"exact" if odd is not None or chi == 2 else "upper bound"}); '
          f'S = sum 1/p = {float(S):.9f}; S^2 = {float(S * S):.9f} >= 2chi/(chi-1) = {float(need):.6f}: {S * S >= need}')
    ok &= S * S >= need
    idx = {p: i for i, p in enumerate(V)}
    M = [[0] * len(V) for _ in V]
    for p, q in E:
        M[idx[p]][idx[q]] = M[idx[q]][idx[p]] = 1
    r = rank_Q(M)
    if odd is None:
        small = min(len(A), len(B))
        print(f'  rank of adjacency over Q: {r}; biadjacency rank {r // 2}; stars on the smaller side: {small}'
              f'{"  => edges partition into exactly %d complete bipartite subgraphs, no fewer" % small if r // 2 == small else ""}')
        if 'parts' in d:
            same = sorted(map(sorted, d['parts'])) == sorted([A, B])
            print(f'  listed parts agree with the BFS sides: {same}')
    else:
        print(f'  rank of adjacency over Q: {r}')
    print(f'  ALL CHECKS PASS: {ok}')
    return ok


if __name__ == '__main__':
    res = [check(p) for p in sys.argv[1:]]
    print('RESULT:', 'ALL PASS' if all(res) else 'SOME FAIL')
