# Review of claims C53–C55: the sharper 2-cycle bound, the frame bound and the fixed-size count

Date 2026-11-28. Independent review. Read in full: `two-cycles/SHARPER.md` and `two-cycles/FIXED_SIZE.md`, together with
`two-cycles/NOTES.md` (C52) and its review. Independent numerics: `sharper_check.py`, output `sharper_check.out` (run with
`python3 -I sharper_check.py`; needs numpy; about 40 s). The script is new code: a deterministic grid convolution for the model, plus a
direct check on primes. It does not rerun `model_conc.py` or `keylemma_fine.py`.

## Verdicts

| Part | Verdict |
|---|---|
| 1. Lemma M (model, any excluded set, every scale λ ≤ 1/V) | **VERIFIED** |
| 2. Lemma 3 (Key Lemma, V ≤ y^{1/u}, uniform in m) | **VERIFIED** (wording points only; applied in `SHARPER.md`) |
| 3. Assembly, Theorem 2 | **VERIFIED** |
| 4. Proposition 4 (frame bound) | **VERIFIED** |
| 5. Numerics for Theorem 2 | **REPRODUCED** independently |
| 6. Novelty of Theorem 2 | New as far as checked. The ingredients are classical; the combination is natural but not in the literature found. |
| 7. Theorem of `FIXED_SIZE.md` (count by largest prime) | **VERIFIED**. New, elementary and modest. |

**Overall:** Theorem 2, #{n ≤ x : n″ = n ≠ n′} ≪ x(log₂x)²/log x, is VERIFIED. It supersedes the bound of C52,
x·log₄x/√log₂x. As with C52, the standard sieve and Brun–Titchmarsh citations were checked for form and hypotheses, not line by line.

# Part A. Theorem 2 and Proposition 4

## 1. Lemma M

- **Reduction.** Pr[{ℓ ∈ S′ : X_ℓ = 1} = F] = P₀(S)·Π_{ℓ∈F} 1/(ℓ−2). This is exact, because q/(1−q) = 1/(ℓ−2).
  - ℓ = 2 has q₂ = 1, so it only shifts the sum by c₂.
  - Hence Pr[Z ∈ I] ≤ P₀(S)·G(I − c₂). Here G sums g(d) over **all** odd squarefree V-smooth d.
  - S enters only through P₀. Enlarging the sum to all d is a valid upper bound for every S. There is **no hidden dependence on the
    excluded set**.
- **Lower bound.** Q ≥ Pr[Z = c₂] = P₀. This is trivial.
- **Claim G(J) ≤ C_M for |J| ≤ 1/V.** I re-derived the pinning argument line by line.
  - Write d = d₁ℓ with ℓ = P⁺(d). The admissible ℓ satisfy 1/ℓ ∈ J − f(d₁).
  - **Case A** (ℓ₀ ≥ 1/(2λ) ≥ V/2): Chebyshev gives a contribution ≤ C/log V.
  - **Case B:** ℓ ≤ ℓ₀/(1−w) ≤ ℓ₀ + 2λℓ₀².
    - Montgomery–Vaughan BT gives #primes ≤ 2 + 4H/log(2+H). For H ≥ 4 this follows from log(2+H) ≤ 2 log H.
    - This gives 6/ℓ₀ + 24w/log(2+2wℓ₀). The two sub-cases w ≤ V^{−1/4} and ℓ₀ > V^{3/4} are both correct.
  - **Summation.** Σ g(d₁)·C/log V ≪ (Π(ℓ−1)/(ℓ−2))/log V ≪ 1, and Σ_{d₁>1} g(d₁)/P⁺(d₁) ≪ Σ_q log q/q² < ∞. Both are correct.
- **Uniformity in λ.** It is automatic: Q(Z;λ) is non-decreasing in λ, so the bound at λ = 1/V covers every smaller scale. Both
  directions hold at every scale λ ≤ 1/V, with absolute constants and uniformly in S.
- **Factors.**
  - P₀(S_m) = A(V)·E_m(V) exactly.
  - A(V) ~ 2e^{−γ}C₂/log V ≈ 0.741/log V. This is correct, using (ℓ−2)/(ℓ−1) = (1−1/ℓ)(1−1/(ℓ−1)²).
  - E_m ≪ mm′/φ(mm′) ≪ log₂x, and E_m ≤ Π_{3≤ℓ≤V} (ℓ−1)/(ℓ−2) ≪ log V. Both are correct.
- **The two-sided claim.** "P₀ ≤ Q ≤ C·P₀" is a statement about the **model** only. The prime-side analogue (that the atom is
  attained by primes) is supported by numerics only, and the proof does not need it.

## 2. Lemma 3

