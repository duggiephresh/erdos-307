"""Independent checks for kloosterman/CUBEFREE.md (written from scratch, not reusing numerics.py)."""
import itertools, math, random, cmath, sys
import numpy as np
random.seed(7); np.random.seed(7)
def subsets(k): return [S for r in range(k+1) for S in itertools.combinations(range(k), r)]
def inv(x,m): return pow(x%m,-1,m)
def ok(b): print(("PASS " if b else "FAIL ")+sys._getframe(1).f_code.co_name if False else ("PASS" if b else "FAIL"), end=" ")

print("== 1. Lemma 2(a): (n+l t)^-1 == nbar - l t nbar^2 mod l^2, exhaustive l<=31 ==")
bad=0
for l in [3,5,7,11,13,17,19,23,29,31]:
    m=l*l
    for n in range(m):
        if n%l==0: continue
        for t in range(l):
            if inv(n+l*t,m)!=(inv(n,m)-l*t*inv(n,m)**2)%m: bad+=1
print("violations:",bad)

print("== 2. Lemma 2(b)(i)/(ii): Phi mod l^2 for shifts; exhaustive l in {5,7}, k=2,3 (random) ==")
bad=0
for l in [5,7]:
    m=l*l
    for k in (2,3):
        for _ in range(300):
            cs=[random.randrange(1,m) for _ in range(k)]
            # force V pattern
            pat=random.choice(['two','one','sq'])
            if pat=='two': cs[0]=l*random.randrange(1,l); cs[1]=l*random.randrange(1,l)
            if pat=='sq': cs[0]=m*random.randrange(1,3)
            if pat=='one':
                cs[0]=l*random.randrange(1,l)
                for j in range(1,k):
                    while cs[j]%l==0: cs[j]=random.randrange(1,m)
            for x in range(m):
                if any((x+sum(cs[i] for i in S))%l==0 for S in subsets(k)): continue
                Phi=sum((-1)**len(S)*inv(x+sum(cs[i] for i in S),m) for S in subsets(k))%m
                if pat in('two','sq'):
                    bad+= Phi!=0
                else:
                    c1=cs[0]//l
                    Psi=sum((-1)**len(T)*inv(x+sum(cs[1+i] for i in T),m)**2 for T in subsets(k-1))
                    bad+= Phi!=(l*c1*Psi)%m
print("violations:",bad)

print("== 3. Lemma 2(c): Lambda nonzero for j<l (exhaustive small), and degeneracy at j=l ==")
def Lam(bs,l):
    L=[0]*l
    for T in subsets(len(bs)):
        w=sum(bs[i] for i in T)%l; L[w]=(L[w]+(-1)**len(T))%l
    return L
viol=0; cnt=0
for l in [2,3,5,7]:
    for j in range(0,l):
        for bs in itertools.product(range(1,l),repeat=j):
            cnt+=1
            if all(v==0 for v in Lam(bs,l)): viol+=1
degen=[(l,) for l in [2,3,5,7] if all(v==0 for v in Lam([1]*l,l))]
print("tuples checked",cnt,"degenerate with j<l:",viol,"| degenerate examples with j=l, b=1..1:",degen)

print("== 4. Lemma 3 exhaustive over (c,a,u) for small l, k=1,2, e=1,2 ==")
def localL(l,e,a,cs):
    m=l**e; F=np.zeros(m,complex)
    for x in range(m):
        if any((x+sum(cs[i] for i in S))%l==0 for S in subsets(len(cs))): continue
        Phi=sum((-1)**len(S)*inv(x+sum(cs[i] for i in S),m) for S in subsets(len(cs)))%m
        F[x]=cmath.exp(2j*math.pi*a*Phi/m)
    return np.fft.ifft(F)*m  # sum F(x) e(+ux/m)
worst={}
for l in [3,5,7]:
  for e in (1,2):
    m=l**e
    for k in (1,2):
      if l<=k: continue
      shifts = list(itertools.product(range(m),repeat=k)) if (k==1 or m<=25) else [tuple(random.randrange(m) for _ in range(k)) for _ in range(200)]
      for cs in shifts:
        for a in [a for a in range(1,m) if a%l][:4]:
          L=localL(l,e,a,list(cs))
          V=sum(min(math.inf if c%m==0 and c==0 else (lambda c: (0 if c%l else (1 if (c//l)%l or e==1 else 2)))(c),e) for c in cs)
          V=0
          for c in cs:
              v=0; cc=c
              if cc%m==0: v=e
              else:
                  while cc%l==0 and v<e: cc//=l; v+=1
              V+=min(v,e)
          for u in range(m):
            g=math.gcd(u,m)
            val=abs(L[u])
            if V>=e: cls='T'; bd=2**k*g
            elif e==2 and V==1: cls='H'; bd=(2**(k+2)*l**1.5 if u%l==0 else 1e-9)
            else: cls='F'; bd=(2**(k+1)*l if e==2 else 2**(k+2)*l**0.5)
            r=val/bd
            key=(k,e,cls)
            if r>worst.get(key,(0,))[0]: worst[key]=(round(r,4),l,cs,a,u)
for kk in sorted(worst): print(kk,worst[kk])

print("== 5. Lemma 1 (iterated vdC) on random unimodular sequences, k=1,2,3 ==")
def lemma1(a,rs,Hs):
    k=len(rs); N=len(a)
    def shifted(seq,c):  # seq_n * conj(seq_{n+c}) supported on indices
        out={}
        for n,v in seq.items():
            if n+c in seq: out[n]=v*np.conj(seq[n+c])
        return out
    base={n:a[n] for n in range(N)}
    tot=0; M=1
    for H in Hs: M*=2*H
    for t in itertools.product(*[range(-H+1,H) for H in Hs]):
        s=base
        for j in range(k): s=shifted(s,t[j]*rs[j])
        tot+=abs(sum(s.values()))
    return abs(sum(a))**(2**k), (4*N)**(2**k-1)*tot/M
mx=0
for _ in range(60):
    N=random.randint(20,60); k=random.choice((1,2,3))
    rs=[random.randint(1,4) for _ in range(k)]; Hs=[max(1,min(4,N//r)) for r in rs]
    a=np.exp(2j*math.pi*np.random.rand(N)*random.choice((0.05,1)))
    lhs,rhs=lemma1(a,rs,Hs); mx=max(mx,lhs/rhs)
print("max LHS/RHS:",mx)
