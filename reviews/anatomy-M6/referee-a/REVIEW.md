# Referee report M6 (referee A): C115, C116, C117, C118

Reviews claims C115, C116, C117, C118 of section M (statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../anatomy/NOTE-4.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Scope: NOTE-4 §6.1–§7. Rows C115–C118 in the CLAIMS rows. review-items list items A27, A28, A29, B.2 and B.3.
Date: 2026-12-13. I read no other referee's report.

## Summary

| Claim | Verdict | Most important point |
|---|---|---|
| C115 (\|Q\| = 2 floor 114,916,200) | **ACCEPT** (one cosmetic fix) | Reduction and enclosure both check. I reproduced the run and confirmed π(P₀ − 1) independently. |
| C116 (\|Q\| = 4 floors) | **ACCEPT WITH FIXES** | The searches are sound and I reproduced all of them. But (a) the high-band step "M ≤ B₁₃₈·3⁹·2²¹⁰" has no written proof anywhere, (b) "two implementations per band" is false for the height tree and the shape thresholds, and (c) the row has to be split so that the part that depends on the unshipped floor is visibly conditional (B.3). |
| C117 (49,961 minimal supports) | **ACCEPT** (docstring fix) | I enumerated the sets independently and got the same count, the same largest prime and the same gate results. |
| C118 (null laws) | **ACCEPT WITH FIXES** (minor) | Both proofs are correct. The hypothesis is vacuous at ℓ = 3, and one step in the mod-3 argument is elided. |

## Computations I ran

All runs used nice -n 15 and one process at a time. Total CPU time was about 5 minutes. Scratch files (my independent scripts and the outputs hi.out, ver.out, cc.out, q2.out, cert.out) were kept in scratch folders and are not shipped.

1. `gp -q toolkit/q2_floor.gp` (18 s). The output matches the shipped `q2_floor.out` exactly: isprime(P₀) = 1, n = 114,916,198,
   H(n) < 10/3 − 3.84·10⁻¹⁰ and H(n+1) > 10/3 + 4.02·10⁻¹¹. As an independent check, PARI's `primepi(2358926350)` = 114,916,198
   and `nextprime(2358926350)` = 2358926351.
2. `q4_certificate.py` (31 s). The output is byte-identical to `q4_certificate.out`. The low band has 4,260 nodes, 785 CRT
   tests and 0 unresolved branches. The height tree has 15,189,602 nodes, 4,497,146 CRT tests and 0 unresolved branches.
3. I compiled `high144.c` and `verify144.c` myself (clang -O3) and ran all 4 parts of each:
   - high144: 12,089,080,891 leaves and 0 CHECK lines. Every per-part count matches `high144.out`.
   - verify144: 2 flags and 1 plant recovered. These match `verify144.out`.
   - I piped verify144's output into `q4_crosscheck.py`. Its omission-set counts are 1/47/478/548, the minimum is 425 digits,
     both flags have an exact deficit of at least 2⁻¹⁰⁴, and its assertion (flags, plants, parts) = (2, 1, 4) holds.
4. `q4_no3.gp` gives [13748, 148931], which matches the shipped output.
5. Independent threshold script (`thresh.py`, exact fractions). Thresholds with the primes of g removed:
   - W = {3,5,7}: k ≥ 138
   - (3,5,11): 208
   - (3,7,11): 409
   - (3,7,13) with nothing removed: 482
   - (3,5,13) with nothing removed: 227

   These values do not change when the slack 1/z is raised from 10⁻⁴⁰ to 10⁻²⁰ or 10⁻¹⁰. The no-3 threshold stays 13,748 at
   slack 10⁻¹⁰. The same script checked the high-band constants: H₁₄₀ − 105/71 = 0.002619, 105/71 − H₁₃₇ = 0.0010228 (> 3/3000),
   and log₁₀(B₁₃₈·3⁹·2²¹⁰) = 402.
6. Independent enumerator for C117 (`indep59.py`). It differs from `minimal59.py` in three ways: exact integer ceiling bounds at
   scale 10⁴⁰ instead of a floating prune, an exactly computed cut-off 1/(2 − H₅₈) = 793.68, and its own gate code. Results:
   49,961 sets, largest prime 787, 12,493 pass mod 8, 0 pass Legendre, 0 pass the square gate. `minimal59.py --selftest` also
   passes.
7. `exact_checks.py` functions `deletion_law()` and `forced_returns()`. Output is identical to `exact_checks.out` [7].

---

## C115: |Q| = 2. **ACCEPT**

**Certified statement.** Let (P, Q) be a prime solution with 2 ∈ P and |Q| = 2. Then |P ∪ Q| ≥ 114,916,200. This uses C3
(|P ∪ Q| ≥ 60, Bonfioli, Lean).

**Check of the reduction (A27).**
- B = N′ = q + z = M, so z > M/2.
- k = |P| ≥ 58 by C3, so M ≥ 2·3·…·271 > 10¹⁰⁰ and z > 10⁴⁰.
- Since q ≥ 3 (2 ∈ P), t = 1/q + 1/z ≤ 1/3 + 10⁻⁴⁰ < 1.
- Σ_P = 1/t by the frame. The k + 1 distinct primes of P ∪ {q} have sum 1/t + t − 1/z.
- t + 1/t is decreasing on (0, 1), so that sum is at least 10/3 − 8·10⁻⁴⁰ − 10⁻⁴⁰ > 10/3 − 10⁻³⁹.
- Hence H(k + 1) > H(n) and k + 1 ≥ n + 1, so |P ∪ Q| = k + 2 ≥ n + 2.

The enclosure L(n) ≤ S·H(n) < L(n) + n is correct. The final test `3*up < 10*S - 3*S/10^39` is exactly H(n) < 10/3 − 10⁻³⁹.

**Fix (cosmetic).** The script header says "a few minutes", but it ran in 18 s and NOTE §10 says "about 20 s". Make them agree.
The H(n+1) > 10/3 half only shows the crossing is sharp and is not used by the floor. The row may say so, or leave it.

## C116: |Q| = 4. **ACCEPT WITH FIXES**

### What I verified

**Reduction (A28).**
- With W = Q∖{z}, f = ∏W and g = f′: N = fz and M = B = gz + f, so fM = gM′ + f².
- gcd(M, f) = 1 by disjointness. gcd(M, g) | gcd(f, g) = 1.
- For p | M: pM′ = M + p²(M/p)′, so multiplying by p gives −gM ≡ f²p (mod p²). That is the congruence the scripts encode:
  `c = -11025·71⁻¹·p mod p²`, and the CRT assert `(71C + 11025p) ≡ 0 mod p²`.
- M = ∏P, so M ≥ (C mod F²) is a valid pruning rule.

**Forced triple and shapes.** The `threshold()` routine uses Σ_P = 1/t with P avoiding W and the primes of g. That is valid.
The t + 1/t form with H(k + 3) is also valid, since t < 1. The worst cases are:

| Claim | Worst W | Threshold | Other W |
|---|---|---|---|
| k ≤ 195 forces W = {3,5,7} (mass alone) | (3,5,11) | 196 | all others larger: (3,5,13) gives 227; W ∌ 5 gives ≥ 389; W ∌ 3 gives ≥ 13,748 |
| k ≤ 207 forces W = {3,5,7} | (3,5,11), with g = 103 removed | 208 | as above |
| k ≤ 408 forces Q ⊃ {3,5} | (3,7,11), with g = 131 removed | 409 | (3,7,13) and below: asserted ≥ 409 (I get 482) |
| k ≤ 13,747 forces 3 ∈ Q | (5,7,11), the largest t without 3 | 13,748 (`q4_no3.gp`) | — |

**Low band (k = 140, M ≤ 10⁴¹⁰).** The prefix tree is sound:
- `top` is the largest prefix whose minimal product with the omitted primes removed is ≤ X. P then has at most top − j
  elements, so H[top] − miss bounds Σ_P from above, using ceiling weights.
- If top < i, the forced factor F already exceeds X, so the branch is empty.
- The mass cut Σ_P < 105/71 − 1/(71S) is valid when 71z ≥ 11025·S.

The omission-set proof in `q4_crosscheck.py` is a genuinely different method:
- With 4 or more of the first 98 eligible primes missing, the sum is below 105/71 − 10⁻⁴⁰.
- M/F ≡ −f²(g·Σ F/p)⁻¹ (mod F), and the value is nonzero because 3, 5, 7 ∤ F. So M ≥ val·F, which exceeds 10⁴¹⁰.

**High band.**
- `high144.c` uses floor weights at 2⁻¹⁰⁴. The prune slack of 1000 exceeds the needed 140. The `r < 0` skip is exact because
  target + 1 > S·105/71. The leaf window |r − S/x| ≤ 139 < 141 is correct. The search for the minimal x is exact in 128-bit
  integers, which do not overflow because x < 2³⁹ when r > 2⁶⁵.
- p₁₃₈ < 3000 is justified by line 49 (H₁₃₇ + 2/3000 < 105/71 with the rounding slack).
- The last element x ranges over all integers above p₁₃₈, not only primes, so the search proves a stronger statement.
- `verify144.c` uses ceiling weights at 2⁻⁶²: tolerance [t − u − 2, t − u + 140], a correct overshoot prune at plant + 142, no
  64-bit overflow, and a different split level. The plant is pruned against the goal, which is weaker than the plant itself,
  so that is sound.
- The exact post-check in `q4_crosscheck.py` is correct: it takes the least x with 1/x < r and requires r − 1/x ≥ 2⁻¹⁰⁴.
- The two programs share their design but differ in rounding direction, scale and code. I accept them as two implementations.

**Height.**
- If z ≤ 10³⁶⁰, then M ≤ 71·10³⁶⁰ + 105 < B₁₄₈, so k ≤ 147. The tree covers 140 ≤ k ≤ 147. It needs k ≥ 140 only for the mass
  slack (M ≥ B₁₄₀ > 11025·10⁴⁰).
- For 148 ≤ k ≤ 195: z > 10³⁶⁰ follows from M ≥ B₁₄₈.
- For 196 ≤ k ≤ 399: q₃ < 1000 by H(402) + 10⁻⁴⁰ < t + 1/t, so M < 4·10⁹·z.
- For k ≥ 400: M < 4z³.
- All of these comparisons are asserted in the script, and the assertions pass.

**Parity remark.** C82 items 4 and 5 give T(Q) = 15 + z ≡ 2(−1)^{a′} (mod 8) and |P′| = k − 1 ≡ a′ (mod 2). So z ≡ 7 (mod 8)
for k even and z ≡ 3 (mod 8) for k odd. Correct.

### Gaps and fixes

1. **The final step of the high band is unproved in the text (substantive, easy to fix).** NOTE §6.2 says "Then
   p₁₄₀ ≤ 2¹⁰⁵ and M ≤ B₁₃₈·3⁹·2²¹⁰". The script only asserts the ingredients: `H[140] − 105/71 + 1/S < 27/10000` and
   `H[137] + 3/3000 < 105/71 − 1/S`. No argument connects them. I reconstructed one that works:
   - Σ_P > 105/71 − 11025/(71²z) and z > 10⁴⁰⁸. If the first 139 primes of P have deficit r ≥ 2⁻¹⁰⁴, then
     1/p₁₄₀ > r − ε, so p₁₄₀ < 2¹⁰⁵. Also p₁₃₉ < p₁₄₀.
   - If p₁₃₈ ≥ 3000, then Σ_P ≤ H₁₃₇ + 3/3000 < 105/71 − 10⁻⁴⁰, a contradiction. So p₁₃₈ < 3000.
   - Write e_i for the i-th eligible prime and x_i = p_i/e_i ≥ 1. Then Σ_{i≤140}(1/e_i − 1/p_i) ≤ H₁₄₀ − Σ_P < 0.0027.
     For i ≤ 138, 1/e_i − 1/p_i = (x_i − 1)/p_i ≥ (x_i − 1)/3000. So Σ_{i≤138}(x_i − 1) < 8.1, and
     ∏_{i≤138} x_i ≤ e^{8.1} < 3⁹.
   - Therefore M ≤ B₁₃₈·3⁹·2²¹⁰ < 10⁴⁰³.

   **Fix:** put this paragraph into NOTE §6.2. Define B_m there as the product of the first m eligible primes. B_w and B are
   already used with other meanings in §1 and §2.5, so the current notation clashes. Note that the margin in
   105/71 − H₁₃₇ > 3/3000 is only 2.3·10⁻⁵. It holds exactly, but say that it is tight.
2. **"Two implementations per band" overstates the evidence.** The low band and the high band each have two implementations.
   The height tree (15.2 M nodes) has one, the second `run(...)` call in `q4_certificate.py`. The shape thresholds 208 and
   409 are also computed only there; my `thresh.py` is the only second computation. **Fix:** say "two implementations for the
   low and high bands; one for the height bound and the shape thresholds". Better, ship a second height check. The omission-set
   method of `q4_crosscheck.py` with X = 71·10³⁶⁰ + 105 and k ≤ 147 is the natural candidate.
3. **The slack 1/z ≤ 10⁻⁴⁰ for k < 140.** The shape claims are stated "without that assumption". The scripts justify z > 10⁴⁰
   only for k ≥ 140 (comment in `mass()`). For k < 140, use C3 (k ≥ 56), which gives z ≥ (M/2)^{1/4} > 10²⁴. I checked that
   every threshold is unchanged at slack 10⁻¹⁰. `q4_no3.gp` uses slack 10⁻²⁵, which is likewise unchanged at 10⁻¹⁰. **Fix:**
   add one sentence citing C3 and the robustness of the thresholds.
4. **Cosmetic.** The assert `B[140] > 11025·S` should be `B[140] − 105 ≥ 11025·S`, since the needed condition is 71z ≥ 11025·S.
   It is true by about 300 orders of magnitude, so nothing changes.

### B.3: how the row must be stated while the earlier floor stays unshipped

The shipped material proves the following, with no use of the earlier floor:

> **C116 (certified).** Let (P, Q) be a prime solution with 2 ∈ P, |Q| = 4, k = |P|. Then
> (i) k ≥ 138 (mass, with Q ⊃ {3, 5, 7} forced), so |P ∪ Q| ≥ 142;
> (ii) k ≠ 140;
> (iii) if k ≥ 140 then max Q > 10³⁶⁰;
> (iv) k ≤ 207 ⇒ Q ⊃ {3, 5, 7}; k ≤ 408 ⇒ Q ⊃ {3, 5}; k ≤ 13,747 ⇒ 3 ∈ Q.

Point (i) is my addition. It follows from the shipped `threshold((3,5,7))` = 138, which the certificate prints as
"3 5 7 128 138".

The statements "|P ∪ Q| ≥ 145" and "max Q > 10³⁶⁰ for every such solution" must appear **only as a separately labelled
corollary**, for example:

> *Conditional corollary.* If the earlier computer-assisted floor k ≥ 140 holds (not in this repository, one referee pass;
> cite where it lives), then k ≥ 141, |P ∪ Q| ≥ 145, and max Q > 10³⁶⁰ always.

Rules for this corollary:
- Its status must carry the dependency, for example "CONDITIONAL on an unshipped computation".
- It must not appear as an unconditional floor in any summary table, README line or abstract.
- The current wording "if k ≥ 140 then k ≥ 141 (so |P ∪ Q| ≥ 145)" is logically fine, but it invites a reader to quote 145
  unconditionally. Rewrite it as (ii) and (iii) above plus the corollary.

To remove the condition, ship the earlier search and its review. Alternatively, close k ∈ {138, 139} with the shipped tools:
- The low band is `run(10**410, 139)`, which takes seconds.
- The high band needs 137- and 138-element analogues of `high144.c`.

## C117: minimal supports at 59. **ACCEPT**

**Certified statement.** Exactly 49,961 sets of 59 primes have reciprocal sum ≥ 2. Their largest prime is at most 787, and
787 occurs. By the number of primes missing from the first 59, they split 1, 701, 11,902, 27,071, 9,915, 371. 12,493 pass the
mod-8 gate, 0 pass the Legendre gate and 0 pass the square gate.

**Necessity of the gates.**
- Mod 8: if T is even, then T′ = M² + N² with M = 2·odd, so T′ ≡ 4 + 1 = 5 (mod 8). If T is odd, T′ ≡ 2 (mod 8).
- Legendre: for p | M, T′ ≡ T/p (mod p) and T′ ≡ N² (mod p), so T/p is a nonzero square mod p.
- Square gate: §2.1.
- AM–GM gives Σ ≥ 2.

So the computation is a proof that no solution has exactly 59 primes. The exact cut-off is 1/(2 − H₅₈) = 793.68. The script
lists primes below 800, which is enough.

**Fix.** The `minimal59.py` docstring says "none passes any gate", but 12,493 pass the mod-8 gate. Change it to "none passes
the Legendre or square gate", as NOTE §6.3 and the row already say.

## C118: exact null laws. **ACCEPT WITH FIXES (minor)**

**Certified statement.** (i) and (ii) exactly as in the row, with the following notes.

**(i) Deletion walk (A29).**
- The transition operator is K = (J − I)/(ℓ − 1). Here J is the all-ones operator: Jf = (Σf)·1.
- K fixes constants and acts as −1/(ℓ − 1) on mean-zero functions.
- Σ_s χ(s² − 4) = −1, because the discriminant 16 ≢ 0 and χ(0) = 0.
- Hence E = −1/ℓ + (−1/(ℓ − 1))^k (g(s₀) + 1/ℓ). With g(s₀) = 1 this is the stated formula. At k = 1 it is −2/(ℓ − 1).

Fixes:
- (a) At ℓ = 3 no s₀ satisfies χ(s₀² − 4) = 1, because s² − 1 is never a nonzero square mod 3. Either say ℓ ≥ 5 or note
  that the hypothesis is vacuous at ℓ = 3.
- (b) State the convention χ(0) = 0. It is needed for the mean −1/ℓ.
- (c) The x_k are independent. This is implicit in "uniform"; say it.

**(ii) Forced returns.**
- The parity half is correct: each N/q is odd.
- In the mod-3 half, N′ ≡ e₂e₃ + e₁e₃ + e₁e₂ with e_i = ±1. A sum of three ±1 vanishes mod 3 iff the three products are
  equal. The products are equal iff e₁ = e₂ = e₃. NOTE §7 compresses the second "iff" into "they agree", which refers to the
  products; spell it out.
- The criterion also holds with repeated q_i, by the product rule, so squarefreeness is not needed in (ii)'s second half.
- Counts: there are 44 primes in [5, 200), C(44, 3) = 13,244 and 3,101 triples return. Both reproduced.

**Label.** Item 7 of §7 ("local gain cap ≈ …") is not part of C118 and is not claimed. It is fine as it stands.
