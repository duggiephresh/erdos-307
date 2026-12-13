# Referee report M6 (referee b): C115, C116, C117, C118

Reviews claims C115, C116, C117, C118 of section M (statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../anatomy/NOTE-4.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Scope: NOTE-4 §6.1–§7, rows C115–C118 of the CLAIMS rows, items A27–A29, B.2, B.3 of
the review-items list. I read every shipped script in the packet line by line against the proof and re-ran all of them,
from copies in a scratch folder. I also wrote and ran an independent script (standard library only) for the parts
that the shipped code does not cover. I did not read any other referee's report.

## Summary

| Claim | Verdict | Most serious issue |
|---|---|---|
| C115 | ACCEPT (cosmetic fixes) | none; the one-line inequality 1/t + t ≥ 10/3 − 8ε should be written out |
| C116 | ACCEPT WITH FIXES | the factor 3⁹ in the high band (M ≤ B₁₃₈·3⁹·2²¹⁰) is used but not justified anywhere; it is true (the real factor is ≤ 47, proof below). The 196 ≤ k ≤ 207 shape case relies on a bound the shipped code does not compute. "Two implementations per band" overstates the height band. The row should also be split into an unconditional part and a conditional part (B.3). |
| C117 | ACCEPT | none |
| C118 | ACCEPT WITH FIXES (wording) | "x_k uniform" must say independent; the N < 10⁵ count is for 3 ≤ N < 10⁵ |

## What I ran (all reproduced exactly)

| Script | Result | Time |
|---|---|---|
| `toolkit/q2_floor.gp` | isprime(2,358,926,351) = 1, n = 114,916,198, H(n) < 10/3 − 3.8369·10⁻¹⁰, H(n+1) > 10/3 + 4.0235·10⁻¹¹, FLOOR 114,916,200 | 20 s |
| `toolkit/minimal59.py` and `--selftest` | 49,961; largest prime 787; holes {0:1, 1:701, 2:11902, 3:27071, 4:9915, 5:371}; mod-8 12,493, Legendre 0, square 0; selftest OK | < 1 s |
| `small-side/q4_certificate.py` | identical to the shipped `.out`: low tree 4,260 nodes / 785 CRT / 0 unresolved; height tree 15,189,602 nodes / 4,497,146 CRT / 0 unresolved; all asserts pass | 30 s |
| `small-side/q4_crosscheck.py` | 1 + 47 + 478 + 548 omission sets, minimum 425 digits | < 1 s |
| `high144` (clang -O3, 4 parts) | 0 checks in each part; leaves sum 2,960,909,079 + 3,037,499,496 + 3,126,588,752 + 2,964,083,564 = 12,089,080,891 | 27 s CPU |
| `high144 … plant` (planted target) | the planted 139-set (first 138 eligible, x = 853) is reported | seconds |
| `verify144` (4 parts), piped into `q4_crosscheck.py` | 2 flags (x = 204,715,986 and 124,007,183) plus the plant recovered; both flags have exact gap > 2⁻¹⁰⁴ (6.7·10⁻¹⁸ and 9.7·10⁻¹⁸); (flags, plants, parts) = (2, 1, 4) | 9 s CPU |
| `small-side/q4_no3.gp` | [13748, 148931] | **does not exit**; see C116 fix 6 |
| `exact_checks.py` [7] | logic re-implemented independently (below) | — |
| own `indep.py` | see the individual claims | 7 s |

Total CPU used was about 3 minutes.

---

## C115: floor for |Q| = 2. ACCEPT (cosmetic fixes)

**Certified statement.** If P, Q are disjoint finite sets of primes with (Σ_P 1/p)(Σ_Q 1/q) = 1, 2 ∈ P and |Q| = 2, then
|P ∪ Q| ≥ 114,916,200. This rests on C2 (the frame) and C3 (LEAN) as cited, and on the computed enclosure.

**Proof check (A27).**
- Frame: B = N·Σ_Q 1/q = q + z and B = M, so M = q + z. Since z > q, z > M/2. ✓
- 2 ∈ P gives 2 ∉ Q, so q ≥ 3. ✓
- C3 gives |P ∪ Q| ≥ 60, so |P| ≥ 58 and M ≥ 271# (111 digits, checked), so z > 10⁴⁰ easily. ✓
- t = 1/q + 1/z ≤ 1/3 + ε with ε = 10⁻⁴⁰, and Σ_P = 1/t. The sum over P ∪ {q} is 1/t + t − 1/z. These are k + 1 distinct primes, because q ∉ P (P and Q are disjoint). ✓
- t < 1 and t ↦ t + 1/t is decreasing on (0, 1), so 1/t + t ≥ (1/3 + ε) + 3/(1 + 3ε) ≥ 10/3 − 8ε. Subtracting 1/z < ε gives at least 10/3 − 9ε > 10/3 − 10⁻³⁹. ✓
- Enclosure: L = Σ ⌊S/p⌋ satisfies L ≤ S·H(n) < L + n. The script checks 3(L + n) < 10S − 3S·10⁻³⁹, which is exact rational arithmetic in gp. So H(k + 1) > H(n), hence k + 1 ≥ n + 1 and |P ∪ Q| = k + 2 ≥ n + 2. ✓
- Plausibility: Σ_{p≤x} 1/p ≈ ln ln x + 0.2615 crosses 10/3 near 2.36·10⁹, and π(2.36·10⁹) ≈ 1.149·10⁸. Both agree with the script.

**Fixes (cosmetic).**
1. Write out the step 1/t + t ≥ 10/3 − 8ε. The current "so" hides it.
2. Say where 2 ∈ P is used: only to get q ≥ 3.
3. The header of `q2_floor.gp` says "a few minutes"; it runs in about 20 s. Harmless.

---

## C116: floors for |Q| = 4. ACCEPT WITH FIXES

### Reduction (A28): correct

- N = fz, B = gz + f, and the frame gives M = gz + f and M′ = A = N = fz. So gM′ = f(M − f), that is fM − gM′ = f². ✓
- gcd(M, f) = gcd(gz, f) = 1, because g = f′ is prime to the squarefree f and z ∉ W. gcd(M, g) = gcd(f, g) = 1. ✓
- Pinning: for p | M, M′ = M/p + pX. Multiplying fM − gM′ = f² by p gives fMp − gM − gp²X = f²p, so gM ≡ −f²p (mod p²). g is a unit mod p, so M is fixed mod p², and by CRT mod F² for F | M. ✓ This is exactly what the CRT in `q4_certificate.py` and the `val` in `q4_crosscheck.py` compute. In the crosscheck, M = C·m with m ≡ val (mod C) and 0 < val < C gives m ≥ val, hence M ≥ C·val. ✓
- With W = {3, 5, 7}: Σ_P = 105z/(71z + 105) = 105/71 − 11025/(71M). ✓
- Mass forcing for k ≤ 195. P ∪ W consists of k + 3 distinct primes with sum 1/t + t − 1/z, where t = Σ_Q < 1. Every triple W ≠ (3, 5, 7) has Σ_W ≤ Σ(3, 5, 11). The generic threshold for (3, 5, 11) is k ≥ 196. ✓ (I reproduced 196 independently.)

### Low band (M ≤ 10⁴¹⁰, k = 140): correct, two genuinely different proofs

**Omission sets** (`q4_crosscheck.py`).
- If 4 of the first 98 eligible primes were missing, Σ_P < 105/71 − 10⁻⁴⁰. The best case drops ps[94..97] and takes ps[98:144].
- Σ_P ≥ 105/71 − 10⁻⁴⁰ needs M > 11025·10⁴⁰/71, which holds.
- For exactly i missing (i ≤ 3), the bound mass(skip) ≤ H(140 + i) − D is the right maximality test.
- Every surviving set has least admissible M ≥ 10⁴²⁴. ✓

**Prefix tree** (`q4_certificate.py run`).
- I checked that the `top` computation is conservative when R contains skipped primes beyond `top`: B[top]/R is then an underestimate, so `top` comes out too large and the mass bound is weaker, never invalid.
- The `top < i` return is valid because B[i]/R ≥ B[top+1]/R > X.
- Given k ≤ cap, the mass bound Σ_P ≤ H[top] − miss is valid. If k > top − j, then ∏P > X.
- The CRT prune is valid because M < F² forces M = C mod F². ✓

### High band (M > 10⁴¹⁰, k = 140)

**Rounding in `high144.c`.** For a true configuration, r − S/x ∈ (−1, 139). Here target ∈ (S·105/71 − 1, S·105/71], each w = ⌊S/p⌋ loses less than 1 (138 terms), and the deficit contributes S·θ ∈ (0, 1). So the ±141 window is correct.
- The prune slack needed is 140 (need + k = 138, plus 2); the code uses 1000. ✓
- The `r < 0` skip is valid: r > R_true − 1 > −1. ✓
- Only the smallest x with S/x ≤ r + 141 is tested. This is valid because membership in the window is monotone in x, so no spacing argument is needed. The r ≤ 2⁶⁵ branch is therefore redundant but harmless; it never fired.
- The depth-131 split is deterministic and disjoint. ✓

**Rounding in `verify144.c`.** It uses upper weights ⌈S/p⌉ and S = 2⁶². The true S/x lies in (goal − u − 2⁻⁴², goal − u + 139) ⊂ [t − u − 2, t − u + 142]. ✓
- Both prunes (`u > plant + 142`, and the max-remaining test) are valid for the goal and for the plant. ✓
- The exact post-check in `q4_crosscheck.py` is correct. It takes x = smallest integer > max(W) with 1/x < r and checks r − 1/x ≥ 2⁻¹⁰⁴; for smaller x the sum overshoots. ✓

**The reduction to the search.**
- p₁₃₈ < 3000 follows from the assert H₁₃₇ + 3/3000 < 105/71 − 10⁻⁴⁰ (re-checked independently). ✓
- If p₁₄₀ > 2¹⁰⁵, then since δ = 11025/(71M) < 2⁻¹⁰⁵, the first 139 primes sum into (105/71 − 2⁻¹⁰⁴, 105/71), which the search excludes. ✓

**GAP 1 (the most serious): the factor 3⁹ is not justified.** NOTE-4 writes M ≤ B₁₃₈·3⁹·2²¹⁰, and the code only asserts the final inequality. No argument is given that ∏_{i≤138} p_i ≤ 3⁹·∏_{i≤138} e_i, where e_i is the i-th eligible prime.

The claim is true. Here is a proof the note can adopt:
- Since p_i ≥ e_i for all i, Σ_{i≤140} (1/e_i − 1/p_i) = H₁₄₀ − Σ_P ≤ H₁₄₀ − 105/71 + 10⁻⁴⁰ =: β = 0.0026195 (exact Fractions).
- For i ≤ 138, e_i < p_i < 3000, so log(p_i/e_i) ≤ λ(1/e_i − 1/p_i), where λ = max over i ≤ 138 and eligible e_i < p < 3000 of log(p/e_i)/(1/e_i − 1/p) = 1464.55 (computed).
- Hence ∏_{i≤138} p_i/e_i ≤ e^{λβ} = e^{3.84} < 47 < 3⁹.
- B₁₃₈·3⁹·2²¹⁰ has 403 digits, so the margin is also ample.

Fix: add this lemma to §6.2, and add `assert` lines for λ and β to `q4_certificate.py`.

**Conclusion.** k = 140 is impossible; with the hypothesis k ≥ 140, k ≥ 141 and |P ∪ Q| ≥ 145. ✓ (B.2)

### Height bound (max Q > 10³⁶⁰)

- The tree with cap 147 and X = 71·10³⁶⁰ + 105 has 0 unresolved leaves. B[148] > X gives k ≤ 147 whenever z ≤ 10³⁶⁰. ✓
- For 148 ≤ k ≤ 195, the bound is size alone. ✓
- For 196 ≤ k ≤ 399: q₃ < 1000 by the asserted mass bound, so M < (g + f)z < 4·10⁹·z, and 196# > 4·10⁹·10³⁶⁰. ✓
- For k ≥ 400: M < 4z³ and 400# > 4·10¹⁰⁸⁰. ✓

**GAP 2: one implementation only.** The height tree (15.2 M nodes) has a single implementation. The row's "two implementations per band" is false for this part. Fix the row: "two implementations for each band of the k = 140 exclusion; the height bound has one".

### Shapes

| Claim | Basis | Status |
|---|---|---|
| k ≤ 408 forces Q ⊃ {3, 5} | (3, 7, 11) with 131 removed needs k ≥ 409; every other W ⊅ {3, 5} has Σ_W ≤ Σ(3, 7, 13), and the generic bound gives k ≥ 409 (assert; I get 482) | ✓ |
| k ≤ 13,747 forces 3 ∈ Q | generic bound with (5, 7, 11) gives 13,748 (gp, exact rationals; reproduced) | ✓ |
| k ≤ 207 forces Q ⊃ {3, 5, 7} | see Gap 3 | true, but not computed in shipped code |

**GAP 3: the case 196 ≤ k ≤ 207 is not covered by shipped code.** For W = (3, 5, 11) the forbidden-103 threshold of 208 is shipped. Every other W ≠ (3, 5, 7) has Σ_W ≤ Σ(3, 5, 13), and needs the **generic** threshold for (3, 5, 13) to be ≥ 208. That number is computed nowhere in the shipped code:
- `mass()` prints the generic threshold only for (3, 5, 11), (3, 7, 11), (5, 7, 11), (3, 5) and (3, 5, 37).
- The printed table of W-specific thresholds stops at r = 43, so it does not cover (3, 5, r) with r ≥ 47.

I computed the generic threshold for (3, 5, 13): k ≥ 227. So the claim holds. Fix: add `assert generic((3,5,13)) >= 208`.

**Inconsistency to fix.** NOTE-4 §6.2 says "for k ≤ 195 mass alone forces W = {3, 5, 7}", while the row and the shapes bullet say 207. Both are true, by different arguments: mass alone up to 195, and 103 ∤ M for 196–207. Say so in one sentence.

**GAP 4: the size of z is only justified for k ≥ 140.** `mass()` uses 1/z ≤ 10⁻⁴⁰, justified in a code comment only for k ≥ 140. The shape claims are stated "without that assumption". For k < 140, C3 gives k ≥ 56 (not 58: |Q| = 4), so N ≥ M/2 > 56#/2 > 10⁸⁰ and z > 10²⁰. I recomputed every threshold with S = 10²⁰ and got identical values (196, 208, 227, 389, 409, 482, 13,748). Fix: state z > 10²⁰ from C3 in the note.

**GAP 5 (reproducibility).** `q4_no3.gp` has no `quit`, so the §10 command `gp -q q4_no3.gp` prints its answer and then hangs waiting on stdin. Fix: append `quit;`.

### B.3: how the row must read if the earlier floor stays unshipped

Everything in C116 except "k ≥ 141" is in fact **unconditional** (given C2 and C3). The `run(10⁴¹⁰, 140)` and `run(X, 147)` trees bound k ≤ cap, not k = cap, and their mass prune needs only M > 11025·10⁴⁰, which holds for k ≥ 56 (checked). The k = 140 exclusion uses W = {3, 5, 7} and z > 10⁴⁰, both valid at k = 140. The row should therefore separate the two parts:

> **C116 (unconditional; computer-assisted).** For a prime solution with 2 ∈ P and |Q| = 4, k = |P|: k ≠ 140; max Q > 10³⁶⁰; k ≤ 207 forces Q ⊃ {3, 5, 7}, k ≤ 408 forces Q ⊃ {3, 5}, k ≤ 13,747 forces 3 ∈ Q.
> **Conditional corollary.** If the earlier floor |P ∪ Q| ≥ 144 (k ≥ 140) holds — a computer-assisted result refereed once, whose programs and report are not in this repository and which is therefore **not** certified by this release — then k ≥ 141 and |P ∪ Q| ≥ 145.

The floor "|P ∪ Q| ≥ 145" must not appear anywhere (README, abstract, tables) without that condition. Caveat: the unconditional "max Q > 10³⁶⁰" for k < 140 rests on the single-implementation height tree. If the authors prefer not to widen the claim, keep the hypothesis on that part too. The **k ≠ 140** part needs no hypothesis in any case.

**Verdict C116: ACCEPT WITH FIXES.** I certify the unconditional statement above, subject to fixes 1, 3 and 4 being written in, and the conditional corollary exactly as phrased.

---

## C117: the minimal supports at 59. ACCEPT

**Certified statement.** Exactly 49,961 sets of 59 primes have reciprocal sum ≥ 2. The largest prime used is 787, and the hole distribution is {0:1, 1:701, 2:11,902, 3:27,071, 4:9,915, 5:371}. 12,493 pass the mod-8 gate, none passes the Legendre gate, and none passes the square gate.

**Checks.**
- Independent re-enumeration with exact integer upper weights (⌈10⁶⁰/p⌉) and Fraction-exact leaves, primes < 1000, reproduces every number above.
- My gate code is independent: the Legendre gate uses T′ mod p in place of (T/p) mod p.
- The shipped float prune (margin 10⁻⁹) is safe, and `return` is valid because suffix sums decrease.
- The AM-GM necessity (Σ ≥ 2) and the necessity of all three gates at a solution (mod 8 from M² + N², Legendre from T′ ≡ T/p ≡ N² mod p) are correct.
- The bound on the largest prime: 1/(2 − H₅₈) ≈ 794, and the list goes to 797. ✓

No fixes are needed. Optionally, say in the row that the gates are necessary conditions, which is why "no solution has 59 primes" follows.

---

## C118: exact null laws. ACCEPT WITH FIXES (wording)

**(i) Deletion walk.**
- The transition operator is K = (J − I)/(ℓ − 1). It is symmetric, has eigenvalue 1 on constants and −1/(ℓ − 1) on mean-zero functions, and E_k = (K^k f)(s₀).
- Σ_{s∈𝔽_ℓ} χ(s² − 4) = −1 (the standard quadratic character sum; the discriminant is 16 ≠ 0 for odd ℓ, and χ(0) = 0).
- Hence E_k = −1/ℓ + (−1/(ℓ − 1))^k (1 + 1/ℓ). At k = 1 this is −2/(ℓ − 1). ✓
- Independently verified exactly for every odd ℓ ≤ 31, every admissible s₀ and k ≤ 8.
- For ℓ = 3 no admissible s₀ exists, so the statement is vacuous there.

**(ii) Forced returns.**
- N′ ≡ ω(N) (mod 2) for odd squarefree N. ✓
- For q_i ≡ ε_i = ±1 (mod 3): N′ ≡ ε₁ε₂ε₃(ε₁ + ε₂ + ε₃), which vanishes mod 3 iff ε₁ = ε₂ = ε₃. ✓
- Reproduced: 13,244 triples and 3,101 returns. The odd squarefree count is 40,526 for 3 ≤ N < 10⁵ (40,527 if N = 1 is included).

**Fixes.**
1. Say "x_k independent and uniform on 𝔽_ℓ^×". Without independence the law is false.
2. Say "distinct primes q_i > 3" (squarefree N). The formula happens to hold for the Leibniz derivative anyway, but the note's N′ = N·Σ_Q 1/q is a set notion.
3. In the row and in §7, write "odd squarefree 3 ≤ N < 10⁵" for the 40,526 count.
4. Optionally note that ℓ = 3 is vacuous, and cite the character-sum fact.

---

## Files

- Report: this file.
- Scratch copies and my independent script `indep.py` were in a private temporary folder. They are not part of the release, and nothing in the pre-release folder was modified.
