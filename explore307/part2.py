import numpy as np, sys, json, math, random
from sympy import primerange
PR = list(primerange(2, 3000))
def subset_sums(vals):
    s = np.zeros(1)
    for v in vals: s = np.concatenate([s, s + v])
    return s
def trial(U, V, r0):
    su = subset_sums([1.0/p for p in U]); sv = np.sort(subset_sums([1.0/p for p in V]))
    su = su[su > 1e-9]
    idx = np.searchsorted(sv, r0/su)
    best = np.inf
    for d in (-1, 0):
        j = np.clip(idx+d, 0, len(sv)-1)
        best = min(best, np.abs(su*sv[j]-r0).min())
    W = 1e-4
    while True:
        lo = np.searchsorted(sv, (r0-W)/su); hi = np.searchsorted(sv, (r0+W)/su)
        cnt = float((hi-lo).sum())
        if cnt >= 3000 or W > 0.05: break
        W *= 2
    return best, cnt/(2*W), len(su)*len(sv), cnt, W
if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1])); m = int(sys.argv[2]); T = int(sys.argv[3]); extra = int(sys.argv[4])
    for r0 in (0.3, 0.5, 0.7, 0.8):
        for t in range(T):
            pool = rng.sample(PR[:2*m+extra], 2*m); rng.shuffle(pool)
            best, f, N, cnt, W = trial(pool[:m], pool[m:], r0)
            print(json.dumps(dict(r0=r0, m=m, best=best, f=f, N=N, cnt=cnt, W=W, X=2*best*f, Nf=N*f)), flush=True)
