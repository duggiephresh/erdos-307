# Independent numerical checks for SUBEXP.md (second review). numpy FFTs only.
import numpy as np, math, itertools, sys
from sympy import factorint, divisor_count
def tau(n): return int(divisor_count(n))
def inv_table(q):
    inv = np.zeros(q, dtype=np.int64); ok = np.zeros(q, bool)
    for x in range(q):
        if math.gcd(x, q) == 1: inv[x] = pow(x, -1, q); ok[x] = True
    return inv, ok
print("== [E] |K(u,v;q)| <= tau(q) sqrt(q), gcd(u,q)=1 (K(u,v)=K(1,uv)); prime powers and mixed q > 300 ==")
worst = 0
for q in [512,1024,2048,4096,729,2187,6561,625,3125,343,2401,1331,2197,289*4,900,5184,4*9*49,8*27*25,44100]:
    inv, ok = inv_table(q)
    f = np.where(ok, np.exp(2j*np.pi*inv/q), 0)
    K = q*np.fft.ifft(f)                      # K[v] = sum_x f(x) e(vx/q)
    r = np.abs(K).max()/(tau(q)*math.sqrt(q)); worst = max(worst, r)
    # also sharper: compare with 2*sqrt(q) (Weil-type for odd prime powers) for info
    print(f"q={q:6d} {dict(factorint(q))}: max|K|/(tau sqrt q)={r:.4f}  max|K|/sqrt q={np.abs(K).max()/math.sqrt(q):.4f}")
print("worst ratio", round(worst,4))

def S_all(d, P):
    q = d*d; inv, ok = inv_table(q)
    N = np.zeros(q)
    for n in range(P+1, 2*P+1):
        if math.gcd(n, d) == 1: N[inv[n % q]] += 1
    return q*np.fft.ifft(N), N   # S[h] = sum_c N_c e(hc/q)
def W(q, t): return 2*tau(q)*math.sqrt(t)*(1+math.log(t))
print("\n== Lemma 2 at every h, incl. degenerate h (q1 small) ==")
for d in [30, 42, 66, 70, 105, 210]:
    q = d*d
    for P in [50, 400, 3000, 60000]:
        S, N = S_all(d, P)
        worst = 0; worstdeg = 0
        for h in range(q):
            q1 = q//math.gcd(h, q)
            b = tau(d)*(P/q1 + W(q, q1)); r = abs(S[h])/b
            worst = max(worst, r)
            if q1 <= d: worstdeg = max(worstdeg, r)
        print(f"d={d} q={q} P={P}: max|S|/bound={worst:.3f}  (degenerate q1<=d: {worstdeg:.3f})")
print("\n== Lemma 3, k=3, exact max_C M vs bound (Y largest allowed) ==")
for d in [30, 42, 70]:
    q = d*d
    for Ps in [(500,700,600),(3000,2500,4000),(20000,15000,30000)]:
        Ss = [S_all(d, P)[0] for P in Ps]
        prod = Ss[0]*Ss[1]*Ss[2]
        M = np.real(np.fft.fft(prod))/q           # M[C] = (1/q) sum_h e(-hC/q) prod S
        Mmax = M.max()
        # largest Y with Y*W(q,Y) <= min P
        lo, hi = 1.0, float(q)
        if W(q,1)*1 > min(Ps): print("  Y<1, skip"); continue
        for _ in range(60):
            mid = (lo+hi)/2
            if mid*W(q,mid) <= min(Ps): lo = mid
            else: hi = mid
        Y = lo; k = 3; t = tau(d)
        ck = sum(s**(1-k) for s in range(1, q+1) if q % s == 0)
        bound = ck*(2*t)**k*Ps[0]*Ps[1]*Ps[2]/q + t**(k-2)*(Ps[2]/Y + W(q,q))*(math.sqrt(Ps[0])+Ps[0]/d)*(math.sqrt(Ps[1])+Ps[1]/d)
        print(f"d={d} P={Ps}: max_C M={Mmax:.1f}, trivial prod/q={Ps[0]*Ps[1]*Ps[2]/q:.1f}, bound={bound:.3g}, ratio={Mmax/bound:.4f}")
