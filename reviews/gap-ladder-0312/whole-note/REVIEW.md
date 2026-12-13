# Whole-note referee report on NOTE-3 (Theorems 6 and 7), 2026-12-12

Independent whole-note referee report on the assembled version of `../../../gap-ladder/NOTE-3.md` (Theorems 6 and 7),
written after the six reports on its ingredients (`../lock-referee-a/`, `../lock-referee-b/`, `../c2-referee-a/`,
`../c2-referee-b/`, `../lemma-c-referee-a/`, `../lemma-c-referee-b/`). The repairs it asks for are applied in the note
(Issue 1 in §§0, 1, 6.4, 7.1, 7.2 and in `rungs3.py` Part 3; Issues 2–11 as listed). The report is kept as written,
apart from paths, script names (the referee's scripts are not kept) and a few phrases; line numbers are those of the
version reviewed. "NOTE-2" is `../../../gap-ladder/NOTE-2.md`. **Editor's note on Issue 1.** The cap proposed here,
written c̃(h) = max(h, min(2h, (1 + h)/2)) and glossed "= h for h ≥ 1/2", in fact equals (1 + h)/2 for all
1/3 ≤ h < 1, since (1 + h)/2 > h for h < 1 (checked in Lean, `Nearmiss.capT_pieces`). The note uses the formula as
written, c(h) = min(2h, (1 + h)/2) (which equals c̃), proves it for every 0 < h < 1 with no case split at h = 1/2, and
shows that it is attained (exact rationals at seven values of h in [1/3, 1), `rungs3.out` Part 3), so the gloss would be false for NOTE-2 (6.3)
carried over to h ≥ 1/2. With this cap the pairing bracket has the two pieces (1 − 3x)/16 and (9x − 3)/16; the third
piece (1 + 5x)/16 below belongs to the gloss. (0.1), its equality case and the conclusions on Theorem 6 below are
unchanged.

Referee, 2026-12-12. I read NOTE-2.md (§§1, 3–7) and NOTE-3.md, and re-derived §§2–7 line by line. Only after that did I read
the six earlier reports (C2 Referees A and B, Lemma C Referees A and B, lock Referees A and B).
Labels: PROVED / COMPUTED / HEURISTIC. My scripts (not kept):
- a cycle check (sympy and Fractions; written from the note's text, not from rungs3.py), cited below as "my cycle check §n";
- a probe of the min form and a cap scan (floats; the cap issue, Issue 1).

## Verdict

**ACCEPT WITH FIXES. τ* = (87 − √801)/188 stands.**

- Theorem 6 (RH): PROVED, modulo the inputs it cites from NOTE-2.
- Theorem 7 (0.1), the exponent statement: PROVED as stated.
- One required fix is substantive (Issue 1). Hypothesis (L2), with c(h) = max(h, min(2h, 1 − h)), is **not** satisfied by every tree of NOTE-2's method. NOTE-2's own count (5.1), which keeps the min(K², ·), certifies more than the cap for 1/3 < h < 1/2.
  - The fix is to use the weaker cap c̃(h) = max(h, min(2h, (1 + h)/2)).
  - With c̃, (0.1), its equality case and the 5/16 conclusion all survive (PROVED below).
  - Theorem 6's cycle still violates the repaired (L2).
- Everything else is minor wording or labelling.

## 1. Section 4: Proposition C2, second full re-derivation (PROVED)

Result: I re-derived it line by line and found no gap.

**Lemma 4.2.** In NOTE-2 Lemma 4.1, |u − u′| enters only through |u²/m − u′²/m′| ≤ |u − u′| + Δ, which defines e₂.
- The final constant: 2.1e₁ + 2.1e₂ ≤ 6ε, with room to spare.
- Near pairs: ΔG²/(dU²) + 2ΔG/U² ≤ 3ΔG²/(dU²), since d ≤ G.
- Far pairs: L′ + Δ = 2L + Δ ≤ 3L, since L ≥ Δ.
- Correct.

**Step 1.**
- 𝒞 = N + Σν comes from NOTE-2 Lemma 5.1, which needs β < 2 − 2h; this follows from β + 3h < 2.
- Near pairs: ν = 1 + #gaps (or 0).
- Far pairs: C1 applies, with G/g*(δ) = G(18|δ|/U²)^{1/3} ≤ G(18L_max/U²)^{1/3}.
- The dyadic classes L = 2^kΔ < L_max are O(log U) in number.
- (4.1) is correct, with room (the near pairs carry a factor 2 they don't need).

**Step 2 (gaps to resonances).**
- Consecutive collisions (X, X′), (X + d, X′ + a) satisfy Lemma 4.1/4.2. This gives a ≥ 1, a/d ∈ [1/5, 5], and hence a ∈ [D/5, 10D) for d ∈ [D, 2D).
- The tolerances are monotone in d, so ε(d) ≤ ε at d ≥ D.
- **The G/D preimage count is right.** The number of gaps in [D, 2D) summed over pairs is at most (G/(2D)) times the number of pairs with at least one such gap. Each such pair contributes at least one tuple to E(D; ε), so the count is ≤ (G/(2D))·E(D; ε).
  - No injectivity of gap → tuple is needed, and none is claimed.
- For far pairs:
  - counting every gap in [D, 2D) for dyadic D ≤ min(S_L, G) over-counts the gaps ≤ S(δ) ≤ S_L, which is the safe direction;
  - S(δ) ≤ S_L because |δ| > L.

**Step 3, (4.2).**
- In NOTE-2's Lemma 5.2 and Corollary 5.3, the tolerance enters only through:
  - the Fejér width 6ε (matching ξ = 2log(u′/u) − log(a/d), |ξ| ≤ 6ε);
  - T = π/(6ε);
  - the identity εT ≍ 1 in the RH sum, Σ_R εJR^{2ε₀}(R + U/Δ_par)K ≪ U^{ε₀}(JK + εJ(U/Δ_par)K).
- U^{ε₀} absorbs R^{2ε₀} only if T ≤ U^{O(1)}, i.e. ε ≥ U^{−O(1)}. The bound ε ≥ U^{−3} holds: ε ≥ 3ΔG/U² ≥ U^{β+h−2}.
- ε ≤ 1 follows from β + 2h < 2.
- Large sieve: the spacing of 2log u is ≥ Δ_par/U (Δ_par ≤ U). Clustering does not change it.
- (4.2) is correct.

**Step 4.**
- Near pairs: (G/2D)·[DK + 3ΔG²/(DU²)·D²K·U/Δ_par] = GK/2 + (3/2)ΔG³K/(UΔ_par).
- Far pairs, floor part: (G/2D)·3LG/U²·D²KU/Δ_par = (3/2)LG²DK/(UΔ_par), and at D = S_L it equals (3/2)·180^{1/2}G³(ΔL)^{1/2}K/(UΔ_par).
- The case S_L ≥ G (L ≤ 180Δ) gives a multiple of T3, and the case S_L < 1 is empty.
- The O(log²U) sum is absorbed by U^{ε₀}.
- The statement matches the proof.

**Exponents (5.1).**
- Lemma C term: 2r_c + h + (l − 2)/3 = 2r_c + h − (1 + e)/3, with l = 1 − e.
- T4: r_c + (1 − s) + 3h + β/2 + l/2 − 2.
- Both correct.

## 2. Lemma C and Corollary C1: tightened constants 9 / 180 / 18 (PROVED; they hold)

**Partner map (PROVED).**
- u′²/m′ = y₀ − ϵ and m′ − Φ(m) = ϵm′/y₀, exactly.
- y₀ ≥ U²/G − U ≥ (29/30)U²/G uses |δ| ≤ U and G ≤ U/30.
- Hence |m′ − Φ| ≤ (30/29)ΔG²/U² ≤ η₀ = 5ΔG²/U². The constant 5 is generous (the true constant is about 1).
- Partner uniqueness needs 2η₀ < 1, which follows from η₀G ≤ 1/2.

**Curvature, |δ|/(9U²) ≤ |Φ″| ≤ 9|δ|/U² (PROVED; COMPUTED check in my cycle check §4).**
- Φ″ = 2δu²u′²/(u² − δm)³; sympy confirms it.
- Bounds:
  - u′²/u⁴ ∈ [1/(16U²), 4/U²];
  - |δm|/u² ≤ G/U ≤ 1/30;
  - (31/30)³ = 1.1034 < 9/8 and (30/29)³ = 1.1071 < 9/8.
- So the range is [0.1133, 8.857]·|δ|/U², inside [1/9, 9].
- A corner scan of the box gives [0.1219, 8.856].
- Φ″ has constant sign because δ ≠ 0 and u² − δm > 0.

**Identity (3.2).** It is exact: the sympy residual is 0. The error bound |E| ≤ 2η₀(d₁ + d₂) < η₀G holds, since d₁ + d₂ = m₃ − m₁ < G/2.

**(i) and (ii).**
- (i): d₁d₂ ≤ 4η₀/|Φ″| ≤ 4·5·9·ΔG²/|δ| = **180**ΔG²/|δ|.
- (ii): |integer| ≥ 1 and |E| < η₀G ≤ 1/2 give d₁d₂(d₁ + d₂)|Φ″|/2 ≥ 1/2, so d₁d₂(d₁ + d₂) ≥ **U²/(9|δ|)**.
- C1 needs both gaps > S, hence not collinear, hence 2max³ ≥ U²/(9|δ|), hence g* = (U²/(**18**|δ|))^{1/3}.
- All three constants hold.

**C1 counting (PROVED; COMPUTED).**
- The map from each medium gap to its right neighbour is injective. That gives #medium ≤ #small + #huge + 1 and #huge ≤ G/(2g*), so ν ≤ 2 + 2σ + G/g*.
- An exhaustive check of 319,505 admissible gap sequences found no violation (my cycle check §5).

**§6.3.** At x = (1 + e)/3, (ii) is vacuous: (9/64)·U^{3x+l−2} = 9/64 < 1/2, with exponent exactly 0. Also g* ≥ G/18^{1/3} > G/2. So the cycle uses only (i). Correct.

## 3. The cycle (Theorem 6)

**Limit point (PROVED, exact in sympy; my cycle check §1).**
- The closure 4x − 1 = 2y₀/(2 − y₀) has roots (31 ∓ √801)/8; x* is the smaller one.
- τ(x*, y*) = (87 − √801)/188, and 94τ² − 87τ + 18 = 0.
- s_A − x* − 1/4 = 0.
- 5/16 − τ* = 2.76295·10⁻⁴.
- The β_A interval closed forms are right: (6 − 13x)/2 = 0.807829, 1/2 + x = 0.837257, and 3/2 − 2x = 0.825486 for L_max = V.
- Every slack in the §6.1 table matches my independent values to all printed digits.

**Perturbation §6.2 (PROVED).**
- F′(x) = 4(−x² + 12x − 44)/(x − 6)² < 0, so F is decreasing and F(x* − η) > 0. This makes r_c = r_A − e > x possible.
- At A, C_cl = 2r_c, and A's output 2x/(2 − x) does not depend on r_c.
- Lemma A at B is opened by η₂. B's K² term stays the maximum (slacks 0.108 and 0.0073).
- The argument is sound.

**Rational instance (COMPUTED, exact Fractions, my own constraint list; my cycle check §3).**
- Inputs: x = 843/2500, e = 29/2500, β_A = 41/50, y = 148613/500000, and the four state exponents as printed.
- Every condition holds:
  - closures: +1.0948·10⁻⁵ and +1.0985·10⁻⁵ (r); +1.094·10⁻⁶ and +1.996·10⁻⁶ (s);
  - Lemma A at B: +2.2·10⁻⁵.
- τ = 1039284241/3328500000, which is τ* + 1.4312·10⁻⁵ and 5/16 − 2.620·10⁻⁴.
- (3.1) needs U ≥ 10^{5.94}.
- Seed: (7/5)s_A − 4/5 = 0.022185 and 1 − s_A − r_A = 0.063628.

**Seed h₀ = 0.6 (PROVED).**
- The NOTE-2 §7 cell count with V₁ = u₀^{7/5} gives ≫ V₁^{1−s_A} cells.
- One parent needs no Lemma A.
- The first step A has Lemma A margin 0.0235.
- The seed step is inside Theorem 7's cap at h = 3/5 (r_A = 0.349 ≤ 3/7).

**Phase.** τ in (6.1) is the ratio along generations before A. The ratio before B is 0.3224 (COMPUTED). Only one subsequence is needed, so this is fine. The note says "along the generations before A", which is correct.

## 4. Theorem 7

**(0.1), as stated with c(h) (PROVED).**
- Pair bracket = x + (2 − x)y − T(3 − x).
- If y > 1/2: the bracket is (1 + 13x)/16.
- If y ≤ 1/2: the bracket is ≥ (1 + 13x − 8c(x))/16, which gives (1 − 3x)/16, (21x − 7)/16 and (1 + 5x)/16 on the three ranges.
- Equality holds only at x = 1/3, y = 3/10.
- Pairing from the end and the odd leftover step 0 are correct.
- **The case x ≥ 1/2 is right.**

**§7.3, O(1) per pair (PROVED).**
- (h_j − T)L_j + (h_{j+1} − T)L_{j+1} = L_j·bracket + (h_{j+1} − T)θ_j, with |θ_j| ≤ log 8.
- The log 2 and log 3 losses per step give Cn.
- The min(τ₀, T) step: (T − τ₀)(log S_n − log S₀) ≥ 0.
- log S_n ≥ log S₀ + nL₀, because L_j is nondecreasing.
- The single-seed requirement is stated and is needed (density > 3/8 example).

**Issue 1 (MAJOR, required): (L2) is not a property of every NOTE-2 tree.**

§7.1 says the collision bounds of NOTE-2 are Corollary 5.3 and the trivial bound. That misses one: NOTE-2 (5.1) is

  𝒞 ≤ N + K² + Σ_L 2L·min(K², Σ_{J≤G/L} E(J)),

and NOTE-2 (6.3) keeps the min(2r, Ē(λ)). Theorem 5 uses it, and NOTE-2 §6 states it under RH with E_RH.

With the floor e(λ) ≥ max(1, β) + h − 2 (β < 1), E(λ) ≥ h + 2λ + r − s, so for every λ ∈ [0, h]:

  C ≥ (h − λ) + min(2r, h + 2λ + r − s).

The best choice is λ_c = (r + s − h)/2. When 0 ≤ λ_c ≤ h it gives

  r′ ≤ (h + r + s)/(2(2 − h)) ≤ (1 + h)/(2(2 − h)),   using r + s ≤ 1 (packing of the input generation).

For h > 1/3 this exceeds (1 − h)/(2 − h).

- Concrete case (COMPUTED, my probe): r = 0.4, s = 0.6, h = 0.4, β = 0.3 under RH.
  - Lemma A slack is 0.2 and s − h = 0.2.
  - The min form certifies r′ = 0.4375, while NOTE-3's cap is c(0.4)/1.6 = 0.375.
- Scan over (r, s, β) (COMPUTED, my cap scan): the sup of r′ under the min form equals c̃(h)/(2 − h), up to grid error of about 10⁻⁴, at h ∈ {0.34, 0.36, 0.40, 0.45, 0.49}. Here

  c̃(h) := max(h, min(2h, (1 + h)/2))   (= 2h for h ≤ 1/3, (1 + h)/2 for 1/3 ≤ h ≤ 1/2, h for h ≥ 1/2).

- Proof that c̃ suffices (PROVED). Use the case split above, plus C ≥ 2r, packing for β ≥ 1, and the trivial bound:
  - if λ_c > h: λ = h gives C ≥ r + (1 − s) + 3h − 1, and the old argument gives (1 − h)/(2 − h);
  - if λ_c < 0: λ = 0 gives C ≥ 2r + h, so r′ ≤ h/(2 − h);
  - in the middle case: (h + r + s)/2 ≤ min(2h, (1 + h)/2), since λ_c ≤ h means r + s ≤ 3h.
  - The unconditional (6.3) bounds have E ≥ E_spac, so they obey the same cap. Their Lemma 3.3 condition r > (3 − 5h)/2 implies (L1).
- **The lock survives (PROVED).** With c̃, the y ≤ 1/2 bracket is ≥ (1 + 13x − 8c̃(x))/16:
  - (1 − 3x)/16 for x ≤ 1/3;
  - **(9x − 3)/16** for 1/3 ≤ x ≤ 1/2;
  - (1 + 5x)/16 for x ≥ 1/2.
  - All are ≥ 0, with equality only at x = 1/3, where c̃ = 2/3, r′ = 2/5 and y = 3/10. An exact scan in steps of 1/2400 gives min 0 at x = 1/3 only (my cap scan).
  - So (0.1), the equality case and "no NOTE-2 schedule gets below 5/16" are all unchanged.
- **Theorem 6 is unaffected.** Step A's r_B = 0.40557 exceeds c̃(x)/(2 − x) = 3343/8314 = 0.402093 by 3.48·10⁻³. The cycle is still outside the repaired class, as it must be.

**Required edits for Issue 1:**
- Line 31: replace c(h) by c̃(h).
- §7.1:
  - list (5.1) with the min / (6.3) among NOTE-2's collision bounds;
  - add the λ_c argument;
  - change "So every step obeys r′ ≤ max(h, min(2h, 1 − h))/(2 − h)".
- §7.2: the middle piece becomes (9x − 3)/16 "where c̃(x) = (1 + x)/2".
- §6.4: the cap becomes 0.402093 and the excess 3.48·10⁻³. The explanation sentence should now cite (1 + x)/2.
- §1 lines 62–64: "That term caps a step at r′ ≤ (1 − h)/(2 − h)" holds only for the Corollary 5.3 form. Say so, or say "(1 − h)/(2 − h), or (1 + h)/(2(2 − h)) with the min of NOTE-2 (5.1)".
- rungs3.py Part 3: update the pieces, the scan and the §6.4 caps.

## 5. Numbered issues

| # | Severity | Location | Issue | Fix | Required? |
|---|---|---|---|---|---|
| 1 | MAJOR | §0 l.31, l.37–42; §1 l.62–64; §7.1 l.374–389; §7.2 l.407; §6.4; rungs3.py Part 3 | (L2) with c(h) fails for NOTE-2 trees that use the min(K², ·) of NOTE-2 (5.1) / (6.3) when 1/3 < h < 1/2 | Use c̃(h) = max(h, min(2h, (1 + h)/2)); middle bracket (9x − 3)/16; see §4 | **Required** |
| 2 | MINOR | §7.2 l.411 | (L1) is non-strict, so at r₀ = 0 it gives h₀ ≥ 1/2, not "> 1/2". The conclusion is unchanged (h₀ − 5/16 > 0) | Write "forces h₀ ≥ 1/2", or make (L1) strict | Required (wording) |
| 3 | MINOR | Prop. C2 statement l.158 and l.163 | The hypothesis Δ ≤ L_max ≤ U forces β ≤ 1, so "For β ≥ 1 there are no far pairs and the bound is Corollary 5.3" is only meaningful at β = 1 | Say "At β = 1 …", or allow Δ > U with no far pairs | Required (wording) |
| 4 | MINOR | §5, l.215–216 | "The children of the cluster fill the whole range [V²/G, 9V²/G]" overstates. Children of a cluster at u ≈ u_c lie in [u_c²/G, 2u_c²/G](1 + O(V^{−e})), a range of length ≍ V^{2−h} | Say "lie in a range of length ≍ V′, so the next generation is not clustered" | Required (wording) |
| 5 | MINOR | Status lines 3–8 | The pointer to reviews/gap-ladder-0312/ has no reports behind it yet, and "has not yet been reviewed as a whole" is now stale | Update after the fixes | Required |
| 6 | MINOR | §9 "Not proved here … the remarks of §6.2 and §8" | The LP remark sits at the end of §6.5, not §6.2 | Fix the cross-reference | Required (wording) |
| 7 | MINOR | §8.2 l.451 | In NOTE-2's (h₁, h₂) convention, the windows (1 − 1/√2, 2(√2 − 1)²) give τ = 0.3245826. The value 0.3118075 belongs to the order (2(√2 − 1)², 1 − 1/√2), i.e. the other phase (COMPUTED). Period 4: 19/61 is the phase starting at 1/3; the other phases give 33/103, 54/173 and 24/73 | State the order/phase | Required (wording) |
| 8 | OPTIONAL | §6.2 rational table | A's diagonal margin r_c − x = 2.97·10⁻⁴ is the smallest non-closure margin at A, and it is not listed | Add a row | Optional |
| 9 | OPTIONAL | §3 | ϵ is used for the collision offset, for the errors ϵ_i, and ε for the G(τ) epsilon and the C2 tolerance | Rename ϵ_i to ρ_i | Optional |
| 10 | OPTIONAL | §3, η₀ | The proof gives (30/29)ΔG²/U²; 5 is generous. Fine, but a sentence would forestall a reader's doubt | Optional | Optional |
| 11 | OPTIONAL | Remark at end of §6.5 | The LP search did not include the NOTE-2 min-form step (Issue 1). This is harmless: at x > 1/3, c̃(x) = (1 + x)/2 < 2x, so the clustered step dominates; at y < 1/3 both caps are 2y | One clause | Optional |

## 6. Whole-note checks

- Statements match proofs: yes, apart from Issue 1 (the class claim) and Issue 3.
- Every hypothesis used is stated: yes. β + 3h < 2, G ≤ U/30 and 5ΔG³/U² ≤ 1/2 are explicit; integrality of X, X′ is explicit; Δ_par ≤ U and Δ ≤ L_max are explicit.
- Notation agrees with NOTE-2: s is spacing, d and a are gap lengths, and (r, s), (1.1), (1.2), (6.1) all match.
- Remarks:
  - §8.1 (0.4219127) and §8.2 (floor-free) are labelled "not claims" and hedged.
  - The §8.1 arithmetic re-checks: a = 2917/13789, b = 1418/13789, ρ = 12371/19623, the quadratic 19623h² − 46498h + 16125, and the root 0.421912697 (COMPUTED).
  - The conditional-moment sentence in §8.2 is phrased as "would need … not known to follow from RH". That is acceptable.
- Wording: no novelty claim and no claim of a solution. "Proposed claims" is fine.
- Earlier reports' fixes:
  - all applied: integrality, explicit U₀, the L_max form of C2, 3L tolerance, cap max(h, ·) with x ≥ 1/2, the L_j bookkeeping, min(τ₀, T), the one-seed hypothesis, 0 < h_j < 1, the exclusions list, grid-value labelling, the β_A range;
  - none of them caught Issue 1. Lock Referee A §1.4 checked only the Corollary 5.3 form of the floor.

## 7. τ*

τ* = (87 − √801)/188 stands. Theorem 6 is PROVED under RH, modulo NOTE-2's refereed inputs. Issue 1 touches only Theorem 7's cap and its class sentence: the fix leaves (0.1) and 5/16 intact, and leaves the cycle outside the class.
