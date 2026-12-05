# Referee's independent check of (i) the mod p^2 local dual formula and (ii) Proposition L (4-fold correlation)
# Run with /usr/bin/python3 (numpy). Duals computed by BRUTE FORCE from the definition (not the author's formula).
import numpy as np, sys, itertools, random
def dual_brute(p,A,B,tau):
    q=p*p; x=np.arange(q)
    adm=(x%p!=0)&((x+tau)%p!=0)
    xi=np.array([pow(int(v),-1,q) if a else 0 for v,a in zip(x,adm)])
    xt=np.array([pow(int(v+tau)%q,-1,q) if a else 0 for v,a in zip(x,adm)])
    f=(A*xi+B*xt)%q
    # Phi(y) = p^{-1} sum_x adm e((f(x)+y x)/q)  for all y: inverse-DFT style
    vec=np.where(adm,np.exp(2j*np.pi*f/q),0)
    Phi=np.array([ (vec*np.exp(2j*np.pi*y*x/q)).sum() for y in range(q)])/p
    return Phi
def dual_sp(p,A,B,tau):
    # referee's own stationary-phase formula
    q=p*p; out=np.zeros(q,complex)
    for y in range(q):
        s=0
        for x0 in range(p):
            if x0%p==0 or (x0+tau)%p==0: continue
            fp=(-A*pow(x0*x0,-1,p)-B*pow((x0+tau)**2,-1,p))%p
            if (fp+y)%p==0:
                fx=(A*pow(x0,-1,q)+B*pow(x0+tau,-1,q))%q
                s+=np.exp(2j*np.pi*(fx+y*x0)/q)
        out[y]=s
    return out
def Lall(Phi,c1,c2):
    q=len(Phi); y=np.arange(q)
    G=Phi*np.conj(Phi[(y+c1)%q])*np.conj(Phi[(y+c2)%q])*Phi[(y+c1+c2)%q]
    # L(u)=sum_y G(y) e(uy/q)  -> q*ifft
    return np.abs(np.fft.ifft(G)*q)
if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="sp":
        worst=0
        for p in (2,3,5,7,11,13):
            for (A,B,tau) in [(1,0,0),(3,5,2),(2,p,3),(4,1,p),(1,1,p),(1,p*p-1+p,p),(5,2,7)]:
                if A%p==0 and B%p==0: continue
                d=np.max(np.abs(dual_brute(p,A,B,tau)-dual_sp(p,A,B,tau))); worst=max(worst,d)
                if d>1e-8: print("MISMATCH",p,(A,B,tau),d)
        print("sp formula vs brute max err (p in 2..13 incl. p=2,3):",worst)
    if mode=="L":
        random.seed(7)
        for p in map(int,sys.argv[2:]):
            q=p*p
            types=[(1,0,0),(3,5,2),(2,p,3),(4,1,p),(1,2,p),(7,p*3,p+5),(1,q-1,1)]  # incl. tau=0 mod p, A=0 mod p, A+B=0 mod q? (1,q-1,1): A+B=0
            for (A,B,tau) in types:
                if A%p==0 and B%p==0: continue
                # skip if f' const mod p (Q1/P0 class)
                Phi=dual_brute(p,A,B,tau) if p<=13 else dual_sp(p,A,B,tau)
                gen=0; arg=None; degmax=0; degbad=0
                shifts=set()
                for c1 in range(1,p):  # adversarial families
                    for c2 in (c1,-c1,2*c1,-2*c1,c1+p,-c1+p, p-c1*c1%p, 1):
                        shifts.add((c1%q,c2%q))
                for _ in range(400): shifts.add((random.randrange(q),random.randrange(q)))
                for k in range(1,p):
                    for c2 in (1,2,k,-k, p*k):
                        shifts.add(((p*k)%q,c2%q)); shifts.add((0,c2%q))
                for (c1,c2) in shifts:
                    if c1==0 and c2==0: continue
                    v=Lall(Phi,c1,c2)
                    if c1%p and c2%p:
                        m=v.max()/p
                        if m>gen: gen,arg=m,(c1,c2)
                    else:
                        big=set(u%p for u in range(q) if v[u]>40*p)
                        degbad=max(degbad,len(big)); 
                        vv=[v[u] for u in range(q) if u%p not in big]
                        degmax=max(degmax,max(vv)/p if vv else 0)
                print(f"p={p} type={(A,B,tau)} sup|Phi|={np.abs(Phi).max():.3f} generic max|L|/p={gen:.3f} at {arg}; degenerate: max #bad u mod p={degbad}, max off-bad |L|/p={degmax:.2f}",flush=True)
