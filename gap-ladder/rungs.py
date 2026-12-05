#!/usr/bin/env python3
"""Exponent bookkeeping for the gap ladder (gap-ladder/NOTE.md). Python 3, standard library only.

All logarithms are in units of log u0 (u0 = the target of the starting state); polylogarithmic losses are dropped,
except in the loss runs at the end, which subtract eps*L per step.

Theorem 1 (single chain, Section 4):  gamma_1 = 1/2,  gamma_{n+1} = L_{n-1} - gamma_n,  L_n = 2 L_{n-1} - gamma_n.
Theorems 2 and 3 (tree, Sections 5-7): generation 1 has one parent, so kappa_1 = gamma_1 = 1/2, L_1 = 3/2, and the
parent spacing at generation 2 has exponent L_0 = 1. For n >= 2:
    L_n = 2 L_{n-1} - gamma_n,   2 gamma_{n+1} = L_n - kappa_n,
    Lemma B  (Theorem 2): kappa_n = min(2 g, k/2 + g, k + L_{n-2} - g)
    Lemma B'' (Theorem 3): kappa_n = min(k + g, 2 g, L_{n-1} - g, k + L_{n-2} - g)
with g = gamma_n, k = kappa_{n-1}. log D gains gamma_n and log S gains L_{n-1} per generation, so the exponent of
D against S is the limit of sum(gamma)/sum(L).
"""
from fractions import Fraction as F
import math

def chain(k):
    L = [F(1)]; g = [F(1, 2)]
    L.append(2 * L[0] - g[0])
    for n in range(1, k):
        g.append(L[n - 1] - g[n - 1])
        L.append(2 * L[n] - g[n])
    return g, L          # g[i] = gamma_{i+1}, L[i] = L_i

print("Theorem 1: single chain")
g, L = chain(14)
print("  step exponents gamma_n / L_{n-1}:", [str(g[i] / L[i]) for i in range(12)])
hstar = (3 - math.sqrt(5)) / 2
print(f"  fixed point of h' = (1 - h)/(2 - h): (3 - sqrt5)/2 = 2 - phi = {hstar:.12f}")
print("  exact check h^2 - 3h + 1 at h*:", f"{hstar**2 - 3*hstar + 1:.1e}")
phi = (1 + math.sqrt(5)) / 2
print(f"  eigenvalues of T = [[-1, 1], [-1, 2]]: phi = {phi:.6f}, -1/phi = {-1/phi:.6f}")
def periodic(k):
    g, L = chain(k)
    return sum(g[:k]) / sum(L[:k])
print("  restart every k steps, tau_k = sum gamma / sum L:",
      [(k, str(periodic(k))) for k in range(1, 9)])
for tau0 in (0.9, 0.6):
    logS = 1 / (1 - tau0); logD = tau0 * logS     # u0 ~ S/D
    g, L = chain(40); out = []
    for n in range(40):
        logD += float(g[n]); logS += float(L[n])
        if n + 1 in (2, 4, 8, 16, 40): out.append((n + 1, round(logD / logS, 5)))
    print(f"  from log D / log S = {tau0}: (steps, log D / log S) =", out)

def tree(branches, steps, eps=0.0):
    """Returns per-generation (n, step ratio gamma_{n+1}/L_n, cumulative sum gamma/sum L, binding branch)."""
    L = [1.0, 1.5]; g = [None, 0.5, 0.5]; kap = [None, 0.5]
    rows = []; sg = 0.5; sL = 1.0
    for n in range(2, steps + 1):
        gn, kp = g[n], kap[n - 1]
        L.append(2 * L[n - 1] - gn)
        vals = branches(gn, kp, L[n - 1], L[n - 2])
        kn = min(vals) - eps * L[n - 1]
        kap.append(kn)
        g.append((L[n] - kn) / 2)
        sg += gn; sL += L[n - 1]
        mn = min(vals)
        rows.append((n, g[n + 1] / L[n], sg / sL, [i for i, v in enumerate(vals) if v - mn < 1e-12],
                     [v / L[n] for v in vals], kn / L[n]))
    return rows

def brB(g, k, L1, L2):
    return [2 * g, k / 2 + g, k + L2 - g]
def brBpp(g, k, L1, L2):
    return [k + g, 2 * g, L1 - g, k + L2 - g]

