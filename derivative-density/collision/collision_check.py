# Collision-count numerics.
# (F) falsity of raw (E): subfamily m = l1*l2 (l_i primes in [y,2y]), p prime in (L/2, L], n = m p.
#     pigeonhole: z = m'p + m <= 4yL + 4y^2; E >= D^2 / zmax.  Report E/D, (E-D)/D vs D/zmax.
# (G) split of the critical-range energy by sigma(m): E_bin vs Poisson-normalized D_bin + D_bin^2/Z_bin.
# (P) m prime: E vs X*M.
import numpy as np, sys, math, time
def primes(N):
    s = np.ones(N+1, bool); s[:2] = False
    for i in range(2, math.isqrt(N)+1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0].astype(np.int64)
def energy(z):
    _, c = np.unique(z, return_counts=True); c = c.astype(float)
    return float(np.sum(c*c)), int(c.max())
mode = sys.argv[1]
if mode == "F":
    for X in [1e10, 1e12, 1e14, 1e16]:
        th = 0.4; L = int(X**th); y = int(X**((1-th)/2) / 2)   # m ~ y^2..4y^2 ~ X^{0.6}, y < L/4
        pr = primes(max(L, 2*y)+1)
        ls = pr[(pr >= y) & (pr < 2*y)]; ps = pr[(pr > L//2) & (pr <= L)]
        a, b = np.meshgrid(ls, ls); sel = a < b; a = a[sel]; b = b[sel]
        mp = a*b; mq = a+b
        D = len(mp)*len(ps)
        if D > 3e8: print(f"X={X:.0e} D={D:.2e} too big, skip"); continue
        z = (mq[:,None]*ps[None,:] + mp[:,None]).ravel()
        E, mx = energy(z)
        print(f"F X={X:.0e} y={y} L={L} #m={len(mp)} #p={len(ps)} D={D} E/D={E/D:.4f} maxR={mx} "
              f"pigeonhole D/zrange={D/(z.max()-z.min()):.4f}  (E-D)/D={(E-D)/D:.4f}  X*L^0.5/D={X*L**0.5/D:.2e} E/(X)={E/X:.3e}", flush=True)
if mode == "G":
    X = int(float(sys.argv[2])); th = float(sys.argv[3]); M = int(X**(1-th)); L = X//M
    N = 2*M+2
    pr = primes(N); sqf = np.ones(N+1, bool); sqf[0] = False
    for q in pr[pr <= math.isqrt(N)]: sqf[q*q::q*q] = False
    der = np.zeros(N+1, np.int64); lpf = np.zeros(N+1, np.int64)
    for p in pr: p=int(p); der[p::p] += np.arange(1, N//p+1, dtype=np.int64); lpf[p::p] = p
    isp = np.zeros(N+1, bool); isp[pr] = True
    ms = np.nonzero(sqf)[0]; ms = ms[(ms >= M) & (ms < 2*M) & ~isp[ms]]
    P = pr[pr <= L]; rm=[]; rp=[]
    for mm in ms:
        mm=int(mm); x = X//mm; lo=int(lpf[mm])
        ps = P[(P > lo) & (P <= x)]
        if len(ps): rm.append(np.full(len(ps), mm)); rp.append(ps)
    mv = np.concatenate(rm); pv = np.concatenate(rp); z = der[mv]*pv + mv; sig = der[mv]/mv
    E, mx = energy(z); D = len(z)
    print(f"G X={X:.0e} th={th} M={M} L={L} D={D} E/D={E/D:.4f}")
    edges = [0, 0.02, 0.05, 0.1, 0.2, 0.4, 0.8, 10]
    for lo, hi in zip(edges[:-1], edges[1:]):
        s = (sig >= lo) & (sig < hi)
        if s.sum() < 2: continue
        zz = z[s]; Eb, _ = energy(zz); Db = len(zz); Zb = zz.max()-zz.min()+1
        # cross-bin collisions ignored (only lowers); Poisson-normalised ratio
        print(f"  sigma[{lo},{hi}) D={Db} E/D={Eb/Db:.4f} offdiag={Eb-Db:.0f} poisson D^2/Z={Db*Db/Zb:.1f} "
              f"ratio offdiag/(D^2/Z)={(Eb-Db)/max(Db*Db/Zb,1e-9):.2f}")
