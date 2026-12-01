# Referee A: report on the first version of the proof of C80 (Theorem 2: every c < 2, unconditional)

Independent referee report (Referee A), 2026-11-30, on the first version of the proof (md5 338bd5dd...). Toy checks: `checks.py` -> `checks.out`.
Line numbers refer to the version reviewed; section numbers are those of the published note (`../../../two-cycles/density-below-2/NOTE.md`),
in which the corrections listed here have been applied.

## Verdicts

| Part | Verdict | One line |
|---|---|---|
| Lemma Q (§2) | **REPAIRABLE** | The argument holds up, and I found no counterexample. One displayed inequality is wrong as written, the constants contradict each other, and K0 depends on epsilon. All of these are cosmetic. Weil–Bombieri is still cited, not checked. |
| The tree (§1: rows 0, H, T, N, coverage) | **VERIFIED** given the citations | I re-derived rows T and N, the class count and the coverage. Row H is cited (the H cases of Theorem V, C75, with M = 6c+2). |
| Thin row (§1) | **VERIFIED** | I re-derived the shell structure, the shell count, the near-miss, the pin, the product structure and the Credit lemma. |
| **Theorem 2 overall** | **REPAIRABLE, no fatal error found** | It stands once the Lemma Q fixes below are made, given the cited Weil–Bombieri bound and the cited Hölder/van der Corput chain. It should not be called refereed-VERIFIED until a second referee re-derives §2.3 (iii)–(vii) with explicit constants. |

I tried to break it and couldn't. I don't call it VERIFIED outright because the Lemma Q write-up has a false displayed inequality, and §2.3(iii) still needs a written Hölder chain with explicit constants.

## 1. Lemma Q (§2): what I checked

