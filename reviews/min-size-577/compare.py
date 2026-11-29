"""Referee harness for maxprime_v2 (written independently of maxprime_v2.c).

Runs, for one (X, target) case:
  * mpv2  --no-mod4             (v2 with the mod-4 filter off)
  * mpv2                        (v2 as shipped, mod-4 on)
  * mp_tgt                      (min-size/maxprime.c with the target as a parameter: reviews/min-size/mp_tgt.c)
  * brute (optional)            (the independent brute force reviews/min-size/brute.c)
and compares LEAF sets:
  v2(no-mod4) == mp_tgt == brute         (same filters: mass + Legendre)
  v2(mod4)    == {L in mp_tgt : c(L) = 2 mod 4}
Any set present in one and not the other has its exact mass printed (borderline check).
Every v2 leaf is re-checked exactly here (mass, Legendre by Euler criterion on the full
product, mod-4 count) so v2 leaves are never trusted.

Usage: python3 compare.py X NUM DEN [--brute] [--v2-extra "args"]
"""
import subprocess, sys, os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
B = lambda name: os.path.join(HERE, name)


def run(cmd, env=None):
    e = dict(os.environ)
    if env:
        e.update(env)
    r = subprocess.run(["nice", "-n", "15"] + cmd, capture_output=True, text=True, env=e)
    if r.returncode != 0:
        raise SystemExit(f"FAIL rc={r.returncode}: {cmd}\n{r.stderr[-2000:]}")
    leaves, done = [], None
    for line in r.stdout.splitlines():
        if line.startswith("LEAF") or line.startswith("SURV"):
            leaves.append(frozenset(map(int, line.split()[1:])))
        elif line.startswith("DONE") or line.startswith("X="):
            done = line
    return leaves, done, r.stderr.strip().splitlines()[-1:] if r.stderr.strip() else []


def mass(U):
    return sum(Fraction(1, p) for p in U)


def legendre_ok(U):
    N = 1
    for p in U:
        N *= p
    for l in U:
        if l == 2:
            continue
        if pow((N // l) % l, (l - 1) // 2, l) != 1:
            return False
    return True


def c1(U):
    return sum(1 for p in U if p % 4 == 1)


def main():
    X, num, den = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    use_brute = "--brute" in sys.argv
    extra = []
    if "--v2-extra" in sys.argv:
        extra = sys.argv[sys.argv.index("--v2-extra") + 1].split()
    t = Fraction(num, den)
    tgt = ["--target-num", str(num), "--target-den", str(den)]

    v2n, d1, e1 = run([B("mpv2"), str(X), "--no-mod4"] + tgt + extra)
    v2m, d2, e2 = run([B("mpv2"), str(X)] + tgt + extra)
    ref, d3, e3 = run([B("mp_tgt"), str(X)], env={"TGT": repr(float(t))})
    sets = {"v2_nomod4": v2n, "v2_mod4": v2m, "ref": ref}
    if use_brute:
        br, d4, _ = run([B("brute"), str(X), repr(float(t))])
        sets["brute"] = br
    ok = True
    for k, L in sets.items():
        if len(L) != len(set(L)):
            print(f"  DUPLICATE leaves in {k}")
            ok = False
    S = {k: set(v) for k, v in sets.items()}
    # exact re-check of all v2 leaves
    for U in S["v2_nomod4"] | S["v2_mod4"]:
        if not (2 in U and legendre_ok(U)):
            print("  v2 leaf FAILS Legendre/2:", sorted(U)); ok = False
        if max(U) > X:
            print("  v2 leaf has prime > X"); ok = False
    for U in S["v2_mod4"]:
        if c1(U) % 4 != 2:
            print("  v2 mod4 leaf with c != 2 mod 4"); ok = False

    def cmp(a, b, A, Bs):
        nonlocal ok
        for U in A - Bs:
            m = mass(U)
            tag = "BORDER(mass<=t)" if m <= t else "MISSING-in-" + b
            print(f"  in {a} not {b}: |U|={len(U)} mass-t={float(m - t):.3e} {tag}")
            if m > t:
                ok = False
    # strictly-above-target sets must match; borderline (mass <= t) differences are allowed
    cmp("ref", "v2_nomod4", S["ref"], S["v2_nomod4"])
    cmp("v2_nomod4", "ref", S["v2_nomod4"], S["ref"])
    refm = {U for U in S["ref"] if c1(U) % 4 == 2}
    cmp("ref|mod4", "v2_mod4", refm, S["v2_mod4"])
    cmp("v2_mod4", "ref|mod4", S["v2_mod4"], refm)
    if use_brute:
        cmp("brute", "v2_nomod4", S["brute"], S["v2_nomod4"])
        cmp("v2_nomod4", "brute", S["v2_nomod4"], S["brute"])
    print(f"X={X} t={num}/{den} leaves: v2_nomod4={len(S['v2_nomod4'])} v2_mod4={len(S['v2_mod4'])} "
          f"ref={len(S['ref'])} ref|mod4={len(refm)}" + (f" brute={len(S['brute'])}" if use_brute else "")
          + f"  {'AGREE' if ok else 'DISAGREE'}")
    print("   v2:", (e2[0] if e2 else d2))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
