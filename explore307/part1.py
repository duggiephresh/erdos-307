import sys, json, math
from lib import *
from sympy import primerange, isprime, nextprime, primepi
PR = list(primerange(2, 400000))
def first(pred, k): return [p for p in PR if pred(p)][:k]

fam = {}
fam['first-k'] = PR
fam['p=1 mod 4'] = [p for p in PR if p % 4 == 1]
fam['p=3 mod 4'] = [p for p in PR if p % 4 == 3]
fam['p=1 mod 3'] = [p for p in PR if p % 3 == 1]
fam['p=2 mod 3'] = [p for p in PR if p % 3 == 2]
fam['p=1 mod 6 (odd)'] = [p for p in PR if p % 6 == 1]
fam['p=1 mod 8'] = [p for p in PR if p % 8 == 1]
fam['p=1 mod 10'] = [p for p in PR if p % 10 == 1]
fam['p=3 mod 10'] = [p for p in PR if p % 10 == 3]
fam['p=7 mod 10'] = [p for p in PR if p % 10 == 7]
fam['p=1 mod 30'] = [p for p in PR if p % 30 == 1]
S = set(PR)
fam['twin (lesser)'] = [p for p in PR if p + 2 in S]
fam['twin (both)'] = sorted({p for p in PR if p + 2 in S} | {p + 2 for p in PR if p + 2 in S})
fam['Sophie Germain'] = [p for p in PR if isprime(2*p+1)]
fam['safe primes'] = [p for p in PR if isprime((p-1)//2) and p > 3]
fam['Mersenne exponents'] = [2,3,5,7,13,17,19,31,61,89,107,127,521,607,1279,2203,2281,3217,4253,4423,9689,9941,11213,19937,21701,23209,44497,86243,110503,132049,216091,756839,859433,1257787,1398269,2976221,3021377,6972593,13466917,20996011,24036583,25964951,30402457,32582657,37156667,42643801,43112609,57885161,74207281,77232917,82589933]
fam['Mersenne primes (small)'] = [2**e-1 for e in [2,3,5,7,13,17,19,31,61,89,107,127]]
fam['Fermat primes'] = [3,5,17,257,65537]
fam['Wieferich/Wall-Sun-Sun etc'] = [1093, 3511]
fam['Wilson primes'] = [5, 13, 563]
fam['Fibonacci primes'] = [2,3,5,13,89,233,1597,28657,514229]
fam['palindromic primes'] = [p for p in PR if str(p)==str(p)[::-1]]
fam['Chen primes'] = [p for p in PR if isprime(p+2) or len(factorint(p+2))==2 and sum(factorint(p+2).values())==2]
fam['Pythagorean primes (=1 mod4, same as above)'] = fam['p=1 mod 4']
fam['primes p with p-1 squarefree? (cyclic number primes) '] = [p for p in PR if all(e==1 for e in factorint(p-1).values()) ] if False else [p for p in PR if (p-1)%4!=0 and (p-1)%9!=0 and (p-1)%25!=0 and (p-1)%49!=0]
fam['Cuban (p=3k^2+3k+1)'] = [p for p in PR if any(3*k*k+3*k+1==p for k in range(1,400))]
fam['Proth/ k*2^n+1 small'] = [p for p in PR if isprime(p) and (p-1)%64==0]
fam['Pierpont-ish 2^a3^b+1'] = [p for p in PR if (lambda m: all(q in (2,3) for q in factorint(m)))(p-1)]
fam['isolated primes'] = [p for p in PR if p>3 and p-2 not in S and p+2 not in S]
# Giuga / PPN / Carmichael / Sylvester (explicit sets)
giuga = [30, 858, 1722, 66198, 2214408306, 24423128562, 432749205173838, 14737133470010574, 550843391309130318, 244197000982499715087866346, 554079914617070801288578559178, 1910667181420507984555759916338506]
def giuga_ok(N):
    f = factorint(N); 
    if any(e>1 for e in f.values()): return False
    s = sum(Fraction(1,p) for p in f) - Fraction(1, N)
    return s.denominator == 1
giuga = [g for g in giuga if giuga_ok(g)]
ppn = [2, 6, 42, 1806, 47058, 2214502422, 52495396602]
def ppn_ok(N):
    f = factorint(N); return sum(Fraction(1,p) for p in f)+Fraction(1,N) == 1
ppn = [g for g in ppn if ppn_ok(g)]
# Carmichael numbers (Korselt) < 3e6
def carm(limit):
    out=[]
    from sympy import factorint
    spf = list(range(limit+1))
    for i in range(2,int(limit**.5)+1):
        if spf[i]==i:
            for j in range(i*i,limit+1,i):
                if spf[j]==j: spf[j]=i
    for n in range(561, limit+1, 2):
        if spf[n]==n: continue
        m=n; ps=[]; ok=True
        while m>1:
            p=spf[m]; m//=p
            if m%p==0: ok=False;break
            ps.append(p)
        if ok and len(ps)>=3 and all((n-1)%(p-1)==0 for p in ps): out.append((n,ps))
    return out
car = carm(3_000_000)
# Sylvester sequence
syl = [2]
while len(syl) < 9: syl.append(syl[-1]**2 - syl[-1] + 1)
def syl_primes(n):   # primes dividing s_0..s_{n-1}
    ps=set()
    for s in syl[:n]:
        f, st = full_factor(s, 25)
        ps |= {p for p in f if p!='cof'}
    return sorted(ps)

sets = []   # (family, label, P)
for name, L in fam.items():
    for k in (4, 8, 15, 30, 60, 100, 150):
        if len(L) >= k: sets.append((name, 'first %d' % k, L[:k]))
for k in (1,2,3,4,5,6,7,8,9,10,11,12):
    if k <= len(giuga):
        P=set()
        for g in giuga[:k]: P |= set(factorint(g))
        sets.append(('Giuga primes union', 'first %d numbers' % k, sorted(P)))
for g in giuga: sets.append(('Giuga single', str(g), sorted(factorint(g))))
for k in range(1, len(ppn)+1):
    P=set()
    for g in ppn[:k]: P |= set(factorint(g))
    sets.append(('PPN primes union', 'first %d' % k, sorted(P)))
for g in ppn: sets.append(('PPN single', str(g), sorted(factorint(g))))
for n in (3,4,5,6,7,8):
    sets.append(('Sylvester primes', 's_0..s_%d' % (n-1), syl_primes(n)))
for cnt in (3,10,30,100,300):
    P=set()
    for n,ps in car[:cnt]: P|=set(ps)
    sets.append(('Carmichael union', 'first %d' % cnt, sorted(P)))
mx = max(car, key=lambda t: len(t[1]))
sets.append(('Carmichael single', 'most factors <3e6: %d' % mx[0], mx[1]))
for n,ps in car[:5]: sets.append(('Carmichael single', str(n), ps))
random.seed(1)
for k in (4,8,15,30,60,100,150):
    for t in range(3):
        sets.append(('CONTROL random primes<1e4', 'k=%d #%d' % (k,t), sorted(random.sample([p for p in PR if p<10000], k))))
for k in (30,60,100):
    sets.append(('CONTROL random primes<400', 'k=%d' % k, sorted(random.sample([p for p in PR if p<400], min(k, 78)))))

res = []
EXP_SM = sum(math.log(p)/(p-1) for p in SM) - 0   # E[ln of y-smooth part] for random n, large
print('E[ln smooth part] random n =', EXP_SM, file=sys.stderr)
rows = []
for fm, lab, P in sets:
    P = [int(p) for p in P]
    A, M = sigma(P)
    sg = Fraction(int(A), int(M))
    f, st = full_factor(A) if A.bit_length() < 330 else (None, 'big')
    if f is None:
        f, c = smooth_part(A); st = 'partial' if c != 1 else 'full'
        if c != 1: f['cof'] = c
    lnA = float(gmpy2.log(A)) if A > 1 else 0
    cof = f.get('cof', mpz(1))
    sm = {p:e for p,e in f.items() if p!='cof'}
    lnsm = sum(math.log(p)*e for p,e in sm.items() if p < YLIM)
    sqfree = all(e == 1 for e in sm.values()) and (st != 'partial' or True)
    inP = any(p in set(P) for p in sm)   # must be False (gcd(A,M)=1) -- sanity check
    row = dict(fam=fm, label=lab, k=len(P), sigma=float(sg), lnA=lnA, lnsmooth=lnsm, status=st,
               omega=len(sm), sqfree_smooth=sqfree, maxexp=max(sm.values()) if sm else 0, sanity_gcd_ok=not inP)
    if st == 'full':
        Q = [p for p in sm]
        row['rad_defect'] = None
        sQ = sum(Fraction(1, p) for p in Q)
        prod = sg * sQ
        row['sigmaQ'] = float(sQ); row['prod'] = float(prod); row['defect'] = float(abs(prod - 1))
        # B = numerator of sigma_Q; count P primes dividing B
        B = sQ.numerator
        row['P_dividing_B'] = sum(1 for p in P if B % p == 0)
        row['Q_in_P'] = sum(1 for q in Q if q in set(P))
    rows.append(row)
    print(json.dumps(row), flush=True)
json.dump(rows, open('part1_rows.json', 'w'))
