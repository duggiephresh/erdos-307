from fractions import Fraction
from sympy import factorint
S=[6,10,14,15,21,22,26,33,34,35,38,39,46,51,55,57,58,62,65,69,77,82,85,86,87,91,93,95,115,119,123,133,155,187,203,209,215,221,247,265,287,299,319,323,391,689,731,901]
print(len(S),len(set(S)),sum(Fraction(1,s) for s in S))
f={s:sorted(factorint(s)) for s in S}
assert all(len(v)==2 and len(factorint(s))==2 and all(e==1 for e in factorint(s).values()) for s,v in f.items())
cnt={}
for s in S:
    for p in f[s]: cnt[p]=cnt.get(p,0)+1
print(sorted(cnt.items()))
# orientation lemma: prime p with n_p < p (tiles containing p) must be all-horizontal or all-vertical
big=[p for p in cnt if cnt[p]<p]
print("primes with n_p<p:",big)
edges=[tuple(f[s]) for s in S if all(q in big for q in f[s])]
print("large-large tiles:",edges)
import itertools
adj={p:set() for p in big}
for p,q in edges: adj[p].add(q); adj[q].add(p)
col={}
def bip():
    for s in big:
        if s in col: continue
        col[s]=0; st=[s]
        while st:
            u=st.pop()
            for v in adj[u]:
                if v not in col: col[v]=1-col[u]; st.append(v)
                elif col[v]==col[u]: return False,(u,v)
    return True,None
print("bipartite?",bip())
tri=[(a,b,c) for a,b,c in itertools.combinations(big,3) if b in adj[a] and c in adj[a] and c in adj[b]]
print("triangles:",tri)