**Re-derived (by hand):**
- **§2.1 Orthogonality and reduced moduli.** Correct. phi(q') values of h per q', with q' | d^2 cube-free.
- **§2.2 Small q' ≤ N^{δ/2}.**
  - The Ramanujan sum c_{q'}(h') = mu(q') for gcd(h',q') = 1, and it is 0 when q' is not squarefree.
  - dens' = dens·q'/phi(q').
  - The error phi(q')·tau(d) is ≤ N^{-1/2}·N·dens.
  - sum_{q'} phi(q')^{1-k}(1+eps·phi)^k ≤ tau(d^2)(1+N^{-1/4})^k, and k·N^{-1/4} -> 0 since k = O(L^{c'}).
  - All correct. The main term τ(d²)ΠN/d² is lossy by τ(d²) = e^{o(S)}, which is harmless.
- **§2.3(i) Rankin tail over inactive e > N^{δ/16}.** With β = b/log log N and e^{2b} = (δ log N)^{1/2}:
  - the tail is ≤ exp(−(ε/64)·δ log N·(1+o(1)));
  - the product term is exp((δ log N)^{1/2}·log log log N) = N^{o(δ)}.
  - I checked this against the smooth-number heuristic (u = δ log N/(16 log y), tail ≈ e^{−u log u}), and they agree.
  - The "+1" terms (τ(d) = N^{O(1/log log N)}) are additive against N, not multiplicative, so they are harmless even though
    1/log log N ≫ δ here.
- **§2.3(ii) Blocks.** B* exists: q' ≤ rad(q')². Each annihilated block is ≤ N^{1−δ}, so H ≥ N^{δ/2}. r ≤ 2Λ/(1−δ)+1 and K' ≤ 2r ≤ K.
- **§2.3(iii) Postnikov.** (m+tB)·(m̄ − tB·m̄²) = 1 − t²B²m̄² ≡ 1 (mod l²) for l | B.
  - The first difference leaves a function of m mod l.
  - Any later difference by a step ≡ 0 (mod l) kills it.
  - Differences commute, so interleaving the blocks is fine.
  - A type-1 prime dies after one step.
- **§2.3(iv) Möbius on W.**
  - The expansion W = Σ μ(e')·Σ_{β∈Bad(e')} 1[m ≡ β (e')] is correct.
  - I checked the point most likely to fail: the "+1 + log q*" completion terms summed over e' ≤ G'. They total
    ≤ G'(log N)^{2^K}(1+log q*)|Kc|.
  - Relative to N' that is ≤ N^{−δ+δ/8+o(δ)} for a single l*, and smaller for composite B*. So it is fine, but the proof
    does not show this sum; it should be written out.
- **§2.3(v) Type-2 complete sum (stationary phase mod l²).**
  - Φ(u+lw) ≡ Φ(u) + lwΦ'(u) off the poles.
  - Non-degeneracy means only ε = 0 has τ_ε ≡ 0 (mod l). After clearing denominators, the numerator is nonzero at x = 0,
    so the polynomial is nonzero, of degree ≤ 2^{K'+1}.
  - Signed collisions τ_ε ≡ τ_ε' don't matter, because only the pole at 0 is used. Correct.
- **§2.3(vi) Degeneracy.**
  - Single l*: probability ≤ 2^K(1/l* + 1/H).
  - Composite B*: by CRT independence and near-uniformity mod g ≤ B* ≤ 2H, E[Π_deg l^{e_l/2}] ≤ 2^K(1+2^K)^{ω(B*)}.
  - Also ω(B*) ≲ δ log N/log(δ log N), so (2^{K+2})^{ω(B*)} = N^{O(Kδ/(ε log log N))} = N^{o(δ)}. Correct, but the convergence is
    extremely slow, with log(δ log N) ≫ 8K(K+2), K ≈ 12c(7c+2)+4. This is asymptotic only.
- **§2.3(vii) and §2.4.** q* ≥ N^{δ/4} in every case. The per-variable saving N^{−δ/C} has C = C(Λ, ε) independent of δ and k.
  The (log N)^{O(2^K)} losses are absorbed because δ log N ≥ (log N)^ε. Taking the product over k variables with the same h,
  and using d^{−2}·#h ≤ 1, gives ΠN·N^{−kδ/C} with no C^k factor. **Correct: the saving is uniform in δ and k.**

**Errors (exact locations) and minimal repairs:**
- **Q1 (line 189, false as written).**
  - The display reads |ΣF|² ≤ (2N'²/H)(1 + 2E_t|Σ_m F(m+tB)F̄(m)|/N').
  - Applied to F ≡ 1 it would give |ΣF| ≤ (6/H)^{1/2}N'. The correct Weyl–van der Corput bound is
    |ΣF|²/N'² ≤ 2/H + 4E_t|Σ_m F(m+tB)F̄(m)|/N', which puts a factor H on the second term.
  - The next display, (|T_e|/N')^{2^{K'}} ≤ C_K(N^{−δ/2} + E_t x(t)), is the correct form, and nothing downstream uses the wrong
    one. **Repair:** replace line 189.
- **Q2 (constants contradict each other).**
  - The statement (line 137) gives N^{−kδ/2^{K+6}} with K0 = K0(Λ).
  - Lines 176, 206 and 243 say "40 should read 64", and line 243 says the exponent is "40·2^{K+1}/ε".
  - §2.4 sets K0 = 40·2^{K+1}(…)/(ε·κ_min), so K0 depends on ε as well, and the statement must say K0 = K0(Λ, ε).
  - **Repair:** state the saving as N^{−kδε/(64·2^{K+O(1)})} and K0 = K0(Λ, ε, κ_min, target). In the application ε is fixed,
    so the theorem is unaffected.
- **Q3 (gap in the write-up, not in the mathematics).** The Hölder iteration with explicit C_K, and the "Rankin computation with
  2^K inserted" (line 205), are asserted, not written. I re-derived the second: Σ_{e'>G'}(2^K)^{ω(e')}/e' ≤
  exp(−βδ log N/16 + 2^K(δ log N)^{1/2}·log log log N), which is fine. The first is classical (Heath-Brown's q-analogue of van
  der Corput). **Repair:** write it out once.
- **Q4 (citation).**
  - The type-1 bound |Kc_l| ≤ 2^{K+2}l^{1/2} needs Bombieri/Perel'muter for f = P/Q mod l, with ≤ 2^{K'} simple finite poles
    plus a pole of order 1 at ∞ from yx.
  - The constant (Σ orders + #poles − 2 ≲ 2^{K'+1}) fits. f is not of Artin–Schreier form because it has a simple pole at 0,
    which needs l ≥ 2, and that holds.
  - For tiny l the bound is worse than the trivial bound but still true.
  - The lift to l² isn't needed: type-2 primes are handled by elementary stationary phase.
  - I did not re-read the primary source.
- **No counterexample.**
  - I tried: d = one prime just below N^{1−δ}; two such primes squared; d smooth over tiny primes (composite B*); mixed d;
    q' with type-1 and type-2 primes together; C = λ_d-type classes.
  - Each case reduces to an estimate that holds. The pointwise bound fails only if some active prime is in (N^{1−δ}, N], and
    the hypotheses exclude that.

**Numerical (toy scale, `checks.out`):**
- **Pointwise:** max_{q'>N^{δ/2}} |S(h)|/#n = N^{−0.34}, N^{−0.25}, N^{−0.12}, N^{−0.21} for the four d tested. That is well below
  the proof's N^{−δ/8} level.
- **Full count:** max_C M_d(C)/(count^k/d²) is 1.0000, 1.023, 2.89 (τ = 243), 1.037 at k = 6. It decays towards 1 as k grows, and
  is below τ(d²) once k ≥ 3–4.
- **What these tests don't show:** anything about δ → 0, k → ∞, or the S-scale. δ here is between 0.2 and 0.6, N ≤ 2000 and
  k ≤ 6. They only rule out a gross error in the bound's form.

## 2. The tree (§1)

- **Row 0 / non-H / k.** ω ≥ L/(2MS+2) ≍ L^{1/2−o(1)} > k = O(L^{c'}). Correct.
- **Row H.** CITED: the margins of the H cases of Theorem V (C75) with M = 6θ+2 for θ > 1 (case 2(i), 2(ii), 3 and 2') were re-checked
  separately. I did not redo it.
- **Row T.**
  - The count is ≤ Π_{i<k}2R_i·Ψ(X0x/ΠR_{<k}, 2R_k).
  - log of the first argument = L − O(kMS), not L + O(S), so the S-scale translation of the Ψ bound (SMOOTH Lemma 0, C67) isn't directly in range. The relative error
    O(kMS/L) costs O(kM·log L) = O(L^{c'}·log L) = o(S). The author's remark at line 65 covers this.
  - For tiny κ the translation isn't uniform, but Ψ is monotone in y, so use y = e^{S/(2c)}. **Minor wording fix.**
- **Row N.**
  - Lemma F with n2 = X_{≤T_Y} > D gives d | X_{≤T_Y}, d ∈ (D, T_Y·D], with every prime ≤ T_Y = R_k(Y)^{1−δ}.
  - I re-derived the cycle congruence (SUBEXP Lemma 1, C61). Write a = ℓA. Then b = Aσ(A)ℓ + A ≡ A(1+ℓσ(A)), so a·b̄ ≡ ℓ (mod ℓ²) and sbar(Y) ≡ λ_d.
  - gcd(m, d) = 1 because the members are coprime.
  - Lemma Q applies with Λ = (λ+M)/κ ≤ 2c(c+M).
  - Σ_{d>D} d^{−2} ≤ 1/D, and #d·e^{−(2λ+2M+c)S} ≤ e^{−(λ+M+c)S}.
  - The saving is min(1/(2κ)+λ, …) ≥ λ = c. The savings add, because the bound is ΠR·d^{−2}·#m, and the m-sum is a
    Ψ-count independent of the uniform-in-C bound. Correct.
- **Integer majorisation.** Primes r_i in their boxes, coprime to d, are integers coprime to d. Distinctness and primality are
  simply dropped. Correct.
- **Coverage and classes.**
  - Every non-H cycle with b > √x is in T, N(a), N(b) or Thin.
  - There are (2L)^{2k} = e^{O(L^{c'} log L)} = e^{o(S)} classes, iff c' < 1/2. Plus O(L)^2 boxes for F and D.
  - The row conditions are yes/no properties of the cycle, and the choice of which member to count uses class data only.
  - N ≤ 2#C, as in WINDOW §4 (C62).
  - Quantifiers: c, c', ε = (1−2c')/2, M, λ, Λ, K and K0 are fixed before x. δ, k, N = R_k ≥ e^{S/(2c)} → ∞ and
    δ log N ≥ (log N)^ε. Correct.

## 3. Thin row (§1)

- **Shell structure.**
  - If κ_X < (1−δ)κ_Y − (log 4)/S, then X_{≤T_Y} ≥ √x·e^{−kMS−k} > e^{λS}. Correct.
  - So κ_X ≥ (1−δ)κ_Y − O(1/S). Line 72 says o(1/S); it should say O(1/S), which is harmless.
  - log(2R_k)/log Z ≤ (1−δ)^{−2} + O(1/S) ≤ 1+3δ.
  - Mertens: Σ_shell 1/p ≤ log(1+3δ) + O(1/S²) ≤ 4δ, since 1/S = L^{−1/2+o(1)} = o(δ).
- **Shell count.**
  - Rankin with p^{1−σ0} ≤ e^w on the shell gives G·exp(−wu + 4δe^w). With e^w = u/(4δ) this is
    G·exp(−u log(u/4δ) + u). w ≤ log Q/4 holds.
  - S² = L·log L exactly, since log_2 x = log L. So u·log(1/δ) = (L/(κS))·c'·log L = c'S/κ and u·log u = S/(2κ)(1+o(1)).
  - log G = L − O(kMS + λS), and the relative error is o(1) at S-scale.
  - Toy check: the true counts are below the Rankin bound in all 3 shells (margins 2.8–4.3 in log).
- **Near-miss and pin.**
  - δ0 = 1 − σ(a_≤)σ(b_≤) ∈ [1/(a_≤·b_≤), 2X0L/Z].
  - σ(f) = 1/σ(Y) − σ(X_{>Z}), with σ(Y) = σ(d) + O(L/Z) and σ(d) ≥ 1/X0 − L/Z, so I(d) depends only on d.
  - Lemma 2(b) holds because gcd(f', f) = 1 for squarefree f, so σ(f) determines f.
- **Product structure.**
  - X ↦ (f, g, r) is injective.
  - The f-constraint depends on d only, the g-constraint on nothing, and the r-constraint on (d, fg), but it is bounded
    uniformly in C.
  - So #class ≤ Σ_d #f(d)·#g·ΠR·(d^{−2}+err) ≤ ΠR·#g·(4F²|I|+1)/D. Nothing is counted twice and nothing depends on anything
    else.
  - Lemma Q's hypotheses hold: the primes of d are ≤ Z ≤ R_k(X)^{1−δ}, d is coprime to X, and D·err ≪ D^{−1}e^{−cS}.
- **Credit lemma.** Re-derived. It matches checks.out (0 violations). The member to count is the one with the smaller λ, which
  is class data (F, D).
- **AM-GM.** (1/2+c')/κ + κ ≥ √(2+4c'), and κ_X, κ_Y, ζ agree up to factors (1 ± 3δ). Correct.

## 4. Sanity and novelty

- **Why the earlier work (C77) stopped at √2.**
  - TREE7's LL row already had credit ζ ≈ κ, with saving 1/(2κ) + κ ≥ √2, and a fixed ε1 shell, which gains only
    u·log(1/ε1) = o(S).
  - An earlier review named this exact route ("ε = δ → 0 slowly, (log x)^{−c}, c < 1/2 … needs a fully uniform-in-δ
    Theorem 1 … worth a separate attempt").
  - The √2 "ceiling" (the remark in C77) was not a theorem, and it assumed fixed ε1.
  - So the new content is (a) carrying out the uniform-in-δ Lemma Q and (b) combining it with TREE7's two-count credit. There is
    no conflict with earlier refereed work.
- **Does it prove too much?**
  - The constant 2 comes only from the class count, e^{k log L} with k ≍ L^{c'}. Nothing in the argument goes past 2.
  - The inputs specific to 2-cycles (the cycle congruence, near-miss, pin) are all genuine consequences of σ(a)σ(b) = 1. A random
    model without them gets no ζ credit.
  - No known lower bound is contradicted.
- **Prior art.**
  - Counting integers whose primes all lie in [z, y] (Ψ(x; z, y), or Friedlander's θ, Saias's Θ) is classical. The shrinking-shell
    Rankin bound is a routine exercise and should not be presented as new.
  - q-van der Corput with Postnikov shifts is classical (Heath-Brown; Irving; Wu–Xi).
  - What would be new is only the uniform-in-δ bookkeeping and its use for 2-cycles.
  - Sources (generic search; secondary): [arXiv 1711.06422](https://arxiv.org/pdf/1711.06422), which states the Ψ(x;y,z)
    notation and cites Friedlander Thm 1; [Hildebrand–Tenenbaum survey](https://tenenb.perso.math.cnrs.fr/PPP/Survey_friables.pdf).
    I did not read Friedlander's primary paper.

## 5. What remains before the result is claimed

1. Fix Q1 and Q2. Write out Q3: the Hölder chain with explicit C_K, and the completion "+1" sum.
2. Check Bombieri/Perel'muter in the primary source, including the constant for ≤ 2^{K'} simple poles plus a linear term.
3. Have a second referee re-derive §2.3 (iii)–(vii) independently. That is where the whole gain over √2 comes from.
4. Present the result as asymptotic only: the o(δ) losses need log(δ log N) ≫ K², with K ~ 10².

## Provenance

- **Re-derived:** all of §1, §2.1, §2.2, §2.3(i)–(vii) at the level above, SUBEXP Lemma 1, BASE Lemma 2(b), and the near-miss.
- **Checked numerically (toy):** the pointwise bound, the full count, the shell count, and the Credit lemma (author's checks.out).
- **Taken from citations:** Theorem V H cases (C75, with M = 6c+2), Lemma F (FREE_WINDOWS, C69), the Ψ translation (SMOOTH Lemma 0, C67),
  Weil–Bombieri, and the Heath-Brown A-process inequality.
