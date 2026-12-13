# Lemma C Referee B (adversarial): Lemma C and Corollary C1 of the draft, Sec. 4.2 (2026-12-12)

Independent referee report (Lemma C Referee B) on Lemma C and Corollary C1 as stated in the earlier single-author
draft of NOTE-3 (see `../lock-referee-a/`), written without reading Lemma C Referee A. The repairs it asks for are
applied in `../../../gap-ladder/NOTE-3.md` (§§3, 6.3): the size condition is (3.1) with 5ΔG³/U² ≤ 1/2 (fix 1), the
proof is the integer-determinant identity (3.2) (fix 2), and the vacuity of Lemma C(ii) at the cycle is §6.3 (fix 3).
The report is kept as written, apart from paths, script names (the referee's scripts are not kept) and a few
phrases. Correspondence as in the header of `../lock-referee-a/REVIEW.md`; err20 := 20ΔG³/U², the draft's size
condition; C2 Referee B's report is `../c2-referee-b/`. In Sec. 1 "for integer u, u′" is
not needed: the parents are rationals, and only the differences d_i, a_i must be integers (`NOTE-3.md` §3).

Referee B, 2026-12-12. I did not read Lemma C Referee A's report. Labels: PROVED / COMPUTED / HEURISTIC.
Code and outputs: my own hunt and optimum scripts (exact integer checks of every collision and every triple).

## Verdict: HOLDS (with the one fix lock Referee B already asked for: state U_0 explicitly)

- Lemma C (i) and (ii) and Corollary C1 are correct as stated once U_0 is read as 20 Delta G^3/U^2 <= 1/2. I re-proved them by a different route (Sec. 1). That route also gives a weaker hypothesis, 5 Delta G^3/U^2 <= 1/2, and better constants.
- I could not break it. This is the first check that actually exercises the curved branch inside the hypothesis. The worst ratio for (ii) there is 9.02, against a required ratio of >= 1, so the lemma has a constant-factor slack of about 8 (Sec. 2).
- (ii) first fails only at eta0 G = 5 Delta G^3/U^2 = 2, i.e. err20 = 8, which is 16 times past the stated hypothesis. The failure point matches the sharp condition from my proof (Sec. 3).
- **tau* survives as far as Lemma C is concerned.** At the optimum's step A (x = (1 + e)/3), curved triples are impossible for every U below about 10^91406, and for all U at the exact optimum. So tau* uses only branch (i) and the C1 counting, and does not depend on (ii)'s constants at all (Sec. 4). The remaining risk sits in Prop C2's small-gap part, which is not in my remit.

## 1. Independent proof (PROVED)

Notation: Phi(m) = u'^2 m/(u^2 - delta m) and m'_i = Phi(m_i) + eps_i. The two facts below are exactly the draft's partner bound and curvature bound, which I re-derived.
- **Partner bound.** |eps_i| <= eta0 = 4 Delta G^2/U^2 (1 + O(G/U)). Indeed m' = u'^2/y with y >= U^2/G (1 - o(1)), and |dm'/dy| = u'^2/y^2.
- **Curvature bound.** For integer u, u' in [U, 2U]:
  - |Phi''| = 2|delta| u^2 u'^2/(u^2 - delta m)^3 lies in [|delta|/(8U^2), 8|delta|/U^2] (1 + O(G/U)).
  - The draft's 1/33 and 33 are therefore generous by a factor of 4.

**Integer-determinant identity.** Let D = d1 a2 - d2 a1. This is an integer, because the m'_i are integers. Exactly:

  D = d1 d2 (d1 + d2) Phi[m1, m2, m3] + E,   with E = d1 eps3 - (d1 + d2) eps2 + d2 eps1,

so |E| <= 2 eta0 (d1 + d2) < eta0 G, using d1 + d2 < G/2. Also Phi[m1, m2, m3] = Phi''(xi)/2.

- **D = 0 (collinear).** Then d1 d2 (d1 + d2) |Phi''|/2 <= 2 eta0 (d1 + d2), so d1 d2 <= 4 eta0/|Phi''| <= 128 Delta G^2/|delta|. This implies (i) with 660.
- **D != 0.** Then |D| >= 1, so d1 d2 (d1 + d2) |Phi''|/2 >= 1 - eta0 G.
  - If 5 Delta G^3/U^2 <= 1/2 (so eta0 G <= 1/2 for large U), this gives d1 d2 (d1 + d2) >= U^2/(8 |delta|). That implies (ii) with 34.
- Cor. C1:
  - Two consecutive gaps both > S give d1 d2 > S^2, so the triple is not collinear, so one gap is >= g* (since 2 g*^3 = U^2/(34|delta|)).
  - Each medium gap (between S and g*) has its right neighbour small, large or absent. So k - 1 <= 2#small + 2#large + 1.
  - #large <= (G/2)/g* <= G/g*. So the C1 bound holds (with a factor 2 to spare).
- Points I tried to break that do hold:
  - The partner is unique, since eta0 < 1/2.
  - delta < 0 is fine, since u^2 - delta m > 0 always.
  - m' does not need to lie in (G/2, G].
  - (i) uses exact rational equality, so there is no tolerance issue.
  - Applying C1 per dyadic class with |delta| <= 2L only weakens g* in the safe direction.

## 2. Attack: build curved triples inside the hypothesis (COMPUTED, my hunt, Part 1)

**Design.** Earlier checks never exercised the curved branch. I chose parameters where curved triples are geometrically possible and random triples land near the (ii) boundary:
- U = 1e7, h = 3/7, so G = 1000 and G^3 = 100 U.
- u is near U and u' is near 2U, which maximises the curvature (delta ~ U).
- Delta is set so that err20 = 0.05, 0.2 and 0.5.
- I scanned 600,000 pairs per setting, plus 600,000 random pairs, checked every collision exactly in integers, and checked every triple.

**Result:**

| err20 | collisions | triples | collinear | curved | worst (ii) ratio (needs >= 1) | worst (i) ratio (needs <= 1) | C1 max k/bound |
|---|---|---|---|---|---|---|---|
| 0.05 | 3428 | 0 | 0 | 0 | none | none | 0.05 |
| 0.2 | 14065 | 2 | 1 | 1 | 34.4 | 0.0012 | 0.07 |
| 0.5 | 34323 | 21 | 10 | 11 | **9.02** | 0.0013 | 0.09 |

- The tightest triple has D = 1. It is u = 10104729, u' = 19885542, m = (638, 788, 867), m' = (2471, 3052, 3358), ratio 9.02.
- That matches the theoretical floor 34/(4 (1 - eta0 G)) ≈ 8.5 from Sec. 1.
- There are no violations of (i), (ii) or C1.

## 3. Attack on U >= U_0 (COMPUTED, my hunt, Part 2; my optimum script (b))

**Raising Delta past the hypothesis** (200,000 pairs per row):

| err20 | eta0 G | curved | (ii) violations | min ratio |
|---|---|---|---|---|
| 1 | 0.25 | 22 | 0 | 8.15 |
| 2 | 0.5 | 177 | 0 | 7.24 |
| 4 | 1.0 | 1502 | 0 | 6.14 |
| 8 | 2.0 | 11419 | **19** | 0.40 |
| 16 to 64 | 4 to 16 | many | many | down to 0.006 |

- Failures start exactly where 1 - eta0 G changes sign, as Sec. 1 predicts. The stated hypothesis err20 <= 1/2 has a factor of 8 to 16 in reserve.
- Even with err20 = 64, C1 is never violated (max k/bound = 0.38). This agrees with lock Referee B's finding.

**U_0 at the optimum's step A** (x = 0.33726, beta_A = 0.80782, slack 2 - beta - 3x = 0.1804):
- err20 <= 1/2 needs U >= 7.6e8.
- My sharper form needs U >= 3.5e5.
- At the hand cycle (slack 0.0745) it needs U >= 3.2e21.
- Each threshold is a fixed constant depending only on (h, beta). The tree's scales V_n grow doubly exponentially, so every step is eventually past U_0, and the asymptotic exponent is unaffected. This is consistent.

## 4. Optimum: the curved branch is empty (PROVED, with numbers COMPUTED by my optimum script)

- At step A the parents sit in a cluster of length L = U^(1 - e), and the optimum sits at x = (1 + e)/3. The rational point of C2 Referee B's exact cycle differs from this by 3.3e-6.
- A curved triple needs d1 d2 (d1 + d2) |Phi''|/2 >= 1 - eta0 G. But:
  - d1 d2 (d1 + d2) <= G^3/32 on (G/2, G];
  - |Phi''| <= 8L/U^2.
- So it needs U^(3x - (2 - l))/8 >= 1 - eta0 G, where l = 1 - e. The left side is 0.125 for every U up to 1e1000, and the threshold is about U = 10^91406. At the exact optimum it never holds.
- Clustered brute hunts at the optimum's exponents confirm this:
  - U = 1e9: 255,500 pairs, 183 triples, all collinear, 0 violations, C1 max 0.40.
  - U = 1e10: 257,563 pairs, 1257 triples, all collinear, 0 violations, C1 max 0.47.
- **Consequence.** tau* = (87 - sqrt 801)/188 uses Lemma C only through branch (i) and the C1 counting, where G/g* = O(1). It is insensitive to (ii)'s constant, and even to a constant-factor error in (ii). There is no corrected exponent to report: the lemma does not fail.

## 5. Fixes requested (minor)

1. State U_0 explicitly: 20 Delta G^3/U^2 <= 1/2. Alternatively use Sec. 1's sharper form, 5 Delta G^3/U^2 <= 1/2 with constant 8 in (ii).
2. Optionally state the integer-determinant identity in Sec. 1 as the proof. It is two lines, and it makes "D = 0 collinear / D != 0 curved" an exact dichotomy.
3. Note in C2 and in C2 Referee B's cycle that at the optimum (ii) is vacuous (Sec. 4), so the claimed gain rests on Lemma 4.1 and the small-gap part of Prop C2. That is where further scrutiny belongs.
