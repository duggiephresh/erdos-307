# Review of the density of squarefree N with (N/ℓ | ℓ) = 1 for every ℓ | N (C65)

Date 2026-11-28. Independent review of `two-cycles/LEGENDRE_DENSITY.md`: S(X) = C·X/√(log X) + O(X/(log X)^{3/4}), C = 0.549818. The identity of §2 and Lemma 1 were re-derived by hand;
the large-range input (Fouvry–Klüners 2007, Lemma 15 (18)) was checked in the source; the weighted Siegel–Walfisz step, which the note originally only cited, is written out below as Lemma SW\*.
Files in this directory: `ref_check.py` (the constant), `s_count.py` (an independent brute-force count).

## Verdict: VERIFIED. The gap (the uniform weighted Siegel–Walfisz statement) is closed below; the constant in the error term is **ineffective** (Siegel).

Novelty: probably new but routine (Selberg–Delange plus Fouvry–Klüners); only a brief literature search was made.

## Details

**The count.**
- Identity `1_pass = 2^{−ω(N_o)} Σ_{d|N_o} ε(d)(e|d)`, with `ε(d) = (−1)^{C(α(d),2)} = Re((1−i)i^{α(d)})`. Checked case by case for `α mod 4`.
- Main term: Selberg–Delange with `z = 1/2`. Recomputed `C = Γ(1/2)^{−1}(3/2)(1/2)^{1/2} Π_{p>2}(1 + 1/2p)(1 − 1/p)^{1/2}` = **0.549818** (primes to 10⁷).
- Type term: exponent `(1+i)/4`, size `X(log X)^{−3/4}`. It is a genuine secondary term (S/D = 1.29 at 10⁹), consistent with the stated O.
- Large ranges: I checked FK 2007 Lemma 15 in the source (Klüners' hosted PDF, p. 13–14). (18) is exactly `≪_ε MN(M^{−1/2+ε} + N^{−1/2+ε})` with separate ε, for `μ²(2m)μ²(2n)`-supported sums, so the per-box bound `X(log X)^{−A(1/2−ε)}` is legitimate. Write `d` odd squarefree and `e_o` odd squarefree, and put `(2|d)^δ` into `a_d`. The boundary boxes cost `≪ ΔX`, using `Σ_{de=N} 2^{−ω(N_o)} = 1`. Correct.
- Bookkeeping fix (trivial, adopted in the note): define range 2 with `d > (log X)^A` to avoid double counting. The overlap is `≤ (log X)^{2A}`.

**The missing step, written out.**
Lemma SW*: fix `A, B > 0`. For a non-principal `χ` mod `q ≤ (log Y)^A`, `|z| ≤ 1`, and `f` multiplicative on squarefree `n` with `f(p) = zχ(p)` for `p > 2` and `|f(2)| ≤ 1`, we have `Σ_{n≤Y} f(n) ≪_{A,B} Y(log Y)^{−B}` (ineffective). The same holds for `f(p) = χ_1(p)z_1 + χ_2(p)z_2` with `χ_1, χ_2` both non-principal, conductors `≤ (log Y)^A`, and `|z_1| + |z_2| ≤ 1`. This is range 2, with `L(s,ψ)^{(1+i)/4} L(s,ψχ₄)^{(1−i)/4}`.

*Proof.*
1. Factor: `F(s) = Σ f(n)n^{−s} = L(s,χ)^z G(s)`, where `G = Π_p (1 + f(p)p^{−s})(1 − χ(p)p^{−s})^z` is holomorphic and `≪ 1` for `σ ≥ 3/4`, uniformly in `χ` and `z`.
2. Zero-free region: `L(s,χ) ≠ 0` for `σ ≥ 1 − c/log(q(|t|+2))`, except a possible real zero `β`. Siegel with `ε = 1/(2A)` gives `β ≤ 1 − c(A)(log Y)^{−1/2}`.
3. Let `R = {σ ≥ 1 − c₂(log Y)^{−1/2}, |t| ≤ T}`, with `T = exp((log Y)^{1/2})` and `c₂` small. Then `L ≠ 0` on `R`, and `|L′/L(s)| ≤ 1/|s − β| + O(log q(|t|+2)) ≪ (log Y)^{1/2}`. Integrating `L′/L` from `1 + 1/log Y + it` gives `|log L| ≤ log₂(q(|t|+3)) + O(1)`, so `|F| ≪ (log Y)^{O(1)}` on `R`.
4. Truncated Perron at height `T`, then shift to `σ₁ = 1 − c₂(log Y)^{−1/2}`. There is no pole, since `χ` is non-principal. Result: `Σ f ≪ Y^{σ₁}(log Y)^{O(1)} + Y log Y/T ≪ Y exp(−c₂√log Y)(log Y)^{O(1)}`. ∎
5. Apply with `Y = X/d` or `X/e`, so `log Y ≍ log X`. In range 1, `(e|d)` is primitive of conductor `d` (FK use exactly this), and `μ²(de)` is automatic. In range 2, `ψ = (·|e_o)ψ₀` and `ψχ₄` are both non-principal because `e_o > 1`. Summing over the outer variable gives `X(log X)^{1−B}`.

So the Theorem holds as stated, conditional only on the standard theorems cited.

## Numerics re-run
- `s_count.py`: an independent brute force (sympy) gives S(10⁵) = 22,352, matching `two-cycles/count_qr.out`.
- `ref_check.py`: the constant C = 0.549818 (primes to 10⁷; output below).

```
C = 0.54981790078168834828
```
