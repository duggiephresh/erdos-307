# Square moduli: an exponent pair (2/7, 4/7) for Merikoski's Type II sums, and square divisors of shifted primes with θ = 1/2 + 1/475

Status: claim C87 (i) REFEREED (two independent referee passes, `reviews/square-moduli-exponent-pair/`; their repairs
are applied below); C87 (ii) and C88 PROOF-UNREFEREED, sieve count NUMERICAL. See `CLAIMS.md` for the exact wording.
Checks: `local_check.py`, `local_check2.py`, `global_check.py`, `arith.py` with `typeII.py` (Python 3, standard
library; outputs `*.out`); sieve recomputation in `sieve/` (Python 3 with numpy and scipy). How to run: §11.

**Sources.** J. Merikoski, *On the largest square divisor of shifted primes*, arXiv:1907.02246 (v3), cited as [M];
lemma, proposition and equation numbers below are those of [M] v3. R. Li, *Largest square divisors of shifted primes*,
arXiv:2505.23779 (v2), cited as [Li]. Everything reused from [M] or [Li] is credited to them; what this note adds is the
estimate of §§2–6 (Theorem B and its use in place of Lemma 16 in (6.9)) and the rerun of Li's sieve at the parameters
it allows (§9).

## 0. Statements

Notation of [M]: X large, δ > 0 small, ϖ the level parameter (D = X^{1/2+2ϖ}), σ the Type II width, γ ∈ [2ϖ + δ, σ]
with N = X^{1/2−γ}, M = X^{1/2+γ}. Every prime dividing the moduli lies in one of Merikoski's dyadic intervals I_j
((2.1) of [M]), so every such prime is odd and ≤ y := X^{O(δ)}.

**Theorem B′ (exponent pair (2/7, 4/7) for square moduli).** Let q1 = m²·Q1 with m, Q1 squarefree, odd, coprime, all
prime factors ≤ y, and let F be the q1-periodic function of §2.2 (a product over p | m of phases e_{p²}(A_p/x + B_p/(x+τ_p))
with f_p′ non-constant mod p, and over p | Q1 of phases e_p(g_p(x)) with g_p non-constant mod p, each restricted to
p ∤ x(x+τ_p) or to one of these two conditions). For ψ smooth, supported in [1, 2], and q1^{5/9}y^{c} ≤ N,

    Σ_n ψ(n/N) F(n) ≪ (N/q1)·|Σ_{x mod q1} F(x)| + C^{ω(q1)} q1^ε y^{O(1)} ( N^{2/7} q1^{2/7} + N^{1/2} Q1^{1/2} ),

with C and c absolute. In exponent-pair language this is the q-analogue of (2/7, 4/7) = BA²B(0, 1) = BA(1/6, 2/3);
Lemma 16 of [M] is the q-analogue of (1/6, 2/3), i.e. N^{1/2}q1^{1/6}. The two agree at N = q1^{5/9}; for
q1^{5/9} < N < q1^{3/4} the first is smaller, and at N = q1^{3/4} it equals the Pólya–Vinogradov bound q1^{1/2}.

**Theorem T (Type II constraint).** In Merikoski's proof of his Proposition 4 (Type II estimate), with Lemma 16 replaced
by Theorem B′ in (6.9), the binding condition (6.13), 19σ + 90ϖ + 71δ < 1, becomes

    18σ + 80ϖ + Cδ < 1,   with C ≤ 66,

and the other condition from the second term of (6.9), 10σ + 40ϖ + 33δ < 1, is unchanged.

**Theorem S (square divisors of shifted primes).** Fix an integer a ≠ 0. There are infinitely many primes p such that
p − a has a square divisor d² > p^{477/950}, i.e. θ = 1/2 + 1/475 (Merikoski: θ = 1/2 + 1/2000; Li: θ = 1/2 + 1/700).
This rests on Theorem T, on Li's Harman-type sieve decomposition ([Li] §3) rerun at ϖ = 1/950, σ = (1 − 80ϖ − 71ε)/18,
whose total loss is computed numerically as 0.99759 ± 0.00012 < 1 at ε = 3·10⁻⁶ (§9), and on the reading of Li's
Type II condition and the conditions of [M] that §9 lists.

**Corollary (C88).** There are infinitely many squarefree m with a(m) < m^{1423/2377} (1423/2377 = 0.598654…), where a(m)
is the small multiplier of `twist-ladder/NOTE.md`. Proof: C83's Lemma 1 and CRT argument with θ = 477/950 in place of
Merikoski's θ; τ = (2 − θ)/(2 + θ) = (1900 − 477)/(1900 + 477) = 1423/2377 (§10).

## 1. The sum that Lemma 16 bounds, and where N^{1/2}q^{1/6} comes from

**Lemma 16 of [M].** For cube-free d1, d2 with no prime factor ≫ X^{δ/2}, b | [d1, d2] with (b, [d1, d2]/b) = 1, and the
phase e_{d1}(c1/n) e_{d2}(c2/(n+τ)) = e_{[d1,d2]}(f(n)), put q = [d1, d2]/b and q1 = q/(q, f). Then
S = Σ_{n≡t (b)} ψ_N(n) e_{[d1,d2]}(f(n)) ≺≺ N^{1/2} b^{−1/2} q1^{1/6} X^{δ/6} + (N/b)(c1, δ1′)(c2, δ2′)/(δ1′δ2′).