- **(c) pattern sieve and (d) assembly: unchanged, correctly.**
  - The sieve level does not rise. A(E) is still sifted with z = y^{1/10} and X = y/d_E ≥ y^{3/4}, in dimension κ = 2
    (ω = 2 on S∖E, ω = 1 elsewhere), under HR Thm 2.2.
  - The only property used is that every ℓ ∈ S has ℓ ≤ V < z. This holds because u(y) > 10 for large y.
  - The constants do not depend on V, m or E, exactly as in the review of C52.
  - y^{1/u} only caps the model primes V. It is not a sieve level.
- **(a) tail.** Markov at 1/(3V) leaves ≤ π(y)(C/log V + 18V·(log x/log y)·y^{−1/2}). This is correct, using V ≤ y^{1/10} and
  log x ≤ (log y)². Only the final comparison differs from C52: there it is made against (log x)^{−1/5}, here against 1/log V.
- **(b) smooth exceptional set.** I checked the Rankin computation with α = log u/log V.
  - y^{−α/4} = e^{−(u log u)/4}, and Σ_{ℓ≤V} (ℓ^α − 1)/ℓ ≪ u/log u. This is standard.
  - With u = 10 log₂y/log₃y, (u log u)/4 = 2.5·log₂y·(1 − (log₄y − log 10)/log₃y) ≥ 2.4·log₂y. This holds only asymptotically, which
    is fine.
  - The result is ≪ π(y)(log y)^{−1.3} ≤ π(y)/log V.
  - The sum is monotone in V, so taking V = V* covers every V. BT needs d ≤ Vy^{1/4} ≤ y^{1/3}, which holds.
- **Small primes.** π(y^{1/10}) ≤ π(y)/log V. Correct.
- **(e) replaced by Lemma M**, at width 2/(3V) ≤ 1/V. Correct.
- **Conclusion.** Since E_m ≥ 1, every exceptional set, of size ≪ π(y)/log V, is absorbed. The lemma is uniform in squarefree
  m ≤ x and y ≥ exp(√log x).
- **Wording point (applied in `SHARPER.md`).** The steps that change from the proof of C52 are: (a) (the endpoint comparison), (b),
  the small-prime comparison, (e) (replaced by Lemma M) and (f) (dropped). Steps (c), (d), the reduction and the arithmetic of N_p are
  reused verbatim and validly. The sieve level does not rise.

## 3. Assembly

- **Coverage.**
  - Case 1: p ≤ e^{√log x}, bounded via Ψ.
  - Case 2: r ≤ 19. For m ≤ √x, the sum is ≤ (4x/log x)·Π_{ℓ≤19}(1−1/ℓ)^{−1}. For m > √x, there are ≤ (log x)^8 such m, each
    contributing ≤ √x.
  - Case 3: r ≥ 23.
  - These partition B(x).
- **Window.** |J_m| < 9/(4r) < 7/(3r) ≤ 1/(3V_m) when V_m ≤ r/7. Correct, since 2.25 < 2.33.
  - The bound 1/log V_m ≤ 3/log r + u(x)/log(x/m) needs r ≥ 19 and that u(·) is increasing for large arguments. Both hold.
- **Where each log₂x comes from. Both are confirmed.**
  - (i) The worst case E_m ≪ log₂x.
  - (ii) S₁ = Σ π(x/m)/log P⁺(m) ≪ (x/log x)·Σ_{r<√x} 1/r. I checked the bound T(r) ≪ log r/log x in all three ranges:
    - r > x^{1/4};
    - r ≤ x^{1/4} with k ≤ √x/r;
    - k > √x/r, via Rankin with β = 1/log r. This gives K^{−β} ≤ e^{−log x/(4 log r)}, and the product is ≪ log r because Σ(ℓ^β − 1)/ℓ ≪ 1.
- **S₂ ≪ x/log x.** I checked the dyadic blocks: Σ 1/m ≤ 2e^{−v_j/2} with v_j ≥ log x/(2j log 2), and Σ_j e^{−L/(4j)}/j² ≤ 4/L + max ≪ 1/L.
  This term costs only a factor u(x) = o(log₂x) extra.
- **Total.** x(log₂x)²/log x. Correct.
- **Wording point (applied in `SHARPER.md`).** S₁ is ≪ x·log₂x/log x. Only ≪ is proved, and only ≪ is needed; ≍ should not be stated.

## 4. Proposition 4

- **The linear system.** kr − m′p = m and mp − k′r = k, with determinant m′k′ − mk.
  - The determinant vanishes iff σ(m)σ(k) = 1, using m′ = mσ(m) and k′ = kσ(k) for squarefree m, k.
