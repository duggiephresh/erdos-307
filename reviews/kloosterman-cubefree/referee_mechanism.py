"""Mechanism test: q = l^2 * m, N ~ l^1.2 (so l > N^{1/2}, l <= N^{1-eps}).
One vdC step with shift r: D(r) = (1/2H) sum_{|t|<H} |sum_n a_n conj(a_{n+tr})|, a_n = 1[(n,q)=1] e(h nbar/q).
Theorem-1 prediction (k=1): t!=0 terms ~ N sqrt(g/q) + sqrt(q/g) log q with g = gcd(q, r t)-ish."""
import math, numpy as np, random
random.seed(3)
def run(l, m, expo, reps=3):
    q=l*l*m; N=int(l**expo); X=random.randrange(q)
    n=np.arange(X, X+N+2*N)  # room for shifts
    for _ in range(reps):
        h=random.randrange(1,q)
        while math.gcd(h,q)!=1: h=random.randrange(1,q)
        vals=np.zeros(len(n),complex)
        for i,x in enumerate(n):
            if math.gcd(int(x),q)==1: vals[i]=np.exp(2j*np.pi*(h*pow(int(x),-1,q)%q)/q)
        a=vals[:N]; S=abs(a.sum())
        out=[]
        for r in (1, l):
            H=max(1,N//r); H=min(H,60)
            ts=[t for t in range(-H+1,H) if t!=0]
            D=np.mean([abs(np.sum(a*np.conj(vals[t*r:t*r+N]))) if t>0 else abs(np.sum(a[-t*r:]*np.conj(a[:N+t*r]))) for t in ts])
            g=l if r==l else 1
            pred=N*math.sqrt(g/q)+math.sqrt(q/g)
            out.append((r,H,round(D,1),round(pred,1)))
        print(f"l={l} m={m} q={q} N={N} (l=N^{math.log(l)/math.log(N):.2f}) |S|={S:.1f} sqrtN={math.sqrt(N):.1f} sqrt(q)={math.sqrt(q):.0f}  [r,H,D(t!=0 avg),N*sqrt(g/q)+sqrt(q/g)] {out}")
for l,m in [(1009,6),(2003,6),(1009,30),(4001,2)]:
    run(l,m,1.2)