**Its use in (6.9).** The sum is S_{ℓ,r²,u²} = Σ_n C(n) ψ_N(n) Φ_ℓ(n; h1, r², q0², u²v1², q2²) · conj Φ_ℓ(n; h2, r², q0², u²v2², s2²),
that is Σ_n C(n) ψ_N(n) e_{d1}(c1/n) e_{d2}(c2/(n+τ)), with:

- d1 = r²q0²u²[v1², v2²], d2 = [q2², s2²], τ = ℓr²; every prime appears squared;
- C(n) a union of at most (q0², ℓ) classes mod b = q0², handled by the triangle inequality;
- ranges ((6.2) and the definitions before (6.9)): R = X^{1/2−2ϖ−2γ−(2..3)δ}, Q = X^{4ϖ+2γ+(2..3)δ},
  W = M²X^{−2δ}/(R²Q²) = X^{2γ−4ϖ+O(δ)}, UV = Q/q0² (on the principal branch U = W, V ≤ X^δQ/W),
  h1, h2 ≤ H ≍ RQ²/(Mq0²), 0 < |ℓ| ≤ L = N/R;
- at q0 = 1: [d1, d2]/b ≤ RUV²Q² = X^{1/2+18ϖ+4γ}, and log N / log q1 ≈ 0.62 near γ = σ.

**Anatomy of Lemma 16.** Factor q1 = rs with r ≈ q1^{1/3}. A Heath-Brown A-step shifting by kr kills the r-part;
completing each shifted sum mod s with square-root cancellation (Weil mod p, Lemma 13 of [M]; Cochrane–Zheng mod p²,
Lemma 14 of [M]) gives |S|² ≪ (N/b)(r + s^{1/2}), whence N^{1/2}b^{−1/2}q1^{1/6}. This is the q-analogue of
(1/6, 2/3) = AB(0, 1), which is B-invariant; what gains is B (Poisson) first, then two A-steps on the dual sum, then
completion. The second term of Lemma 16 is the zero-frequency (Ramanujan-sum) term.

## 2. Setting and the three classes of primes

### 2.1 Local phases in (6.9)

