import sys, re
from ring import Ring, RINGS, check
inv = {v:k for k,v in RINGS.items()}
seen=set(); n=0; bad=0
for f in sys.argv[1:]:
    for line in open(f):
        if not line.startswith('HIT'): continue
        t,nn = map(int, re.search(r't=(-?\d+) n=(\d+)', line).groups())
        R = Ring(inv[(t,nn)])
        Qs, Ps = line.split('Q=')[1].split(' P=')
        Q=[tuple(map(int,x.split(','))) for x in re.findall(r'\[(-?\d+,-?\d+)\]',Qs)]
        P=[tuple(map(int,x.split(','))) for x in re.findall(r'\[(-?\d+,-?\d+)\]',Ps)]
        ok = check(R,P,Q); n+=1
        if not ok: bad+=1; print('FAIL',line.strip())
        key=(R.name, frozenset(map(R.canon,P)), frozenset(map(R.canon,Q)))
        key2=(R.name, key[2], key[1])
        if key not in seen and key2 not in seen:
            seen.add(key)
            normP=1
            for x in P+Q: normP*=R.N(x)
            print(R.name,'|P|=%d |Q|=%d normprod=%d'%(len(P),len(Q),normP),'P=',P,'Q=',Q)
print('verified',n,'failed',bad,'distinct (P,Q) up to swap',len(seen))
