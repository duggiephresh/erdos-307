# Referee review: minimum-size results (Theorems A and B), 2026-11-28

Independent review. Everything was checked from the source files and code; no conclusions were taken from the notes (`min-size/NOTES.md`).
Files here: `ref_verify_cert.py` (verifier written from scratch), `brute.c` (independent brute force), `mp_tgt.c` (`maxprime.c` with the target 2 made a parameter, used for testing only),
and the outputs `ref_verify_cert.out`, `brute_check.out`.

## Verdicts

| Item | Verdict |
|---|---|
| A1 Parity rule (\|P\|, \|Q\| odd ⇒ \|U\| even) | VERIFIED |
| A2 Mass bound: K = 1412, 1174 forced primes, pool < 15592.46 | VERIFIED |
| A3 Legendre condition (N/ℓ \| ℓ) = 1 is necessary | VERIFIED |
| A4 Linear over GF(2) in the free primes | VERIFIED |
| A5 Certificate allodd_cert_1412.json (326 rows) gives a contradiction | VERIFIED (own verifier) |
| A6 Coverage: levels < 1412 and level 1413 | VERIFIED |
| A7 min(a,b) > 10^2523.9 | VERIFIED (a, b = ∏P, ∏Q) |
| B1 Soundness of maxprime.c prunes | VERIFIED (one wording nit: the mass test is a float test with a safe margin, not "exact") |
| B2 Small-X rerun against an independent brute force | VERIFIED |
| B3 X = 500 run logs: all shards complete, shards partition the space | VERIFIED |
| C Novelty versus Bonfioli | Theorem A's numbers and Theorem B are new relative to his paper. The ingredients are his. Bado 2026a/b were not checked. |

## Theorem A (2 ∉ P∪Q)

**Notation.** Let A = ∏P, B = ∏Q, N = AB = ∏U and N' = Σ_{u∈U} N/u.
- Rigidity (elementary): the numerator of σ_P in lowest terms equals B, so σ_P = B/A and σ_Q = A/B.
- Hence N' = A² + B². Also T(U) = σ_P + σ_Q > 2 strictly, since A ≠ B.
- The notes' "a, b" are Bonfioli's derivative two-cycle a = ∏P, b = ∏Q (his Theorem parity (ii)).

**A1 Parity.**
- When A and B are odd, the numerator of σ_P is Σ_{p∈P} A/p ≡ |P| (mod 2), because every term is odd.
- That numerator equals B, which is odd. So |P| is odd, likewise |Q| is odd, and |U| is even.
- Bonfioli proves the same (paper_erdos307.tex lines 711–726).
- Our CLAIMS.md C40 also concludes "|P|, |Q| odd" (kernel-checked per CLAIMS; I did not rebuild the Lean).

**A2 Mass bound.**
- Computed with exact Fractions: T_1411 = 1.99993587 < 2 < T_1412 = 2.00002069 (sums over odd primes). So K = 1412.
- Forced primes: if p is one of the first k+1 odd primes and p ∉ U, then T(U) ≤ T_{k+1} − 1/p.
  - p is forced iff T_{k+1} − 1/p ≤ 2.
  - This gives exactly 1174 primes, the odd primes up to 9479, an initial segment.
- Pool: any u ∈ U satisfies T_{k−1} + 1/u ≥ T(U) > 2, so u < 1/(2 − T_1411) = 15592.457.
  - That gives 1817 pool primes, of which 643 are free.

