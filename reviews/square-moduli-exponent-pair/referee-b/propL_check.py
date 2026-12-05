# Independent check of (i) exact mod-p^2 stationary phase and (ii) Proposition L (4-fold correlation)
# F(x) = 1[p∤x(x+tau)] e_{p^2}(A/x + B/(x+tau)),  Phi(y) = p^-1 sum_x F(x) e_{p^2}(y x)
import numpy as np, random, sys
def inv(a,m): return pow(a%m,-1,m)
def F(p,A,B,tau):
    q=p*p; v=np.zeros(q,complex)
    for x in range(q):
        if x%p==0 or (x+tau)%p==0: continue
        v[x]=np.exp(2j*np.pi*((A*inv(x,q)+B*inv(x+tau,q))%q)/q)
    return v
def Phi_all(p,v):
    q=p*p; # Phi(y)=p^-1 sum_x v[x] e(xy/q): numpy ifft has + sign and 1/q
    return np.fft.ifft(v)*q/p
def fprime_mod_p(p,A,B,tau,x):  # f'(x) mod p, f=A/x+B/(x+tau)
    return (-A*inv(x*x,p)-B*inv((x+tau)**2,p))%p
def Phi_formula(p,A,B,tau,y):
    q=p*p; s=0
    for x0 in range(p):
        if x0%p==0 or (x0+tau)%p==0: continue
        if (fprime_mod_p(p,A,B,tau,x0)+y)%p==0:
            s+=np.exp(2j*np.pi*((A*inv(x0,q)+B*inv(x0+tau,q)+y*x0)%q)/q)
    return s
def fprime_const(p,A,B,tau):
    vals={fprime_mod_p(p,A,B,tau,x) for x in range(p) if x%p and (x+tau)%p}
    return len(vals)<=1
def Lmax(p,Ph,c1,c2):
    q=p*p; idx=np.arange(q)
    G=Ph*np.conj(Ph[(idx+c1)%q])*np.conj(Ph[(idx+c2)%q])*Ph[(idx+c1+c2)%q]
    L=np.fft.fft(G)  # sum_y G(y) e(-uy/q); max over u same set
    return np.abs(L)
random.seed(1)
worst_sp=0
out=[]
for p in [5,7,11,13,17,19,23,29,31]:
    q=p*p
    cases=[]
    for _ in range(6):
        cases.append(('generic',random.randrange(q),random.randrange(q),random.randrange(1,q)))
    a=random.randrange(1,q); t=random.randrange(1,q)
    cases+= [('A=-B',a,-a,t),('A=B',a,a,t),('B=0',a,0,t),('tau=0 mod p',a,random.randrange(q),p*random.randrange(1,p)),
             ('tau=0 mod p2',a,random.randrange(q),0),('A=0modp',p*random.randrange(p),random.randrange(1,q),t),
             ('A=-B mod p only',a,-a+p*random.randrange(1,p),t)]
    for name,A,B,tau in cases:
        A%=q;B%=q;tau%=q
        v=F(p,A,B,tau); Ph=Phi_all(p,v)
        # stationary phase exactness on a few y (all y for p<=13)
        ys=range(q) if p<=13 else random.sample(range(q),40)
        for y in ys:
            worst_sp=max(worst_sp,abs(Ph[y]-Phi_formula(p,A,B,tau,y)))
        if fprime_const(p,A,B,tau):
            out.append((p,name,'f\' const mod p -> not class m; skipped'));continue
        sup=np.abs(Ph).max()
        # shifts: generic, degenerate, c1=-c2, c1=c2, 2c, plus exhaustive-ish over c mod p for p<=11
        shifts=[]
        if p<=11:
            shifts=[(c1,c2) for c1 in range(1,p) for c2 in range(1,p)]
        else:
            shifts=[(random.randrange(1,p),random.randrange(1,p)) for _ in range(30)]
            c=random.randrange(1,p); shifts+=[(c,-c),(c,c),(c,2*c),(c,(p-1)//2*c)]
        gen=0
        for c1,c2 in shifts:
            # lift by random multiple of p so c is a general residue mod p^2 with p∤c
            C1=(c1+p*random.randrange(p))%q; C2=(c2+p*random.randrange(p))%q
            gen=max(gen,Lmax(p,Ph,C1,C2).max()/p)
        # degenerate shifts
        deg=[]
        for C1,C2 in [(p*random.randrange(1,p),random.randrange(1,p)),(0,random.randrange(1,p)),(p,p),(0,0)]:
            Lm=Lmax(p,Ph,C1%q,C2%q); deg.append(round(Lm.max()/p,2))
        out.append((p,name,'sup|Phi|=%.3f'%sup,'max|L|/p generic=%.3f'%gen,'degenerate max|L|/p',deg))
for o in out: print(*o)
print('stationary-phase max error',worst_sp)
