# Checks of the local (mod p^2) facts used in NOTES.md. Standard library only.
import cmath, math, random, sys
def e(t): return cmath.exp(2j*math.pi*t)
def inv(a,m): return pow(a%m,-1,m)

def phase_tab(p,A,B,tau):
    """f(x)=A/x+B/(x+tau) mod p^2 on admissible x (x, x+tau units mod p)."""
    q=p*p; tab={}
    for x in range(q):
        if x%p==0 or (x+tau)%p==0: continue
        tab[x]=(A*inv(x,q)+B*inv(x+tau,q))%q
    return tab

def Phi_brute(p,tab,y):
    q=p*p
    return sum(e((v+y*x)/q) for x,v in tab.items())/p

def Phi_sp(p,A,B,tau,tab,y):
    # stationary phase: sum over x0 mod p admissible with f'(x0)+y = 0 mod p of e((f(x0)+y x0)/p^2)
    q=p*p; s=0
    for x0 in range(p):
        if x0%p==0 or (x0+tau)%p==0: continue
        fp=(-A*inv(x0*x0,p)-B*inv((x0+tau)**2,p))%p
        if (fp+y)%p==0: s+=e((tab[x0]+y*x0)/q)
    return s

def check_sp():
    worst=0
    for p in (5,7,11,13):
        for (A,B,tau) in [(1,0,0),(3,5,2),(2,p,3),(4,1,p),(1,2,p*3+1)]:
            if (A%p==0 and B%p==0): continue
            tab=phase_tab(p,A,B,tau)
            for y in range(p*p):
                d=abs(Phi_brute(p,tab,y)-Phi_sp(p,A,B,tau,tab,y)); worst=max(worst,d)
    print("stationary-phase formula, max |brute - formula| =",worst)

def L(p,Phi,c1,c2,u):
    q=p*p
    return sum(Phi[y]*Phi[(y+c1)%q].conjugate()*Phi[(y+c2)%q].conjugate()*Phi[(y+c1+c2)%q]*e(u*y/q) for y in range(q))

def check_L(p,A,B,tau,trials=None):
    q=p*p; tab=phase_tab(p,A,B,tau)
    Phi=[Phi_sp(p,A,B,tau,tab,y) for y in range(q)]
    supPhi=max(abs(z) for z in Phi)
    gen=0; deg={}
    for c1 in range(1,q):
        for c2 in range(1,q):
            if trials and random.random()>trials: continue
            vals=[abs(L(p,Phi,c1,c2,u)) for u in range(q)]
            m=max(vals)/p
            if c1%p and c2%p: gen=max(gen,m)
            else:
                big=sorted(set(u%p for u in range(q) if vals[u]>40*p))
                key=(c1%p==0,c2%p==0,c1%q==0,c2%q==0)
                deg.setdefault(key,[0,0]); deg[key][0]=max(deg[key][0],m); deg[key][1]=max(deg[key][1],len(big))
    return supPhi,gen,deg

if __name__=="__main__":
    check_sp()
    random.seed(1)
    for p,frac in ((7,None),(11,0.08),(13,0.03)):
        for (A,B,tau) in [(1,0,0),(3,5,2),(2,p,3),(4,1,p)]:
            s,g,d=check_L(p,A,B,tau,frac)
            print(f"p={p} (A,B,tau)={(A,B,tau)}: sup|Phi|={s:.3f}  generic max_u|L|/p={g:.3f}  degenerate {{key:(max|L|/p, #bad u mod p)}}={ {k:(round(v[0],2),v[1]) for k,v in d.items()} }")
            sys.stdout.flush()
