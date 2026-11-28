# Referee toy run of the BARRIER.md construction at accessible scales (not the asymptotic regime):
# base pair (Lemma 5) at Q_L = 10^6, then 4 pins via Lemma 4 with Q' = Q^(4/3).
# mpmath at 300 digits; all window margins are >= 1e-25 relative, so rounding is irrelevant.
import mpmath as mp
from sympy import primerange, nextprime, prevprime
mp.mp.dps = 300
Q = mp.mpf(10)**6
sm = mp.mpf(1)/2 + mp.mpf(1)/3 + mp.mpf(1)/5
base = list(primerange(7, 272))
sk = mp.fsum([mp.mpf(1)/l for l in base])
D = 1 - sm*sk
adj = 0
lo, hi = int(4*Q)+1, int(Q**(mp.mpf(4)/3)/2)
for l in primerange(lo, hi):
    nd = D - sm/l
    if nd >= mp.mpf('0.62')/Q:
        D = nd; sk += mp.mpf(1)/l; adj += 1
    if D <= mp.mpf('0.89')/Q: break
print(f"Lemma5 at Q=1e6: adjoined {adj} primes from G_Q, last {l}; D*Q = {mp.nstr(D*Q,8)} (need [0.62,0.89]); sigma(k0)={mp.nstr(sk,10)} < 30/31={mp.nstr(mp.mpf(30)/31,10)}")
ok = True
mprimes, kprimes = [], []
for step in range(4):
    Qp = Q**(mp.mpf(4)/3)
    into_m = (step % 2 == 0)   # alternate (parity relative to L is immaterial for the check)
    c = sk if into_m else sm
    L_end = c/(D - mp.mpf('0.6')/Qp); R_end = c/(D - mp.mpf('0.9')/Qp)
    q = nextprime(int(mp.ceil(L_end)) - 1)
    inI = q <= R_end
    nD = D - c/q
    inW = mp.mpf('0.6')/Qp <= nD <= mp.mpf('0.9')/Qp
    cnt = None
    if Q < 1e9:
        cnt = sum(1 for _ in primerange(int(mp.ceil(L_end)), int(mp.floor(R_end))+1))
    print(f"step {step}: Q={mp.nstr(Q,6)}  I=[{mp.nstr(L_end/Q,6)}Q, {mp.nstr(R_end/Q,6)}Q] len/Q^(2/3)={mp.nstr((R_end-L_end)/Q**(mp.mpf(2)/3),5)}"
          f"  q={q} in I:{inI}  newD*Q'={mp.nstr(nD*Qp,6)} in W:{inW}  #primes in I={cnt} (bound Q^(2/3)/(6log2Q)={mp.nstr(Q**(mp.mpf(2)/3)/(6*mp.log(2*Q)),5)})")
    ok &= inI and inW and (Q < L_end) and (R_end < 2*Q)
    if into_m: sm += mp.mpf(1)/q
    else: sk += mp.mpf(1)/q
    D = nD; Q = Qp
print("sigma(m) =", mp.nstr(sm, 12), " sigma(k) =", mp.nstr(sk, 12), " all steps OK:", ok)
