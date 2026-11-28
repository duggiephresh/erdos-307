# Review of Theorem T (C72) and Theorem S‴ (C73): three passes

Date 2026-11-28. Independent reviews (not human-reviewed; see the AI-use statement in `ACKNOWLEDGMENTS.md`) of `two-cycles/NEAR_ONE.md`: Theorem T, $N(x)\le x\exp(-(c+o(1))\sqrt{\log x\log_2x})$ for every $c<\sqrt{2/3}$ (C72), and Theorem S‴, the same for every $c<1$ (C73).
[W] is `two-cycles/WINDOW.md`, [K] is `two-cycles/SUBEXP.md`, [S] is `two-cycles/SMOOTH_COFACTORS.md`, [Q] is `kloosterman/CUBEFREE.md`.

- **Pass 1** reviewed an outline of Theorem T (the case structure and the use of [Q] Corollary 4 on the part of a member that is smooth relative to the other member's $k$-th prime). Verdict: correct as an outline, no false step; a full write-up was required, and two points
  (the order of the cases; $\varepsilon\to0$ at the end) were to be stated. Both are stated in the note. Files: `pass1_checks.py`.
- **Pass 2** reviewed the written note: Lemma 3, Lemma 3′, [Q] Corollary 4, Lemma E, Theorem T and Theorem S‴. Verdict: all VERIFIED. Files: `pass2_checks.py`.
- **Pass 3** is a second, independent full review of Theorem S‴, formed before the other reports were opened. Verdict: VERIFIED. Files: `case5_grid.py` / `case5_grid.out`.

**Final verdicts: Theorem T VERIFIED; Theorem S‴ VERIFIED (two independent passes).** No gap or false step was found. Both results are asymptotic and wholly ineffective ($k\approx2^{7054}$ already at $c=0.9$); that is a property of the
statement, not a defect of the proof. Novelty and priority were not checked in these passes (the exponential-sum input is discussed in `kloosterman/CUBEFREE.md` §6).

| Item | Verdict |
|---|---|
| Lemma 3 (the divisors of [W] Proposition 3.1 are smooth) | VERIFIED |
| Lemma 3′ ($k$-tuple count with smooth modulus, including Step 0) | VERIFIED |
| [Q] Corollary 4, both cases | VERIFIED |
| Lemma E ([S] Lemma 5.1 with a general lower level) | VERIFIED |
| Theorem T assembly | VERIFIED |
| Theorem S‴ assembly (Case 5′) | VERIFIED, twice |

# Pass 1: the outline of Theorem T

The outline used thresholds (discard $b<xe^{-S}$, gap $\ge2$, tops $\le e^{12S}$) that give a saving exactly 1; the note uses $xe^{-2S}$, gap $\ge4$, $e^{14S}$ so that the same cases serve every target below 1. The checks below are otherwise unchanged.

### 1.1 Case 4: applying the sum estimate. VERIFIED
**Setup.** Take a class where b's profile is fixed and a_≤ > D = P_k^A. Greedily choose a divisor d | a_≤ with
d ∈ (D, D·P_k^{1−ε}]. It exists because a_≤ > D. Its primes are ≤ P_k^{1−ε} ≤ P_i^{1−ε} for every i.

**Size of the modulus.** d ≤ P_k^{A+1−ε}, so q^η = d^{2η} ≤ P_k^{(A+1−ε)/(A+1)} < P_k ≤ P_i. This is the hypothesis
"P ≥ d^{2η}" of [Q] Corollary 4, with η = 1/(2A+2) ≤ 1/2. Every variable prime p_i satisfies p_i > P_k.

**Möbius, and the split by q′.** Both are inside [Q] Corollary 4, which handles h with gcd(h, d²) > 1.
- It uses Möbius over e | d₂ (with (n, d) = 1 not periodic mod q₁).
- Case A, q₁ ≤ P^{2−ε}: Estermann + Pólya–Vinogradov through [K] Lemma 2.
- Case B: Corollary 2 on intervals shortened to N_e ≥ P^{1−ε/2}/2, with primes of q₁ ≤ P^{1−ε}. Corollary 4's proof checks
  yW ≤ N_e for these.

The outline's "N_u" is not defined there. Corollary 4 is the right citation, and it covers both regimes uniformly in h. It
uses the "weakest smoothness" regime, k_0 = ⌈4/(ηε)⌉ and δ* = η·2^{−k_0}/(k_0+2). This is the correct regime, not the
2^{−1/η} one: for A = 10 and ε = 1/12, k_0 = 1056 and δ* ≈ 2^{−1071}.

**Counting.** Orthogonality gives
M_d ≤ q⁻¹·Σ_{t|q} φ(t)·∏_i P_i·d^{o(1)}·(t⁻¹ + t^{−δ*})^k ≤ ∏P_i·d^{o(1)}·τ(d²)/d², once kδ* ≥ 2.
After that, no error term is left over q′: each t > 1 contributes ≤ t^{1−kδ*} ≤ t⁻¹. Summing over d > D gives ≤ ∏P_i·e^{o(S)}/D.
The size of the window is irrelevant because there is no "+1". With #m ≤ x/∏P_j, the class count is ≤ x·e^{o(S)}·P_k^{−A}.
Since P_k ≥ e^{√(3/8)S} once Case 3 is excluded, the saving is ≥ 6.1 for A = 10.

**Costs.** For fixed k, all of the following are e^{o(S)}:
- (log x)^{2k} dyadic profiles;
- τ(d)^k, with log d = O(S);
- d^{k·o(1)}.

The Ψ ranges need log(x/∏P_j) ≥ L − 12kS = L(1 − o(1)). This is true asymptotically and absurd numerically. The mirror case
(b_≤ > R_k^A: variables from a, d | b, using [K] Lemma 1's second congruence) is identical.

### 1.2 Case 2 (top-prime gap). VERIFIED
**[W] Lemma 1.3 is symmetric.** Lemma 1.2 gives b ≡ ℓa (mod ℓ²) for ℓ | b. With a = kr this reads k′r + k ≡ ℓkr (mod ℓ²),
which is the same form with (m, n) → (k, r). This is Remark (iii), and ℓ ≠ r because gcd(a, b) = 1.

**The count when μ₁ ≥ α₁ + 2.** Take the greedy divisor of b in (D₁, 2P₁D₁], with D₁ = √(R₁/P₁), and count r₁ in classes mod d²:
(Xx/R₁)·(R₁/D₁ + 2P₁D₁) = 3Xx·√(P₁/R₁) ≤ x·e^{−(1−o(1))S}.
The mirror case uses a's greedy divisor and the variable p₁ (Lemma 1.3 directly).

**Is "b ≥ x·e^{−S}" WLOG?** Yes. The discarded cycles number ≤ x·e^{−S}, which is below the target since 1 > √(2/3). It is used
twice:
- here, to guarantee b > D₁ (D₁ ≤ √(Xx) < x·e^{−S});
- in Case 5's forcing.

### 1.3 Case 5 (forcing and the diagonal). VERIFIED (the write-up is the note's §5)
**The forcing.** After Cases 1–4:
- R₁ ≤ e^{12S};
- a > b ≥ x·e^{−S};
- a_≤ ≤ P_k^A.

So a_> ≥ x·e^{−(12A+1)S} is made of primes ≤ e^{12S}, which gives ω(a_>) ≥ (L/S − 12A − 1)/12 → ∞ ≫ k. Every prime of a_> is
> P_k^{1−ε}, and if a has ≥ k primes above T then its k-th largest prime is > T. So μ_k ≥ (1−ε)α_k − o(1), with μ_k the level of
the k-th largest prime. The definitions match. Symmetrically, α_k ≥ (1−ε)μ_k.

**The windows.** Take y = α_k and γ = (y/3)(1−2ε). The Lemma 2 window tops are e^{3γS+o(S)} = e^{y(1−2ε)S+o(S)}. These lie below
P_k with margin 2εy, and below R_k ≥ e^{(1−ε)yS} with margin εy. This is exactly [S] Lemma 5.1's condition P_k ≥ D₂·e^{2ηS},
with [K] Lemma 3 used at Y = ⌊P_k^{1/2}⌋. That combination was reviewed in C68.

Exactly γ = y/3 would not be allowed: the window top would reach P_k and the error d/P_i would be about 1. The factor (1−2ε) is
needed.

**The cofactors** are 2P_k-smooth and 2R_k-smooth because the variables are the k largest primes. Count 1 saves 1/(2y) + γ, and
Count 2 saves 1/(2μ_k) + γ ≥ (1−ε)/(2y) + γ. This matches the outline.

**The minimum.** min_y (1/(2y) + y/3) = √(2/3), attained at y = √(3/2). Checked: with ε fixed it is √(2(1−ε)(1−2ε)/3). For
ε = 1/12 that is 0.714, so ε → 0 is required.

**The error term.** The per-variable error is e^{−min(α_k/2, εy)S}, and k ≥ 2/δ* far exceeds what that needs.

### 1.4 Coverage. VERIFIED
1. Discard b < x·e^{−S}.
2. Case 1: P₁ and R₁ both > e^{10S}. The Lemma 2 windows with D₁ = E₁ = e^{2S} save min(2, 10 − 6) = 2.
3. Case 2: gap ≥ 2.
4. Otherwise both top primes are ≤ e^{12S}. Then both members have ≫ k primes (the same computation as the forcing), so "members
   with < k primes" cannot occur after Case 2.
5. Case 3 uses [K] Lemma 4 with z = e^{√(3/8)S} and Z = e^{12S}. The hypothesis P⁺ ≤ Z holds because of the ordering, and
   1/(2√(3/8)) = √(2/3).
6. Case 4 and Case 5 are complementary.

The number of classes is e^{o(S)}. The order of the cases matters, because Case 3 is only valid after Cases 1–2. The outline's list
is ordered correctly but does not say this.

### 1.5 Consistency with earlier ceilings. VERIFIED (consistent)
The outline's constant exceeds the ceiling $1/\sqrt2$ that holds for gap-proposition windows alone (the one-member-huge case; the optimality statement of C67, Proposition 5, concerns those windows only) and the value $\le0.756$ of a $k$-prime free-window model
that had no use of [Q]. Neither is a contradiction: the binding case of the first is removed by Case 2 (free windows), and the adversarial profile of the second ($b$ with top prime at level 1.45 and $k$-th prime at 1.15, $a$ pure at 1.95) falls into
Case 4 here, where $b_\le=b$ and the moduli go up to $R_k^{A+1}$ through [Q]. The proof's saving is bounded by 1 in every class, so the shape is unchanged.

### 1.6 Points raised
- With $\varepsilon$ fixed the saving is $\sqrt{2(1-\varepsilon)(1-2\varepsilon)/3}$ ($0.714$ at $\varepsilon=1/12$), so $\varepsilon$ must go to $0$ at the end; stated in the note's conclusion.
- The order of the cases matters (Case 3 is valid only after Cases 1 and 2); stated in the note.
- The result is wholly ineffective.
- A heuristic remark about primes of $d$ up to $N^{1+\eta_0}$ was judged unproved and is not part of the note.

# Pass 2: the written note

### 2.1 Lemma 3. VERIFIED

I checked it line by line against [W] Proposition 3.1 and Lemma 2.1. Lemma 3 does **not** obtain smoothness by inspecting [W]'s
proof after the fact. It re-runs the argument with one change: s_a is defined as the *full* T_a-smooth part of a,
instead of [W] Lemma 2.1's greedy prefix.

The steps:
1. If s_a > D_1, Lemma 1 (the greedy step over the primes ≤ T_a, with consecutive ratios ≤ T_a) gives a divisor
   d | s_a in (D_1, T_aD_1]. This d is T_a-smooth.
2. Otherwise s_a ≤ D_1, and A = a/s_a has every prime > T_a. A > 1 because a > D_1.
3. Then σ(A) < k_a/T_a: A has at most k_a primes, at least one, each > T_a. This is exactly the structure the proof of [W] Proposition 3.1
   uses after Lemma 2.1.
4. δ_0 = 1 − σ(s_a)σ(s_b) = σ(A)σ(b) + σ(s_a)σ(B). This uses σ(a)σ(b) = 1 ([W] Lemma 1.1) and the additivity of σ over
   coprime squarefree factors.
5. Lower bound: the numerator s_as_b − s_a′s_b′ is a positive integer, so δ_0 ≥ 1/(s_as_b) ≥ 1/(D_1E_1).
6. Upper bound: σ(s_a) ≤ σ(a) < 1 and σ(b) ≤ X, so δ_0 < Xk_a/T_a + k_b/T_b ≤ 1/(D_1E_1).
7. Steps 5 and 6 contradict each other.

Edge cases hold: s = 1, B = 1, and equality in (3.1), because the inequality in step 6 is strict. With [S] Lemma 2's
choice (K = log(Xx)/log 2 ≥ ω), T_a = 2XKD_1E_1 = D_1E_1·e^{o(S)}.

So Prop 3.1 divisors can be taken T_a-smooth. This is the stated mechanism, and it is sound.

### 2.2 Lemma 3′. VERIFIED

**Step 0 (uniform form).** Two things in Corollary 4's proof depend on something other than d:
- the condition P ≥ P_0(ε) in Case B;
- the absolute constants.

Taking d ≥ d_0 forces P ≥ d^{2η} ≥ P_0. Everything else in the d^{o(1)} is τ(d)² and C_{k_0}(q_1)^{2^{−k_0}}, which
depend on d only. For d < d_0, the trivial bound |S| ≤ P ≤ d_0²·P·q_1^{−1} holds. So (0) is uniform in P and h.

**Orthogonality and classes.** The h with q/gcd(h,q) = t form one class, and on that class q_1 = t. The sup factors
(i ≥ 3) satisfy |S_i| ≤ 2C_0·P_i·d^{ν′}·t^{−δ*}, and every box meets (H1) and (H2) because P_i ≥ P_min.

**Parseval for i = 1, 2.** n̄ mod t determines n mod t, so N_c ≤ P_i/t + 1 and Σ_c N_c ≤ P_i, giving
Σ|S_i|² ≤ P_i²(1 + t/P_i). The Cauchy–Schwarz step is correct; its constant 4 is loose but valid.

**Assembly.** With g = (k−2)δ* ≥ 1 − η and t ≤ d² ≤ P_min^{1/η}, we get t^{1−g} ≤ P_min^{(1−g)/η} ≤ P_min. So every term
is ≤ 4, and there are τ(d²) = 3^{ω(d)} terms. The final bound C·d^ν·∏P_i/d² follows.

### 2.3 [Q] Corollary 4. VERIFIED

**Möbius reduction.** This is [K] Lemma 2's reduction. The coefficient h_1ē is coprime to q_1, and J_e = (P/e, 2P/e].

**Case A (q_1 ≤ P^{2−ε}).** [K] Lemma 2 gives τ(d)(P/q_1 + q_1^{1/2+o(1)}). Then q_1^{1/2} ≤ P·q_1^{−ε/4}, because
(2−ε)(2+ε) ≤ 4.

**Case B (q_1 > P^{2−ε}).**
- Terms with e > P^{ε/2} contribute at most τ(d)·P^{1−ε/2}, which is ≤ τ(d)·P·q_1^{−ηε/2} because q_1 ≤ P^{1/η}.
- For e ≤ P^{ε/2}, apply Corollary 2 with y = P^{1−ε}. Then:
  - W ≤ q_1^{1/(k+2)} ≤ P^{ε/4}, since 1/(η(k+2)) ≤ ε/4 by the choice k = ⌈4/(ηε)⌉;
  - yW ≤ P^{1−3ε/4} ≤ N_e;
  - y/q_1 < P^{−1}, so 1/W ≤ P^{−1/(k+2)};
  - the exponent is 2^{−k}/(k+2) in P, which is at least δ* in q_1 because P ≥ q_1^η.
- The hypotheses of Theorem 1 and Corollary 2 hold:
  - q_1 is cube-free;
  - every prime of q_1 is ≤ y ≤ N_e;
  - each r_j < yW ≤ N_e;
  - small primes ℓ ≤ k go into q_♭ = O(1).

`checks.py` confirms the exponent chain and δ* ≤ min(ε/4, ηε/2).

**Correction recorded.** δ* does not shrink like 2^{−(1−η)/(ηε)}; it shrinks like η·2^{−⌈4/(ηε)⌉}/(k_0+2).
(1−η)/(ηε) is Corollary 3's threshold for k, not this exponent. This is harmless: any fixed δ* > 0 suffices, through (K).

### 2.4 Lemma E. VERIFIED

It is [S] Lemma 5.1 with z replaced by e^{ℓ_0S}, η replaced by ξ, and e^{8S} replaced by e^{O(S)}.

**[K] Lemma 3's hypothesis.** At Y = ⌊P_k^{1/2}⌋, the condition Y·W_q(Y) ≤ P_k needs only τ(d²) = e^{o(S)} and
P_k ≥ e^{ℓ_0S}.

**Error bound.** I re-derived it as e^{−(k−2)·min(ℓ_0/2, 2ξ)·S}·(2D_2/P_k + 2/D_1), which is ≤ e^{o(S)}(1/D_1 + e^{−2S})
under (k−1)·min(2ξ, ℓ_0/2) ≥ 2.

**Where [S] used P^+ ≤ e^{4S}.** [S] used it only through ∏P_j = x^{o(1)} and log D_2 = O(S). Both still hold for fixed k
with M_0 = 14.

### 2.5 Theorem T. VERIFIED

**Case order.**
- The discard (b ≤ xe^{−2S}) comes first.
- Case 1 (both top levels > 10): Prop 3.1 windows at e^{2S}, then [W] Lemmas 4.1 and 4.2. Saving 2.
- Case 2 (gap ≥ 4): a free window with T = 2R_1. Lemma 1 applies because a_T = a > D_1. Saving ≥ 2.
- Only after Cases 1–2 are all primes < 2e^{14S}. Then ω > 2k, and the k-profiles and ∏P_j = x^{o(1)} are available.
  Cases 3–5 correctly rely on this.
- Case 3: Lemma 2 plus Ψ monotonicity give saving 1/(2ℓ_0) = c.
- Case 4: Lemma K with D_1 = P_k^A and D_2^{2η} = P_k^{(A+1−ε)/(A+1)} ≤ P_k. Saving ≥ 6.

**Case 5 forcing.** a_≤ ≤ P_k^A leaves x^{1−o(1)} built from primes in (P_k^{1−ε}, 2e^{14S}). That is more than k primes,
so 2R_k > P_k^{1−ε}. The same holds symmetrically.

**Window margins.** Window tops are ≤ e^{y(1−2ε)S+o(S)}. The margins are 2εy ≥ 8ξ against P_k and εy ≥ 4ξ against R_k,
compared with the 2ξ required.

**Diagonal value.** The diagonal value is (1−2ε)(1/(2y) + y/3), with minimum (1−2ε)√(2/3). ε is chosen per c, and the
limit is taken only at the end. Coverage is complete: Cases 4 and 5 are complementary given not Case 3, and there are
e^{o(S)} classes.

### 2.6 Theorem S‴. VERIFIED

**Case 5′ parameters.** Put δ = c − 1/(2α_k) and ε′ = c − 1/(2μ_k). Both are > 0 because both levels exceed
ℓ_0 = 1/(2c).

**Smoothness.** log T_a and log T_b equal (δ+ε′)S + o(S). The forced band (max ≤ m/(1−ε)) gives
(1−ε)m − (δ+ε′) ≥ (1−ε)(m + 1/m) − 2c − o(1) ≥ 14ξ − o(1). This uses m + 1/m ≥ 2, and the gap is a positive constant
times S. So T_a ≤ P_k^{1−ε} and T_b ≤ R_k^{1−ε}: (H1) holds for both counts. The grid check in `checks.py` agrees, with
margin ≥ 14ξ.

**Size.** D_2, E_2 ≤ e^{3cS}, and 2η·3c < 0.28 < 1/2 ≤ ℓ_0 < m, so (H2) holds.

**Counts.** Count 1 saves 1/(2α_k) + (1−ν)δ ≥ (1−ν)c. Count 2 is the same, with x → Xx and X = e^{o(S)}.

**Binding case.** Both members are built from primes near e^S (y = 1). There the trivial saving is 1/2, and each Prop 3.1
count saves 1/2 + γ with γ < 1/2: the counts tie at 1 exactly in the limit. Case 5′ never needs D_2 < P_k. It needs only
the smoothness T ≈ D_1E_1 < P_k^{1−ε} and D_2^{2η} ≤ P_k, both verified.

**Cases 1–4 with S‴'s parameters.** ℓ_0 ≥ 1/2, so Case 4's saving is ≥ 4.95. Cases 1 and 2 and the discard give 2;
Case 3 gives c. Coverage is as in T.


### 2.7 Sanity questions

**Is "every c < 1" plausible, and why is 1 the natural limit?** A class at level y costs about
∏P·Ψ(x/∏P, 2P_k) ≈ x·e^{−S/(2y)} (the Ψ balance), and a divisor window at D_1 = e^{γS} saves a further e^{−γS}. With
Prop 3.1 windows, the divisors are D_1E_1-smooth, and [Q] accepts moduli whose primes are below the variables
(≤ P_k^{1−ε}). This forces γ_a + γ_b ≲ y, so the weaker of the two counts saves at most 1/(2y) + y/2. That is ≥ 1, with
equality at y = 1. So 1 is exactly where Ψ's 1/(2y) meets the smoothness ceiling y/2 for this toolkit.

Going past it would need one of:
- SK² with a prime of d above N, which is the open q = ℓ², N < ℓ range;
- a coupling with smoothness exponent below 2;
- a joint count.

This matches the note's §6 ("The binding class"). It is an explanation of the method's limit, not an impossibility theorem. As a further check,
this shape is still far weaker than Pollack 2026's amicable bound (secondhand, as in C61; I did not re-read that
paper), so "c → 1" is not implausibly strong.

**Hidden circularity?** None found. k, k_0, δ*, η, ν, ε, A, ℓ_0 and C depend only on c, never on x. The x-dependent
quantities are:
- K = log(Xx)/log 2, which is only an upper bound for ω and never a number of variables;
- X ≪ log_3 x;
- the class count (3L)^{2k}.

All three are e^{o(S)} for fixed k. The order of limits is correct: x → ∞ for fixed c, then c ↑ 1.


### 2.8 Cosmetic and minor points (none affects correctness)
1. Lemma K writes Σ_{d>D_1} d^{ν−2} ≤ 2D_1^{ν−1} for real D_1. This is fine here, because D_1 is an integer in every use
   (P_k^A, or a ceiling), and harmless in any case.
2. Lemma 3′'s Cauchy–Schwarz constant "4·max(1, t/P_min)" can be 2. It is loose but valid.
3. An earlier draft marked [Q] Corollary 4 as "re-checked and accepted"; it is now independently VERIFIED (2.3), including Case A via [K] Lemma 2.
4. δ* does not decay like 2^{−(1−η)/(ηε)} (see 2.3); it is η·2^{−⌈4/(ηε)⌉}/(k_0+2).

### 2.9 Residual dependencies (not re-reviewed here)
- [Q] Theorem 1 and Corollary 2 (VERIFIED in `reviews/kloosterman-cubefree/REVIEW.md`).
- [K] Lemmas 1 and 2 (reviewed with C61; Lemmas 1 and 2 were re-read and agreed).
- [S] Lemma 0 and the citation [Ψ].
- Estermann [E] and Weil–Bombieri [WB]: constants secondhand, robust.
- [W] Lemma 1.1, which rests on Ufnarovski–Åhlander.

Novelty and priority against the literature were not checked in this pass. Given the size of the claim, a second independent review was run (Pass 3).

# Pass 3: second independent review of Theorem S‴

**Verdict:** **VERIFIED.** I found no gap, false step or hidden x-dependence. The result is asymptotic and wholly ineffective (k ≈ 2^{88/ε}, ε = (1−c)/8).

### 3.1 Skeleton in the reviewer's words
- **Setting.** Cycle {a,b}, b < a ≤ Xx, both squarefree, coprime, σ(a)σ(b) = 1. S = √(L log₂x). "Level" of P is log P/S.
- **Discard** b ≤ xe^{−2S} (b fixes the cycle): saving 2.
- **Case 1** (both top primes above level 10): Prop 3.1 windows at e^{2S}, plus the one-prime counts [W] Lemmas 4.1 and 4.2. Saving 2.
- **Case 2** (top levels differ by ≥ 4): a free greedy window in the member with the smaller top prime, against the other member's
  top prime. Saving ≥ 2. Afterwards every prime is < 2e^{14S}, so ω(n) ≫ L/S > 2k, the k largest primes of each member are variables,
  ∏P_j = x^{o(1)}, and there are (3L)^{2k}·4 = e^{o(S)} classes (k-profile of b and of a, plus two bits).
- **Case 3** (the k-th largest prime of either member is below level ℓ₀ = 1/(2c)): trivial profile count ∏P·Ψ(x/∏P, 2P_k). Saving c.
- **Case 4** (the P_k^{1−ε}-smooth part a_≤ of a exceeds P_k^A, or mirror): free window inside a_≤ at P_k^A, giving a divisor whose
  primes are all ≤ P_k^{1−ε}; Lemma K ([Q] Corollary 4 on the k variables of b). Saving ≥ Aℓ₀(1−ν) ≈ 5.
- **Case 5′** (the rest): forcing gives α_k ≈ μ_k within a factor 1−ε. Prop 3.1 windows D₁ = e^{δS}, E₁ = e^{ε′S} with
  δ = c − 1/(2α_k), ε′ = c − 1/(2μ_k). Lemma 3: the divisor found is T-smooth, T ≈ D₁E₁. Lemma K on the other member's k largest
  primes. Count = Ψ-cost x·e^{−S/(2α_k)} × divisor saving D₁^{−(1−ν)}, so saving ≥ c(1−ν).
- **Saving exponent.** Min over cases is c(1−ν) (Cases 3 and 5′). The binding constraint is smoothness: δ + ε′ < (1−ε)·min(α_k, μ_k),
  i.e. 2c < (1−ε)(m + 1/m), which is feasible for every c < 1 and tight at m = 1, c → 1.

### 3.2 Attacks on the weak joints

**(a) Lemma 3 (Prop 3.1 divisors are T-smooth).** Sound. It is not a reading of the proof of [W] Proposition 3.1 but a re-run of it. s_a is defined as the
full T_a-smooth part of a. If s_a > D₁, the greedy Lemma 1 gives a divisor of s_a in (D₁, T_aD₁], and it is T_a-smooth. Otherwise
A = a/s_a > 1 has only primes > T_a, at most K of them. Then δ₀ = 1 − σ(s_a)σ(s_b) = σ(A)σ(b) + σ(s_a)σ(B) (identity checked by
expansion). The lower bound δ₀ ≥ 1/(s_as_b) ≥ 1/(D₁E₁) holds because the numerator is a positive integer. The upper bound is strict:
δ₀ < XK/T_a + K/T_b = 1/(D₁E₁), because σ(A) < K/T_a, σ(b) ≤ X and σ(s_a) ≤ σ(a) = b/a < 1. Contradiction.
- Uniformity: T_a = 2XKD₁E₁ with K = log(Xx)/log 2 and X ≪ log₃x, so T_a = D₁E₁·e^{O(log L)}, uniformly over all cycles.
- The mod-d² congruence ([K] Lemma 1) needs only d | a squarefree. It gives Σ q̄_i ≡ C_d(m) with C_d depending on (m, d) only.

**(b) [Q] on the diagonal.**
- *Smoothness hypothesis (H1).* [Q] Corollary 4 needs every prime of d to be ≤ P^{1−ε}, where P is the lower end of each variable's box.
  Lemma K applies it to every box P_i ≥ P_k. In Case 5′:
  - log T_a = (δ + ε′)S + O(log L);
  - (1−ε)α_k − (δ + ε′) ≥ (1−ε)(m + 1/m) − 2c − o(1) ≥ 2(1−ε−c) − o(1) = 14ξ − o(1).

  This uses 1/(2α_k) + 1/(2μ_k) ≥ (1−ε)/m, from max ≤ m/(1−ε) + o(1) (forcing). So T_a ≤ P_k^{1−ε} with a margin of 14ξS − o(S),
  and the same holds for T_b against R_k. The grid check over the whole forced band (c up to 0.999) gives a minimum margin of
  1.036·14ξ (`case5_grid.out`).
- *Size hypothesis (H2).* d ≤ D₂ = T_aD₁ ≤ e^{(2δ+ε′)S+o(S)} ≤ e^{3cS}, and 2η·3c = 3c/11 < 0.28. Since P_k ≥ e^{ℓ₀S} with
  ℓ₀ = 1/(2c) > 1/2, d^{2η} ≤ P_k holds with a margin of about 0.5·S (grid: minimum 0.50).
- *Cor. 4 itself.* I re-derived both cases.
  - Case A is [K] Lemma 2: q₁^{1/2} ≤ P·q₁^{−ε/4}.
  - In Case B, W ≤ q₁^{1/(k₀+2)} ≤ P^{1/(η(k₀+2))} ≤ P^{ε/4} and yW ≤ P^{1−3ε/4} ≤ N_e. Also q₁ > P^{2−ε} > y, so W > 1 and
    1/W ≤ P^{−1/(k₀+2)}, and every r_j < yW ≤ N_e. The Möbius tail is e > P^{ε/2}.
  - The exponent converts to δ* in q₁ through P ≥ q₁^η.
- *Lemma 3′.* I checked Step 0's uniformity: the only non-d dependence is P ≥ P₀(ε), which is forced by d ≥ d₀. I also checked the
  per-class Parseval bound (N_c ≤ P_i/t + 1), and that each class term is ≤ 4 when g = (k−2)δ* ≥ 1−η and t ≤ d² ≤ P_min^{1/η}.
  Correct.

**(c) The binding class and the tie at 1.** The binding class is y = 1: both members made of primes near e^{S}. There the Ψ-cost is 1/2,
and each Prop 3.1 count adds γ with 2γ < (1−ε)·1. So all three tie at 1 only in the limit ε → 0, c → 1. For fixed c < 1 the margin is
14ξ > 0. The class is not empty heuristically: such members number x·e^{−S/2}. The theorem claims c < 1, not c = 1, and I agree that
1 is exactly the limit of this toolkit.

**(d) Coverage.**
- b ≤ xe^{−2S}: discarded. Members of size between xe^{−2S} and xe^{−S} go through the cases with the bound b ≤ x.
- Members with fewer than k primes in range cannot occur after Cases 1–2: every prime is < 2e^{14S} and n > xe^{−2S}, so ω(n) > 2k.
- Very smooth members (small k-th prime) fall in Case 3. Ψ is monotone in w, so levels below ℓ₀, even bounded P_k, are covered at
  level ℓ₀ ([S] Lemma 0 holds on [ℓ₀, 14]).
- Case 5′ needs α_k, μ_k > ℓ₀ (so δ, ε′ > 0, guaranteed by not-Case-3) and the forcing band (not-Case-4). Cases 4 and 5′ are
  complementary.
- Forcing: a/a_≤ ≥ x^{1−o(1)}, built from primes in (P_k^{1−ε}, 2e^{14S}), has more than k such primes. So 2R_k > P_k^{1−ε}.

**(e) Uniformity.**
- Everything below depends on c only: ε = ξ = (1−c)/8, ν = ξ/4, η = 1/22, A = 10, ℓ₀ = 1/(2c), k₀ = ⌈88/ε⌉,
  δ* = η·2^{−k₀}/(k₀+2), k ≥ 2 + (1−η)/δ*, C(η, ε, k, ν) and x₀.
- The x-dependent items are K (only an upper bound on ω, never a number of variables), X, and the class count (3L)^{2k}. All are
  e^{o(S)} for fixed k.
- Limits are taken in the right order: x → ∞ at fixed c, then c ↑ 1. So k ≈ 2^{O(1/(1−c))} is legitimate.

### 3.3 Sanity
- **`two-cycles/BARRIER.md` (C60)** limits frame-counting arguments that do not use the integrality Δ | mk′ + k² or its congruences. It states that
  it does not limit congruence-based methods. S‴ is congruence-based throughout (mod-d² class of Σ q̄_i), so there is no conflict.
- **Heuristic count.** 2-cycles are conjectured not to exist (Ufnarovski–Åhlander), so the true count is far below x·e^{−S}. An upper
  bound with any c contradicts nothing.
- **The Ψ limit.** e^{−S/(2y)} is the cost of a class, not a lower bound for cycles. The method's own ceiling, 1/(2y) + y/2 ≥ 1, is
  consistent with the claimed c < 1 and explains why it stops at 1.
- **Amicable analogue.** Secondhand, as in C61 (I did not read the paper), Pollack 2026 has a far stronger shape for
  amicable numbers. So c → 1 at the √(log x·log₂x) scale is not implausibly strong.

### 3.4 Minor points (none affects correctness)
1. Lemma K's Σ_{d>D₁} d^{ν−2} ≤ 2D₁^{ν−1} is used with D₁ an integer or a ceiling. That is fine.
2. Lemma 3′'s Cauchy–Schwarz constant 4 could be 2. It is loose but valid.
3. Residual cited inputs, not re-refereed here: [Q] Theorem 1 (VERIFIED in `reviews/kloosterman-cubefree/REVIEW.md`), Weil–Bombieri and Estermann (both secondhand,
   constant-robust), [Ψ], and [W] Lemma 1.1 (Ufnarovski–Åhlander).

### 3.5 Summary of the verified points
VERIFIED. Every joint I attacked holds with positive margins that depend on c only:
- (a) Prop 3.1 divisors are T-smooth, T = D₁E₁·e^{O(log L)}, uniformly over all cycles;
- (b) the note [Q]'s hypotheses hold with margins 14ξS (smoothness) and about S/2 (size);
- (c) the tie at 1 occurs only in the limit;
- (d) coverage is complete;
- (e) all parameters depend on c only.

### 3.6 Agreement with pass 2
Full agreement on Lemma 3, Lemma 3′, [Q] Corollary 4, Theorem S‴. Pass 3 additionally checked that the barrier of C60 excludes only methods not using the divisibility and its congruences, so there is no conflict with congruence-based methods. Pass 3 did not review Lemma E or Theorem T in depth, because Theorem T follows from Theorem S‴; it accepts pass 2 on them.