Working out the CRT inverses (Referee B's table): at p², the local phase is f_p = A/x + B/(x+τ) with A, B linear forms
in (h1, h2):

- at p | r and at p | u: (unit)·Δ/x with Δ = h1v2²s2² − h2v1²q2²;
- at p | (v1, v2) or p | (q2, s2): the form is Δ/p²;
- at a prime of v1 only or q2 only: ∝ h1; at a prime of v2 only or s2 only: ∝ h2;
- at mixed primes (p | v1 and p | s2, or p | q2 and p | v2): A ∝ h1 and B ∝ h2 at different poles, unless p | ℓ.

### 2.2 Classification

**Lemma 0.** For f = A/x + B/(x+τ) with p-integral A, B, τ: if f′ ≡ const (mod p), then f ≡ 0 (mod p).

*Proof.* If τ ≢ 0 (mod p), the poles of f′ at 0 and −τ are distinct and both must vanish, so A ≡ B ≡ 0. If τ ≡ 0,
then f′ ≡ −(A + B)/x², so A + B ≡ 0, and f = Aτ/(x(x+τ)) + (A + B)/(x+τ) ≡ 0 (mod p). ∎

So every prime of [d1, d2]/b falls into exactly one class:

- **p | m:** the local phase is genuinely mod p², with f_p′ ≢ const (mod p). Then D_p := deg(f_p′ : P¹ → P¹) ≤ 4 and
  f_p′(∞) = 0.
- **p | Q1:** the local phase is p·g_p with g_p non-constant mod p (the coefficient vanishes exactly once at p).
- **p ∈ P0:** the phase vanishes mod p²; only the coprimality condition p ∤ x(x+τ) remains. These are removed by
  Möbius inversion (§5.3).

Accordingly F(n) = ∏_{p|m} 1_{Adm_p}(n) e_{p²}(f_p(n)) · ∏_{p|Q1} 1_{Adm_p}(n) e_p(g_p(n)), where Adm_p is
{x : p ∤ x(x+τ_p)} or the same set with one pole condition dropped, and q1 = m²Q1.

## 3. Theorem B

**Theorem B.** In the setting of §2.2, with ψ smooth and supported in [1, 2], for every factorisation m = r1 r2 s,

    S := Σ_n ψ(n/N) F(n) ≪ (N/q1)|Σ_{x mod q1} F(x)|
         + C^{ω(q1)} q1^ε [ N^{1/2} Q1^{1/2} r1 + N^{1/4} q1^{1/4} (r2^{1/2} + s^{1/4}) + q1^{1/2} s^{−1/4} ],

where C is absolute.

**Corollary B′.** If q1^{5/9}y^{c} ≤ N ≤ q1^{3/4}y^{−c}, choose, each within a factor y (possible since all primes
are ≤ y):

- ρ := Q1^{1/2} r1 ≈ max(Q1^{1/2}, N^{−3/14} q1^{2/7}),
- s ≈ (q1^{1/2}/ρ)^{2/3}, r2 ≈ s^{1/2}.

Then S ≪ (N/q1)|K(0)| + C^{ω} q1^ε y^{O(1)} (N^{2/7}q1^{2/7} + N^{1/2}Q1^{1/2}). For N ≥ q1^{3/4}, Pólya–Vinogradov
(Lemma 15 of [M]) gives q1^{1/2} ≤ N^{2/7}q1^{2/7}, so the bound of Theorem B′ holds for all N ≥ q1^{5/9}y^{c}.

## 4. Proof of Theorem B

### 4.1 Poisson (B-step)

Σ_n ψ(n/N)F(n) = (N/q1) Σ_{h∈ℤ} ψ̂(hN/q1) K(h), with K(h) = Σ_{x mod q1} F(x) e(hx/q1).

By CRT, K(h) = q1^{1/2} Φ(h) with Φ(h) = ∏_p Φ_p(h t_p), t_p = (q1/p^{e_p})^{−1} mod p^{e_p}; each Φ_p is the normalised
local dual of the twisted phase t_p f_p, which is in the same family. The tail |h| > H* := q1^{1+ε}/N is negligible. On
1 ≤ |h| ≤ H*, partial summation against ψ̂(·N/q1), whose total variation is O(1), gives

    |S| ≤ (N/q1)|K(0)| + O( (N/q1^{1/2}) · sup_{I ⊂ [−H*, H*]} |Σ_{h∈I} Φ(h)| ) + O(q1^{−A}).

### 4.2 Local duals: exact stationary phase mod p²

For p | m put Φ_p(y) := p^{−1} Σ_{x mod p², x mod p ∈ Adm} e_{p²}(f(x) + yx).

Write x = x0 + pt. For x0 not a pole mod p, the Taylor coefficients f^{(k)}(x0)/k! of a rational function with p-integral
coefficients are p-integral (for 1/(x0 + pt) this is the geometric series), so f(x0 + pt) ≡ f(x0) + pt f′(x0) (mod p²)
exactly, for every p. The t-sum is p·1[f′(x0) + y ≡ 0 (p)], hence

    Φ_p(y) = Σ_{x0 ∈ Adm, f′(x0) ≡ −y (p)} e_{p²}(f(x̃0) + y x̃0)   (independent of the lift x̃0).

No Hessian enters: the formula holds whether or not x0 is a degenerate critical point, and whether or not critical
points collide. So |Φ_p| ≤ D_p ≤ 4 (the numerator y x²(x+τ)² − A(x+τ)² − Bx² of f′ + y has degree ≤ 4 and is not
identically zero mod p). For p | Q1, |Φ_p(y)| = p^{−1/2}|Σ_{x mod p} e_p(g(x) + yx)| ≤ C by Weil (Lemma 13 of [M]).
Hence ‖Φ‖_∞ ≤ C^{ω(q1)}. Weil is used only here, at the Q1 primes; no Deligne-type input is used.

### 4.3 The A-step with a periodic factor pulled out by its sup norm

This is the form of the A-process in Irving (2015) and in Wu–Xi (Lemma 3.1 of their exponent-pair paper).

**Lemma A.** Let Ψ = Ψ1Ψ2 with Ψ2 Q-periodic, I an interval of J ≥ Q integers, L = ⌊J/Q⌋. Then

    |Σ_{n∈I} Ψ(n)|² ≤ 4Q ‖Ψ2‖²_∞ ( J ‖Ψ1‖²_∞ + Σ_{0<|t|<L} |Σ_{n∈I∩(I−tQ)} Ψ1(n) conj Ψ1(n + tQ)| ).

*Proof.* L·Σ_{n∈I}Ψ(n) = Σ_n Ψ2(n) Σ_{0≤j<L} 1_I(n + jQ) Ψ1(n + jQ), with n over ≤ 2J integers; apply Cauchy–Schwarz
and expand the square (2J/L ≤ 4Q). ∎

Ψ2 never enters a correlation; it needs only periodicity and a sup bound, not |Ψ2| = 1. If J < Q, the trivial bound
|Σ_I Ψ|² ≤ J²‖Ψ‖² ≤ QJ‖Ψ‖² has the same shape. In our use, Ψ2(h) = ∏_{p|Q1r1} Φ_p(h t_p) depends on h only through
h t_p mod p^{e_p}, so it is exactly periodic with period Q1r1² and bounded by C^ω.

### 4.4 Proposition L (local four-fold correlation)

Let p be odd, p | m, f = f_p, c1, c2 ∈ ℤ. Put G_p(y) = Φ(y) conj Φ(y + c1) conj Φ(y + c2) Φ(y + c1 + c2) and
L_p(u) = Σ_{y mod p²} G_p(y) e_{p²}(uy).

**Unfolding.** Insert §4.2 for each Φ and write y = y0 + pj. The x0-sets depend only on y0, and the phase depends on j
only through p·j·(x1 − x2 − x3 + x4) + p·j·u. Summing over j gives

    L_p(u) = p · Σ_{(y0; x1, …, x4) ∈ V_u(F_p)} e_{p²}(…),

where V_u is the set of (λ = −y0; x1, x2, x3, x4) ∈ Adm⁴ with f′(x1) = λ, f′(x2) = λ − c1, f′(x3) = λ − c2,
f′(x4) = λ − c1 − c2, and Λ := x1 − x2 − x3 + x4 = −u. Hence |L_p(u)| ≤ p · #V_u(F_p); the trivial size is 4⁴p², so
square-root cancellation means O(p).

**The curve.** Let 𝒞 ⊂ P¹_λ × (P¹)⁴ be cut out by the four fibre conditions; it is the fibre product over P¹_λ of four
finite flat covers, so 𝒞 → P¹_λ is finite flat of degree ≤ D⁴ and every irreducible component Γ dominates P¹_λ; in
particular x1 is non-constant on Γ, hence onto P¹. For fixed x1 the value of λ is fixed and each of x2, x3, x4 has
≤ D values, so deg(x_i|𝒞) ≤ D³ and Λ has polar divisor of degree ≤ 4D³ (pass to the normalisation if Γ is singular).

- If Λ + u vanishes identically on no component, #V_u ≤ 4D³.
- Otherwise #V_u ≤ D⁴(p + 1) + 4D³; the set E_p of such "bad" u mod p has size ≤ #components ≤ D⁴.

**Generic shifts: p ∤ c1c2 ⇒ E_p = ∅, so |L_p(u)| ≤ 4D³p ≤ 256p for every u.**

- If c1 + c2 ≢ 0: take P ∈ Γ with x1(P) = ∞. Then λ(P) = f′(∞) = 0, and x2, x3, x4 lie over −c1, −c2, −c1 − c2, all
  non-zero; a point over a non-zero value is neither ∞ (since f′(∞) = 0) nor a pole of f′. So only x1 is infinite at P,
  Λ has a pole at P, and Λ is non-constant on Γ.
- If c1 + c2 ≡ 0: take P with x2(P) = ∞. Then λ = c1, and x1, x3, x4 lie over c1, 2c1, c1, all non-zero since p is
  odd; again Λ has a pole at P.

Only degrees enter; no Weil or Deligne bound.

**Degenerate shifts (p | c1c2).** The bounds above still hold, with |E_p| ≤ D⁴.

### 4.5 Completion with prime-square bookkeeping

Let s be squarefree, G = ∏_{p|s} G_p (CRT). Then Ĝ(u) = ∏_p Ĝ_p(u·unit), Ĝ_p(u) = p^{−2}L_p(−u). By §4.4,
|Ĝ_p| ≤ κ/p off E_p and |Ĝ_p| ≤ κ on the ≤ κ classes of E_p, which is empty unless p | c1c2 (κ = 2D⁴). Expand
∏_p (κ/p + κ·1_{E_p}) over subsets J of the degenerate primes, g_J := ∏_J p; the J-term is supported on ≤ κ^{|J|}
classes mod g_J. In Σ_u |Ĝ(u)| min(|I|, s²/(2|u|)) each class contributes ≤ 2|I| + 2(s²/g_J)(1 + log s²). So

    |Σ_{y∈I} G(y)| ≤ C^{ω(s)} ( |I| g/s + s log s² ),   g = ∏_{p|s, p|c1c2} p.

Degenerate primes enlarge only the |I|-term.

### 4.6 Assembly

Fix an interval I of length J ≤ H*.

1. Lemma A with Q = Q1r1², pulling out ∏_{p|Q1r1} Φ_p (period Q1r1², sup ≤ C^ω).
2. Lemma A on each correlation S_{t1} with Q = r2², pulling out ∏_{p|r2} Φ_p conj Φ_p(· + c1) (period r2²; t1 is fixed
   here), c1 = t1Q1r1².
3. Complete the remaining s-part with §4.5, c2 = t2r2². For p | s, p | c_i ⟺ p | t_i, so g ≤ (s, t1)(s, t2).

Using Σ_{0<t<L}(s, t) ≤ Lτ(s) and Σ_{0<t<L}(s, t)^{1/2} ≤ Lτ(s) (valid also when L < s, because t ≠ 0):

    |Σ_I Φ|² ≤ C^ω q1^ε ( J Q1 r1² + J^{3/2} r2 + J² s^{−1/2} + J^{3/2} s^{1/2} ).

If a shift exceeds the interval, the trivial bound has the same shape. With J = H* = q1^{1+ε}/N in §4.1, the four terms
become N^{1/2}Q1^{1/2}r1, N^{1/4}q1^{1/4}r2^{1/2}, q1^{1/2}s^{−1/4} and N^{1/4}q1^{1/4}s^{1/4}: Theorem B. ∎

### 4.7 Optimisation (proof of Corollary B′)

With ρ r2 s = Q1^{1/2}m = q1^{1/2}, balancing N^{1/2}ρ = N^{1/4}q1^{1/4}s^{1/4} = N^{1/4}q1^{1/4}r2^{1/2} gives r2 = s^{1/2},
s = (q1N)^{1/7}, ρ = N^{−3/14}q1^{2/7}, and the common value N^{2/7}q1^{2/7}.

- q1^{1/2}s^{−1/4} = q1^{1/2}(q1N)^{−1/28} ≤ N^{2/7}q1^{2/7} ⟺ N ≥ q1^{5/9}.
- The first shift fits (Q1r1² = ρ² ≤ q1/N) ⟺ N ≤ q1^{3/4}.
- If Q1 > ρ², take r1 = 1; s shrinks, the extra cost is exactly N^{1/2}Q1^{1/2}, and q1^{1/2}s^{−1/4} = q1^{5/12}Q1^{1/12}
  ≤ N^{1/2}Q1^{1/2} again ⟺ N ≥ q1^{5/9}.
- r1, r2, s ≥ 1 is consistent since m = (q1/Q1)^{1/2} = r1r2s. Fitting r1, r2, s to divisors of m costs factors y^{O(1)}.

A grid optimisation reproduces the closed form q1-exponent 2/7·(1 + ν) on N = q1^ν, ν ∈ [5/9, 3/4] (`arith.py`). ∎

## 5. Fitting Theorem B′ into (6.9)

### 5.1 The restriction n ≡ t (mod b)

Substitute n = bn′ + t, b = q0², (b, q1) = 1. The sum has length N/b, modulus q1 ≤ [d1, d2]/b, and a phase of the
same shape (poles shifted, coefficients multiplied by units). Then (N/b)^{2/7}q1^{2/7} ≤ N^{2/7}(d1d2)^{2/7}.

### 5.2 Zero frequency

The h = 0 term is (N/(bq1))|Σ_{x mod q1} F(x)|. At a prime p | r of class m, f′ = −α/x² has no zero, so Φ_p(0) = 0 (the
local sum is a Ramanujan sum c_{p²}(unit) = 0). So the term vanishes unless every p | r is in Q1 ∪ P0, and then it is
≤ C^ω (N/b) ∏_{p|r, p∈Q1} p^{−1} = C^ω (N/(q0²R))(Δ, r²): **exactly Merikoski's second term in (6.9)**. So the condition
10γ + 40ϖ + 33δ < 1 that this term produces is unchanged.

### 5.3 The P0 primes

Write 1_{p∤n(n+τ)} as 1 − 1_{p|n} − 1_{p|n+τ} (+ 1_{p|n, p|n+τ} if p | τ), at most three terms per prime, and substitute
n = ν + en′. This gives ≤ 3^ω sums of length N/e with P0 removed from the modulus. Here, as in the range computation of
§5.5, **q1 means the full modulus [d1, d2]/b**: removing P0 lowers the length by a factor e ≤ π and the modulus by π²
(π = ∏_{P0} p), and since log(N/b)/log q1 > 1/2, the ratio only rises ((n − π′)/(Q − 2π′) ≥ n/Q when n/Q ≥ 1/2, in
logarithms). Above 3/4, Pólya–Vinogradov gives q1^{1/2} ≤ (N/b)^{2/7}q1^{2/7}. The zero-frequency terms are linear in
the decomposition and add up to the h = 0 term above. (Measured against Merikoski's reduced q1 = q/(q, f), the
statement "the ratio only rises" would read differently; it is the full modulus that is meant.)

### 5.4 Result

    |S_{ℓ,r²,u²}| ≺≺ (q0², ℓ) [ N^{2/7}(d1d2)^{2/7} X^{O(δ)} + (N/q0²)^{1/2} Q1^{1/2} + (N/(q0²R)) (h1v2²s2² − h2v1²q2², r²) ].

### 5.5 Range

Over the whole family (q0² up to Q, both branches), min log(N/b)/log([d1, d2]/b) is 0.6239 at (σ, ϖ) = (1/20.31, 1/703)
and 0.6217 at (σ, ϖ) = (1/19.655, 1/950); it rises with q0 on both branches and as γ decreases, to ≈ 0.94 at γ = 2ϖ.
All values are ≥ 5/9 = 0.556, with slack for the factor y^{c}; on the part above 3/4, Pólya–Vinogradov is the smaller
bound. Q1 and P0 primes only shrink the true modulus (§5.3).

## 6. The secondary term N^{1/2}Q1^{1/2} over the whole family

Q1 is the product of the primes at which the local form vanishes exactly once (p ∥ form; p² | form puts p in P0). It
depends on (h1, h2, v, q2, s2, ℓ), so it must be averaged over the family. This section combines Referee A's
Cauchy–Schwarz argument and Referee B's treatment of every group of primes. Exponents are in powers of X, at q0 = 1;
for q0 > 1 and on the branch q0² > Q/W everything is smaller, since V decreases.

**Groups (from §2.1).**

- *Δ-type primes* (p | r, u, (v1, v2), (q2, s2)): the condition is p ∥ Δ*, Δ* = Δ/g² with g = (v1, v2)(q2, s2), which
  has a coefficient prime to these primes. For fixed h2, #{h1 ≤ H : d | Δ*} ≤ H/d + 1, and d ≤ |Δ*| ≤ 2HVQ since
  Δ* ≠ 0 (Δ = 0 puts these primes in P0, not Q1).
- *h1-only and h2-only primes*: d | h_i with 0 < |h_i| ≤ H forces d ≤ H, so the average of the d-part is ≤ τ.
- *Mixed primes*: if p ∤ τ, two conditions are needed (p | h1 and p | h2), and the average is ≤ τ. If p | ℓ, one linear
  form suffices, but then d | (ℓ, v1v2q2s2); averaged over the (v, q2, s2) tuples, (ℓ, ·)^{1/2} costs O(τ), because p | v
  has density ≈ 1/p in Merikoski's sets.

**Cauchy–Schwarz (Referee A).** Write Q1^{1/2} ≤ (Δ, (ru)²)^{1/2}·(rest)^{1/2}; by Cauchy–Schwarz over the tuples,
E[Q1^{1/2}] ≤ E[(Δ, (ru)²)]^{1/2} E[rest]^{1/2}. With Pr(d | Δ) ≤ 2/d for d ≤ H, ≤ 1/H for H < d ≤ Y := 2HVQ, and 0
beyond Y,

    E[(Δ, (ru)²)] ≤ Σ_{d|(ru)², d≤Y} d·Pr(d | Δ) ≤ τ·(2 + 2VQ),

and the rest (h-only and mixed primes) averages to τ^{O(1)}. So the loss is at most (VQ)^{1/2} = X^{(V+Q)/2}.

**Grouped count (Referee B).** For the Δ-type part, E[d-part^{1/2}] ≤ Σ_d d^{1/2}(1/d + 1/H) ≤ τ(1 + (HVQ)^{1/2}/H)
= τ(1 + (VQ/H)^{1/2}). Writing h_i = d_i k_i for the h-only parts and counting the remaining Δ-type congruence in one
variable gives Pr ≤ 1/d + 1/(H·max(d3, d4)), so the joint expectation is still ≤ τ^{O(1)}(1 + (VQ/H)^{1/2}).

**Margins.** At q0 = 1: V = 8ϖ, Q = 2γ + 4ϖ, H = γ + 6ϖ, so VQ/H = X^{γ+6ϖ}. The term inside the bracket of the
q0 = 1 branch is (2/7)(N + log d1d2) = (2/7)(1 + 3γ + 18ϖ) for the leading term, against

- grouped count: N/2 + (γ + 6ϖ)/2 = 1/4 + 3ϖ; gap 1/28 + 6γ/7 + 15ϖ/7 ≥ 1/28 + 27ϖ/7 > 0 (minimum at γ = 2ϖ:
  0.0412 at ϖ = 1/703, 0.0398 at ϖ = 1/950; `reviews/square-moduli-exponent-pair/referee-b/arith2.out`);
- Cauchy–Schwarz bound: N/2 + (V + Q)/2 = 1/4 + γ/2 + 6ϖ; gap 1/28 + 5γ/14 − 6ϖ/7 ≥ 1/28 − ϖ/7 > 0.

At (σ, ϖ) = (1/20.31, 1/703.4) and γ = σ the exponents (including the count of (v1, v2, q2, s2)) are 0.4508 for the
leading term, 0.3698 (grouped) and 0.3987 (Cauchy–Schwarz) for the secondary term, and 0.2254 for Merikoski's second
term (`arith.out`; `reviews/square-moduli-exponent-pair/referee-a/ref_arith.out`). The secondary term adds no
constraint.

## 7. The arithmetic of (6.13)

Follow (6.10)–(6.12) of [M] with the per-sum bound S ≪ N^a(d1d2)^b X^{cδ} in place of Lemma 16 (Lemma 16: (a, b, c) =
(1/2, 1/6, 1/6); Theorem B′: (a, b) = (2/7, 2/7)). In exponents of X, on the principal branch q0 = 1 (U = W,
V = Q − W + δ, L = N − R, count of (v1, v2, q2, s2) = V + Q, log d1d2 ≤ R + U + 2V + 2Q), the condition is

    N/2 + R/2 + U/2 + L + ½[V + Q + aN + b(R + U + 2V + 2Q) + cδ]  <  M + 2N − Q − 3R/2,

the right side being the target MN²/(QR^{3/2}) of (6.10). With N = 1/2 − γ, M = 1/2 + γ, R = 1/2 − 2ϖ − 2γ − 2δ,
Q = 4ϖ + 2γ + 3δ (Merikoski's convention: upper ends of (6.2)), W = 2M − 2δ − 2R − 2Q:

- W = 2γ − 4ϖ − 4δ, V = 8ϖ + 8δ, L = γ + 2ϖ + 2δ, log d1d2 = 1/2 + 4γ + 18ϖ + 16δ, and the right side is 3/4 − ϖ.
- (a, b) = (1/2, 1/6): the condition is (19/12)γ + (15/2)ϖ + (71/12)δ < 1/12 at c = 1/6, i.e. **19γ + 90ϖ + 71δ < 1**,
  which is (6.13) exactly. This validates the bookkeeping.
- (a, b) = (2/7, 2/7): the condition is (27/14)γ + (60/7)ϖ + ((95 + 7c)/14)δ < 3/28, i.e.
  **18γ + 80ϖ + ((95 + 7c)/1.5)δ < 1**.

The excess is linear and increasing in γ, so γ = σ binds. The branch q0² > Q/W is smaller by a factor (W/Q)^{9/7} ≤ 1
(X^{−0.015} at the binding point), and q0 > 1 is monotonically better; both by exponent comparison, as in [M]. Below the
binding point, using min(Theorem B′, Pólya–Vinogradov) never binds. Three independent implementations agree:
`typeII.py`/`arith.py`, `reviews/square-moduli-exponent-pair/referee-a/ref_arith.py`, and
`reviews/square-moduli-exponent-pair/referee-b/arith2.py` (the last with the δ terms).

## 8. The δ coefficient

The primes lie in (P^{1/2}, 2^K P^{1/2}], so p ≤ y := X^{δ(1/4+ϖ)+o(1)}. Choose r1 below its target (greedily, within a
factor y), then s | m/r1 within a factor y of (m/r1)^{2/3}, and r2 = m/(r1s). The worst term loses y^{2/3} (from r2^{1/2}),
so the per-sum loss is X^{cδ} with c ≈ 1/6, and c ≤ 1/3 even with Merikoski's cruder y = X^{δ/2}. By §7,
C = (95 + 7c)/1.5 = 64.1 (c = 1/6), 64.9 (c = 1/3), 65.7 (c = 1/2). There are no other δ-dependent losses: C^{ω} and 3^{ω}
are O_δ(1) because ω = O(1/δ); q1^ε is harmless; the factor y^{c} in the range condition has slack (0.62 against 5/9).
So **C ≤ 66**. This bound is not optimised. Since C < 71, any parameter choice that satisfies 18σ + 80ϖ + 71δ < 1 also
satisfies Theorem T; §9 uses 71 for that reason.

## 9. Li's sieve at the parameters Theorem T allows

[Li] keeps Merikoski's Type I and Type II estimates (his Lemmas 2.1–2.3 are Propositions 3–7 of [M]) and replaces the
sieve by a Harman-type decomposition with σ = 1/20.31, ϖ = 1/1400. Theorem T lets σ go up to (1 − 80ϖ − Cδ)/18 for
each ϖ; a larger ϖ widens the Type II gap [1/2 − 2ϖ, 1/2 + 2ϖ], so the sieve has to be rerun.

**The decomposition is symbolic.** Every region of [Li] §3 (I, II, A, B, C, SA51–54, SB51–53, SC2, SC4) is written in σ
and ϖ: lower limits σ − 2ϖ; II uses 1/2 − σ, 1/2 ± 2ϖ, 1/2 + σ; I uses 1/2 + 2ϖ, 1/2 − σ and 1/8 + σ/2 − 5ϖ/2. The
constants left in the code (0.5612, 0.5617, 0.5672 in the bounds for Buchstab's ω) are properties of ω only.

**Code.** `sieve/li_sieve.py` is the recomputation of C86 (`twist-ladder/li-sieve/li_sieve.py`) with two changes: ϖ and
σ are read from the environment variables LI_VP and LI_SG (defaults: Li's values), and the sampling box of region B,
which was hard-coded for Li's parameters, is computed from the current parameters (at Li's parameters it reproduces the
old box). `buchstab.py` and `extra_runs.py` are unchanged copies. `total.py` prints the total under the subset reading
of Li's Type II condition, with Li's printed bounds for ω, by randomized quasi-Monte Carlo (16 scrambled Sobol
replicates; ± is one standard error). The subset reading is the one argued valid in `twist-ladder/NOTE.md` (Theorem C86).
Reference check: at Li's (σ, ϖ) the modified code gives 0.996217 ± 0.000210 (m = 18, seed 11), against 0.996356 ± 0.000107
for C86.

**Scan** (ε = 0, σ = (1 − 80ϖ)/18 unless stated; `sieve/scan_*.txt`):

| ϖ | σ | total (m) |
|---|---|---|
| 1/1400 | 1/19.091 | 0.92937 ± 0.00029 (16) |
| 1/1200 | 1/19.286 | 0.95273 ± 0.00038 (16) |
| 1/1000 | 1/19.565 | 0.98729 ± 0.00047 (16) |
| 1/980 | 1/19.600 | 0.99077 ± 0.00024 (18) |
| 1/960 | 1/19.636 | 0.99514 ± 0.00023 (18) |
| 1/950 | 1/19.655 | 0.99735 ± 0.00023 (18) |
| 1/945 | 1/19.665 | 0.99847 ± 0.00023 (18) |
| 1/940 | 1/19.674 | 0.99968 ± 0.00023 (18) |
| 1/935 | 1/19.684 | 1.00085 ± 0.00024 (18) |
| 1/930 | 1/19.694 | 1.00203 ± 0.00024 (18) |
| 1/900 | 1/19.756 | 1.00958 ± 0.00045 (16) |
| 1/700 | 1/20.323 | 1.07753 ± 0.00067 (16) |

- At ε = 0 the total crosses 1 near ϖ ≈ 1/938.
- Smaller σ is always worse: at ϖ = 1/950, lowering σ from its maximum by 0.0005, 0.001, 0.002, 0.004 gives 1.0086,
  1.0201, 1.0428, 1.0905 (about +21 in total loss per unit of σ). So σ is taken at its maximum.

**With ε.** ε, η and δ are set equal and act in the pessimistic direction (they shrink the Type II ranges and bI), and
σ = (1 − 80ϖ − 71ε)/18, which satisfies Theorem T with δ = ε because C ≤ 66 < 71 (§8).

- **ϖ = 1/950, σ = 0.05086536 ≈ 1/19.660, ε = 3·10⁻⁶: total 0.997593 ± 0.000124** (m = 19, seed 11;
  `sieve/confirm_seed11.txt`), a margin of 0.0024, about 19 standard errors. With seed 7, m = 18: 0.99779 ± 0.00023;
  at ε = 10⁻⁵: 0.99876 ± 0.00024 (`sieve/scan_eps_m18.txt`).
- ϖ = 1/945 also gives a total below 1 (0.998754 ± 0.000119 at ε = 3·10⁻⁶, seed 11, m = 19), but with half the margin and
  0.99996 ± 0.00023 at ε = 10⁻⁵; ϖ = 1/940 fails (1.00014 ± 0.00024 at ε = 3·10⁻⁶). We use ϖ = 1/950.

**Region shares.** At ϖ = 1/940 with σ at its maximum the II/A/B/C shares of the 1/(t1t2²) mass are
0.176/0.753/0.005/0.066, against 0.172/0.760/0.006/0.063 at Li's parameters; the bounding boxes move by less than 0.004
and no region changes type (`sieve/regions_map.py`).

**Other conditions of [M] at (σ, ϖ) = (1/19.660, 1/950).** 10σ + 40ϖ = 0.551 (< 1 with room for 33δ); 30ϖ = 0.032 ≤ 1/2;
σ/2 = 0.0254 > 3ϖ = 0.0032. Propositions 3 and 5 of [M] (Type I and Type I/II) at this larger ϖ are not re-derived here;
their stated conditions hold. As in [M] and [Li], the integrals are numerical, not interval-certified.

## 10. Consequences

**Theorem S.** With σ, ϖ as in §9, Theorem T supplies Merikoski's Proposition 4 on the Type II range Li's
decomposition needs, Propositions 3 and 5 are used as in [Li], and the total loss is < 1. Li's argument then gives, for
fixed a ≠ 0 and every large X, some d² ∈ 𝒟 (the moduli of [M] (2.1), now with D = X^{1/2+2ϖ}) and a prime
p ≡ a (mod d²), p ≍ X; since d² > 4X^θ ≥ p^θ with θ = 1/2 + 2ϖ = 1/2 + 1/475 = 477/950 (the computation of step 4 in
C83's proof), there are infinitely many primes p with a square divisor d² > p^{477/950} of p − a.

**C88: T(1423/2377).** As for C83 (`twist-ladder/NOTE.md`): Lemma 1 (if x is prime with x ≡ 1 − q (mod q²) for every
prime q | s, then a(sx) = (x − 1)/s); the classes 1 − p (mod p²) glue by CRT into one integer β, coprime to every prime
of the moduli; apply Theorem S with a = β, which needs the same uniformity in the class a as C83 and C86 (a enters the
Type I/II estimates only mod d² and through (a, P_I) = 1; Theorem B′ and §§5–6 see the class only through the shifted
poles and C(n), uniformly). This gives a prime x ≍ X with x ≡ β (mod d²), d squarefree, d > 2X^{θ/2}, so
a(dx) = (x − 1)/d < X^{1−θ/2} and m = dx > X^{1+θ/2}, i.e. a(m) < m^{(2−θ)/(2+θ)} = m^{1423/2377}.

## 11. Checks and how to run them

All scripts are in this folder; run them from any directory. `/usr/bin/python3` (Python 3.9.6, numpy 2.0.2, scipy 1.13.1) was used; the first four scripts need only the standard
library.

| Script | What it checks | Needs | Time | Output |
|---|---|---|---|---|
| `local_check.py` | §4.2 stationary-phase formula against brute force (max error 1e-13); Prop. L for p ∈ {7, 11, 13}, four phase types, generic and degenerate shifts (max_u \|L_p\|/p ≤ 3.92 generic) | standard library | ~50 s | `local_check.out` |
| `local_check2.py` | Prop. L at c1 ≡ 0 (mod p²): \|L_p\| ≤ 1.8p², above 20p only on u ≡ 0 (mod p), O(p) elsewhere | standard library | ~2 s | `local_check2.out` |
| `global_check.py` | §4.1 CRT factorisation of the dual, q1 = 35² (error 2e-11) | standard library | < 1 s | `global_check.out` |
| `arith.py` (imports `typeII.py`) | §7 constraint for both bounds; §4.7 optimisation; §5.5 range; §6 margins; θ, τ tables | standard library | ~1 s | `arith.out` |
| `sieve/total.py m [seed]` | §9 total loss; set LI_VP, LI_SG, LI_EPS | numpy, scipy | 30–75 s per point (m = 18–19) | `sieve/scan_*.txt`, `sieve/confirm_seed11.txt` |
| `sieve/regions_map.py` | §9 region shares and boxes | numpy, scipy | seconds | (printed) |

Commands:

    python3 local_check.py > local_check.out
    python3 local_check2.py > local_check2.out
    python3 global_check.py > global_check.out
    python3 arith.py > arith.out
    LI_VP=0.0010526315789473684 LI_SG=0.05086536 LI_EPS=3e-6 /usr/bin/python3 sieve/total.py 19 11

The last line reproduces the headline point: recorded 0.997593 ± 0.000124; a rerun for this note gave 0.997591 ± 0.000128 (the last digits move between runs). `typeII.py` prints its own summary when imported, so
`arith.out` begins with it. The referees' own scripts are in `reviews/square-moduli-exponent-pair/`.

Numerical checks of the referees, summarised: the §4.2 formula against brute force for p = 2, 3, 5, …, 31 and up to 13 phase
types (errors ≤ 2e-13), including τ ≡ 0 mod p and mod p², A ≡ 0, A ≡ ±B, B = 0; Prop. L exhaustively over all shift
classes (c1, c2) mod p with p ∤ c1c2 for p = 13…31 (lifted mod p²), all (c1, c2) for p ≤ 11 or 13, and adversarial
families c2 = ±c1, ±2c1, c1 + c2 ≡ 0: max_u |L_p(u)|/p ≤ 9.9 (bound 256), max #V_u ≤ 10 (p ≤ 19, bound 256); degenerate
shifts at most 13 bad classes mod p with |L_p| ≤ 6p² on them. No counterexample was found. Theorem B was not tested end to
end: at testable sizes the constants C^ω dominate; its ingredients (§§4.2–4.5) were each checked separately.

## 12. Limits and prior art

- **What is proved.** Theorem B′ for this family of rational phases, its insertion into (6.9), and Theorem T. Further
  dual-side A-steps would need 2^k-fold correlations; they were not pursued.
- **What is numerical.** The sieve total of §9 (as in [M] and [Li], not interval-certified).
- **What is read, not re-derived.** Propositions 3 and 5 of [M] at ϖ = 1/950; the subset reading of Li's Type II
  condition (argued in `twist-ladder/NOTE.md`); the uniformity in a (C83).
- **Prior art.** The tools are classical: Poisson summation, exact stationary phase modulo p², the A-process with a
  periodic factor pulled out by its sup norm (Irving; Wu–Xi), completion, the Weil bound (Lemma 13 of [M]) and
  Pólya–Vinogradov (Lemma 15 of [M]). A mod-d² B-process giving the exponent pair (2/7, 4/7) for these sums, and the
  resulting constraint 18σ + 80ϖ + Cδ < 1, were not found in the sources searched: Heath-Brown's q-analogue of van der
  Corput (A-process only); Milićević, and Blomer–Milićević (p-adic methods for prime-power moduli p^n with n large, a
  different setting from products of many distinct p² with rational phases; not re-read for this note); Wu–Xi
  (arithmetic exponent pairs for squarefree moduli); Stadlmann (squarefree moduli); Irving; Baker 2017 (square-moduli
  Bombieri–Vinogradov); Li 2025 (keeps Merikoski's Lemma 16). No MathSciNet search was made.
- **Credit.** The problem, the Type I/II framework, the family of sums and Lemma 16 are Merikoski's; the sieve
  decomposition is Li's. The proof of Theorem B in §§4–5 follows the template of Heath-Brown's q-van der Corput method and
  Wu–Xi's arithmetic exponent pairs.