- **Degenerate case.** Multiply the first equation by σ(k): k′r = mp + σ(k)m. The second equation gives k′r = mp − k. Then
  σ(k)m = −k < 0, a contradiction. The degenerate case is inconsistent, as claimed. Verified.
- **Injectivity and count.**
  - The map {a,b} ↦ (m,k) is injective.
  - m < x^{1−α}.
  - a = bσ(b) ≤ x(log₃x + C), so k < (log₃x + C)·x^{1−β}.
  - Hence the count is ≤ (log₃x + C)·x^{2−α−β}. Correct.
- **Comment.** The range table in §5 of `SHARPER.md` is commentary only, for example its row Ψ(x, x^{1/u₀}) = x(log x)^{−1+o(1)}. Theorem 2
  does not use it.

## 5. Numerics (`sharper_check.out`)

- **Model.** The distribution is computed exactly on a grid, with Q bracketed by window widths λ ∓ (total rounding error).

  | V | Q/P₀ bracket | P₀·log V |
  |---|---|---|
  | 10³ | [1.0000, 1.0024] (3 excluded sets, K = 4000) | 0.7385 |
  | 3·10³ | [1.0000, 1.012] | 0.740 |
  | 10⁴ | lower end 1.0000 (coarse grid, upper end loose) | 0.7404 |

  P₀·log V approaches 0.741, as predicted.
- **Primes.** p ≤ 2·10⁶, V = 10³, 8 values of m: 30, 1155, 2310, 4199, 9699, 6545, 30030 and 46189. E_m ranges over 1.5–3.9, and
  **Q/P₀ lies in [0.995, 1.008]**.
- This matches the range 1.000–1.013 reported by `keylemma_fine.py`, and its outputs are consistent with mine.
- These are small scales, so they confirm Q ≈ P₀ (the atom dominates), not asymptotics.

## 6. Novelty of Theorem 2

- **Lemma M.**
  - It is the finite-V, Kubilius-model form of the Erdős–Kátai pinning argument (Erdős–Kátai 1979). Koukoulopoulos, Acta Arith.
    162 (2014) 223–241, proves the Erdős–Kátai conjecture for Σ(log p)^{−c}. For f(p) = 1/p, Q ≍ 1/log(1/ε) on integers is classical.
  - Lemma M is not new as mathematics, though its uniformity in the excluded set is what this application needs. `SHARPER.md` attributes it correctly.
- **Shifted primes.**
  - Elliott (Bull. AMS 1992, Acta Math. 1994) and Timofeev give W^{−1/2}-quality bounds for fixed shifts. These are as weak as C52.
  - S. Wong (Acta Arith. 84, 1998, shifted twin primes) is a related work that was not read. It is of the same Elliott type, so it is
    unlikely to pre-empt the result. It should be checked.
  - I found no published 1/log-type concentration bound for additive functions on ℓp + c that is uniform in large coefficients.
- **Verdict.** The theorem is new as far as checked, in the same sense as C52. The step forward is real: from a √log₂x saving to a
  saving of nearly log x. Methodologically it is a natural marriage of the one-sided pattern sieve of C52 with Erdős–Kátai pinning; an
  expert would call the technique routine. It remains an upper bound for a set conjectured to be empty.

# Part B. The count by largest prime (`FIXED_SIZE.md`)

**Theorem: VERIFIED.**
- **Determination.** a = b′ = M(Q)σ(Q), so Q determines P.
- **Every solution has a side with σ < 1.** σ(P)σ(Q) = 1 and σ(P) ≠ σ(Q), because a reciprocal sum of distinct primes is never 1.
- **Lemma (Chernoff).**
  - Dropping the factors with p ≤ λ is valid.
  - The bound log(1 − β(1 − e^{−t})) ≤ −βt + βt²/2 holds.
  - Mertens gives Σ_{λ<p≤y} 1/p = log(1/δ) + o(1).
  - So log Pr ≤ −λ(β log(1/δ) − 1) + O(λ/log λ), which needs δ < e^{−1/β}. With β = 1/2 the exponent is y^{e^{−2}−o(1)}. Correct.
  - The lower-bound remark (exponent ≤ 1/e) is correct.
- **Novelty.** Finiteness at fixed cardinalities (|P|, |Q|) is a different statement, with tower-type bounds. The theorem here counts
  by largest prime, where finiteness is trivial (2^{π(y)}); the content is the saving. So it is genuinely different, and new as far as
  checked. It is also elementary and modest.
- No numerics were needed; the argument is a short Chernoff bound.

## Not done or not read

- I did not read Erdős–Kátai 1979, Wong 1998 or Elliott's Acta paper; I saw only their abstracts and citations.
- I did not check HR Thm 2.2 line by line. The review of C52 covers it, and Lemma 3 does not change its use.