print("\nTheorem 2: tree with Lemma B")
hB = (5 - math.sqrt(13)) / 4
print(f"  fixed point of 4h^2 - 10h + 3 = 0: (5 - sqrt13)/4 = {hB:.12f}")
rows = tree(brB, 60)
names = ["2g", "k/2+g", "spacing"]
for r in rows[:6]:
    print(f"  n={r[0]}: gamma_(n+1)/L_n = {r[1]:.6f}, sum g/sum L = {r[2]:.6f}, binding: {[names[i] for i in r[3]]}")
print(f"  n=10: sum g/sum L = {rows[8][2]:.6f};  n=30: {rows[28][2]:.6f};  n=60: {rows[58][2]:.9f}")
rho = 2 - hB; r = 1 - 2 * hB
print(f"  at the fixed point: r = kappa/L = {r:.4f}; branch values / L: 2g -> {2*hB/rho:.4f}, "
      f"k/2+g -> {r/2/rho + hB/rho:.4f}, spacing -> {(r - hB + 1/rho)/rho:.4f}")
print(f"  hypotheses: h < 1/2; h(2 - h) = {hB*rho:.4f} < 1")
# linearised map on (L_{n-1}, gamma_n, kappa_{n-1}) when k/2 + g binds
# L_n = 2L - g; kappa_n = k/2 + g; gamma_{n+1} = (L_n - kappa_n)/2 = L - g - k/4
print(f"  eigenvalues of the binding map: (3 + sqrt13)/4 = {(3+math.sqrt(13))/4:.6f}, "
      f"(3 - sqrt13)/4 = {(3-math.sqrt(13))/4:.6f}, 0")

print("\nTheorem 3: tree with Lemma B''")
h3 = (7 - math.sqrt(33)) / 4
print(f"  fixed point of 2h^2 - 7h + 2 = 0: (7 - sqrt33)/4 = {h3:.12f}")
rows = tree(brBpp, 80)
names = ["k+g", "2g", "L-g", "spacing"]
for r in rows[:6]:
    print(f"  n={r[0]}: gamma_(n+1)/L_n = {r[1]:.6f}, sum g/sum L = {r[2]:.6f}, binding: {[names[i] for i in r[3]]}")
print(f"  n=9: sum g/sum L = {rows[7][2]:.6f};  n=60: {rows[58][2]:.10f};  n=80: step ratio {rows[78][1]:.10f}")
lam = 2 - h3; r3 = 2 * h3 / lam
print(f"  at the fixed point: r = {r3:.5f}, lambda = 2 - h = {lam:.5f}; branch values / L: "
      f"k+g -> {(r3 + h3)/lam:.5f}, 2g -> {2*h3/lam:.5f}, L-g -> {(1 - h3)/lam:.5f}, "
      f"spacing -> {(r3 + 1/lam - h3)/lam:.5f}")
print(f"  smallest margin (spacing branch): {(r3 + 1/lam - h3)/lam - r3:.4f}")
print(f"  hypotheses: h < 1/2; h(2 - h) = {h3*lam:.4f} < 1; packing r < 1 - 1/lambda = {1 - 1/lam:.4f}")
ev = [(0.5 + s * math.sqrt(8.25)) / 2 for s in (1, -1)]
print(f"  eigenvalues of the binding map [[2, -1], [1, -3/2]]: {ev[0]:.4f}, {ev[1]:.4f}; ratio {ev[1]/ev[0]:.4f}")
for eps in (0.001, 0.01):
    rr = tree(brBpp, 200, eps)
    print(f"  loss eps*L_(n-1) per step in kappa, eps = {eps}: limit {rr[-1][1]:.6f}, "
          f"shift / eps = {(rr[-1][1] - h3)/eps:.4f}")

print("\nRemark (barrier): P1 << K^(2 - delta) in place of K^2")
def brdelta(delta):
    return lambda g, k, L1, L2: [k + g, 2 * g + delta * k, L1 - g, k + L2 - g]
for delta in (0.05, 0.1, 0.2):
    formula = (7 - 2 * delta - math.sqrt(33 - 20 * delta + 4 * delta**2)) / 4
    rr = tree(brdelta(delta), 300)
    print(f"  delta = {delta}: h(delta) = (7 - 2d - sqrt(33 - 20d + 4d^2))/4 = {formula:.6f}; "
          f"recursion with all four branches: {rr[-1][1]:.6f}")
print(f"  target if every off-diagonal term were of random size: 1 - 1/sqrt2 = {1 - 1/math.sqrt(2):.6f}")