**A3 Legendre condition (N = ∏U).**
- For odd ℓ ∈ U, every term of N' except N/ℓ is divisible by ℓ, so N' ≡ N/ℓ (mod ℓ).
- Also N' = A² + B², and ℓ divides exactly one of A, B. So N' is a nonzero square mod ℓ.
- Hence (N/ℓ | ℓ) = +1. This needs no assumption on 2, so it is also valid in Theorem B.
- Bonfioli has the same congruence (line 439: N' − 2N ≡ N/ℓ mod ℓ).

**A4 Linearity.**
- (N/ℓ | ℓ) = ∏_{p∈U, p≠ℓ} (p | ℓ). Taking logs to base −1 gives Σ_{p∈U\ℓ} [ (p|ℓ) = −1 ] ≡ 0 (mod 2).
- For each forced ℓ (which is in U) this is an affine GF(2) equation in the free indicators x_p.
  - Its constant is the contribution from F \ {ℓ}.
  - Primes outside the pool are not in U.
- The cardinality constraint Σ x_p = 238 is simply not used, which is legitimate.

**A5 Certificate (my verifier `ref_verify_cert.py`, no shared code).**
- For each pool prime p, c(p) = #{ℓ ∈ C, ℓ ≠ p : (p|ℓ) = −1} mod 2.
- Summing the 326 equations gives Σ_{p∈U} c(p) ≡ 0.
- Result: c(p) = 0 for all 643 free p, and Σ_{p∈F} c(p) = 1. That is a contradiction.
- C ⊆ F, and C has no duplicates.
- Each symbol was computed by Euler's criterion and by an independent Jacobi-reciprocity routine; the two agree on every one.
- Runtime is 0.7 s.

**A6 Coverage.**
- |U| ≤ 1411 is impossible because T ≤ T_1411 < 2.
- 1412 is excluded by the certificate.
- 1413 is odd, so parity excludes it.
- Hence |U| ≥ 1414.

**A7 Size bound.**
- A² = N·σ_Q, and σ_Q = 1/σ_P > 1/T(U). So A² > N/T(U), and the same holds for B.
- Over |U| = k, N/T ≥ Π_k/T_k, and Π_k/T_k increases with k. So the minimum is at the first 1414 odd primes.
- log10 √(Π_1414/T_1414) = 2523.958 > 2523.9. ✓ (Bonfioli's 2519.89 at 1412 is reproduced.)

## Theorem B (max(P∪Q) ≥ 503)

**Why "2 is included" is WLOG.**
- Σ_{3≤p≤500} 1/p = 1.5967 < 2, so a support inside the primes ≤ 500 must contain 2.
- This follows from mass alone; Theorem A is not even needed.
- 503 is the next prime after 499, so excluding supports inside the primes ≤ 500 gives max ≥ 503.

**B1 maxprime.c audit.**
- **Mass prune.** It discards a node when mass + suffix < 2 − 1e-9, using doubles over at most 95 terms (error ~1e-14).
  - A discarded node therefore has true mass < 2, so the prune is sound.
  - Leaves would be re-checked exactly by verify_leaves.py; there were none.
  - The phrase "exact mass" should read "float with a 1e-9 safety margin".
- **GF(2) prune.**
  - The basis is kept in echelon form with pivot = lowest set bit, over undecided variables (index ≥ j).
  - Only the row with pivot j contains x_j. Deciding x_j substitutes it and re-inserts the rest. A reduction to 0 = 1 is a correct contradiction.
  - When x_j = 1, it adds ℓ = p_j's equation:
    - The constant is (2|ℓ) for the always-present 2, plus the chosen i < j (with j not yet pushed).
    - The mask is the nonresidues among i > j; nr[l] excludes i = l.
  - Rows always have pivot ≥ j, so no stale variables remain.
- **Overflow.**
  - powmod values stay below 500², which is safe.
  - The u128 masks hold n = 94 < 128 variables. `bit<<1` would only overflow at j = 127.
- **Split.**
  - Everything above depth 40 is identical in every shard, so each depth-40 node gets the same counter in all shards.
  - The shards are the residues of that counter mod 3, so they partition the depth-40 subtrees.
- **Binary used for the logs.** My recompile of maxprime.c gives identical output to that binary at X = 300 and identical node counts at X = 400 (1,630,047).

**B2 Independent brute force (`brute.c`).**
- The algorithm is different on purpose:
  - It enumerates every omitted set O with Σ_O 1/p < T(all) − target.
  - It then tests (N/ℓ | ℓ) for every odd ℓ ∈ U directly, from the product mod ℓ.
- At the real target 2:
  - X = 300: 1,210 mass-feasible sets, 0 survivors.
  - X = 330: 655,673 sets, 0 survivors.
  - X = 350: 125,694,040 sets, 0 survivors.
  - maxprime.c also gives 0 at all three.
- With the target lowered (via `mp_tgt`, so that solutions exist), the leaf sets are identical:
  - X/target 60/1.3: 25 leaves.
  - 80/1.45: 37 leaves.
  - 100/1.6: 4 leaves.
  - 120/1.55: 193 leaves.
  - 140/1.6: 316 leaves.
  - Five more zero cases also agree. No borderline mass cases occurred.
- Shard test: 3 shards at depth 12 at X = 120, target 1.55. Their union equals the unsharded leaf set, with no duplicates.

**B3 Logs.**
- run500_{0,1,2}.err show X=500 n=95, split 0/3, 1/3, 2/3 @40.
- Node counts are 8.732e9, 8.733e9 and 8.730e9 (2.62e10 in total), each with leaves=0.
- Each .out contains exactly one "DONE ... leaves=0" line and no LEAF lines.

## Novelty versus Bonfioli (paper_erdos307.tex, 8035 lines)

Grep results in the .tex:
- **"Legendre":** per-base and per-tail uses only.
  - `tail_legendre`, `pair_legendre`.
  - The Jacobi kill of the tail family (lines 895–912, 1211–1215).
  - The CRT residue remark (line 439).
- **GF(2), F_2, linear system:** no hits in this sense. The F_2 hits are polynomial analogues.
- **1412:** only his all-odd bound ≥ 1412 with min > 10^2519 (lines 64, 718, 730–735, 832). He never applies the Legendre conditions to the all-odd case.
- **max / largest prime:** Corollary maxbound is an UPPER bound on max U.
  - There is no lower bound on max U beyond the trivial one from the size of U.

Verdict:
- 1414, 10^2523.9 and max ≥ 503 do not appear in his paper.
- The GF(2) aggregation over the whole support is a new use of his ingredients. All three ingredients (parity, mass, Legendre) are his.
- It is a natural step, so I rate the novelty "modest, genuine" rather than a new method.
- Not checked: Bado 2026a/b, and any work after the paper.

## Lean feasibility of Theorem A's certificate

Feasible, and smaller than Bonfioli's level-59 DFS. Four pieces are needed:
1. **The algebra.** Rigidity, parity (already in C40 / Bonfioli) and the Legendre lemma (close to his `pair_legendre`).
2. **The prime list.** Primality and completeness of the list of 1817 primes below 15593 (a sieve).
3. **The mass facts.** Exact rationals with denominators of about 5000 digits.
   - T_1411 < 2 < T_1412, the forced test and the pool bound.
   - Lean 4's kernel uses GMP for Nat, so `decide +kernel` on a Nat-scaled form, or rational interval bounds, is plausible.
4. **The certificate check.** 326 × 1817 Euler-criterion powmods on numbers below 15600, i.e. about 6e5 small modular exponentiations.
   - This needs a verified powmod.
   - It is plausible under `decide +kernel`, and trivial with native_decide.
   - The c(p) form above is a clean statement to prove: Σ over ℓ ∈ C of each equation equals Σ_{p∈U} c(p).

Estimate: a few days of Lean work, with no native_decide needed if the kernel arithmetic cooperates (untested).
Theorem B's 2.6e10-node search is NOT Lean-feasible without a verified checker in the style of `dfs_run`.
