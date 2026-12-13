# Packet 5 referee report (referee B): cubic residue-curve construction

Reviews claims C129 of section N (packet 5 items 5a-5d and the explicit example (cubic residue-curve construction); statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../barriers/NOTE-5.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Referee B · 2026-12-13 · independent; no other referee report was read.
Sources read: the packet text (notation and Packet 5 only), the construction note, the construction script, its output file, the coupling note. I also read adaptive.out, but only to re-verify the one witness the reply quotes.
Computation: erdos-307/.venv/bin/python under `nice -n 15`, one process at a time. PARI `isprime` was used as an independent primality check. Scripts are in the scratch folder and were not added to the repo.

## Summary

| item | verdict |
|---|---|
| 5a congruence forcing q \| G′ | ACCEPT |
| 5b curve count | ACCEPT WITH FIXES (state the exact count; the singular case is sharper than claimed) |
| 5c matched-box theorem + family | ACCEPT WITH FIXES (no mathematical error found; effectivity, the meaning of "polynomial time", and the wording of the "saving" claim need fixes) |
| 5d K-elimination + telescoping | ACCEPT (minor wording) |
| explicit example | ACCEPT (re-verified exactly) |

I found no false mathematical statement in the PROVED parts. The most serious issue is one of scope and interpretation, not an error. The verified 66-bit example, and every row of the computed table above 30 bits, lies outside the theorem's hypotheses. Here N ≈ e^110 ≫ log X ≈ 55, and q ≈ 2^66 ≫ 2R ≈ 2^34. So the example illustrates the congruence mechanism (5a), not the theorem (5c). In addition, the family's "expected polynomial time" is polynomial only because X is padded so that log X exceeds all precomputation.

---

## 5a. Appending p1, p2, p3 with inverse residues a, b, c

**Certified statement.** Let q be a prime with q ∤ MNB. Let p1, p2, p3 be primes outside P ∪ Q ∪ {q}, and put a ≡ 1/p1, b ≡ 1/p2, c ≡ 1/p3 (mod q). Write M′ = M p1p2p3 and A′ = δ(M′). Suppose a + b + c ≡ S := N/B − A/M and abc ≡ C := −MB/N² (mod q). Then q | M′B + N², q | A′N + M′², hence q | G′. Moreover G′ | D′.

**Check.**
- M′ ≡ M/(abc) ≡ −N²/B, so top1 = M′B + N² ≡ 0.
- A′/M′ = A/M + Σ1/pᵢ ≡ N/B, and −M′/N ≡ N/B, so top2 = A′N + M′² ≡ 0.
- The identity A′·top1 − N·top2 = −M′D′ was checked symbolically and by integers.
- gcd(top1, M′) = gcd(N², M′) = 1, so G′ | D′.
- The converse also holds, for q ∤ M′N: q | top1 and q | D′ ⇒ q | top2.

**Computed.** I tested 1,582,496 (seed, q, prime-triple) cases with small random disjoint cores, q ≤ 167 and primes up to about 650. I compared "labels match (S, C)" against "q | G′" computed by integers. There were 2,194 label hits and 0 disagreements in either direction. G′ | E held in every case.

**Minor.** The draft also says top1 and top2 are coprime to N. That is true, using gcd(B, N) = 1, but it is not needed; coprimality to M′ alone gives G′ | D′.

---

## 5b. The residue curve

**Certified statement (sharper than the draft).** Let q ≥ 5 be prime, S ∈ F_q and C ∈ F_q^*. Put f(x) = (Sx − 1)² − 4Cx³. The map (a, b, c) ↦ (x, y) = (1/a, (b − c)/a) is a bijection between:
- ordered triples (a, b, c) ∈ (F_q^*)³ with a + b + c = S and abc = C, and
- affine points of y² = f(x) with x ≠ 0.

The inverse map is b, c = (S − a ± y/x)/2. The two points (0, ±1) are the only points with x = 0. Hence:

    #triples = #{(x, y) : y² = f(x)} − 2.

- f has degree exactly 3 because C ≠ 0.
- f never has a triple root for q ≥ 5. Matching coefficients with −4C(x − r)³ gives both 4Cr³ = 1 and 3Cr³ = 1, a contradiction.
- If f is squarefree, Hasse gives #triples = q − 2 − t with |t| ≤ 2√q.
- If f has a double root, #triples ∈ {q − 1, q − 3} exactly.

**Check.** The change of variables is correct. Multiplying Δ = (S − a)² − 4C/a by x² with x = 1/a gives (Sx − 1)² − 4Cx³. bc = C/a ≠ 0, so b and c are automatically nonzero. In the singular case, stripping the square leaves a parabola: q points, with at most two fibers changed. The draft's "q + O(1)" is correct but looser than the exact count above.

**Sampler facts, all checked.**
- The acceptance probability is #{a : χ(Δ_a) ≥ 0}/(q − 1) ≥ #triples/(2(q − 1)) ≈ 1/2.
- Fixing any one coordinate leaves at most 2 ordered completions, so atoms are O(1/q). The bound is about 8/q.
- Rejecting half of the Δ = 0 draws gives exact uniformity on triples.

**Computed.**
- 15,805 random (core, q) pairs with q ≤ 281: brute-force #triples equals #affine points − 2 in every case (0 failures). Smooth cases had max |aff − q|/(2√q) = 0.998. There were 287 singular cases.
- Exhaustive over all (S, C) for all primes 5 ≤ q < 140: 2,090 singular curves, every one with exactly one repeated root and #triples − q ∈ {−1, −3} (1100 and 990 cases).
- Sampler acceptance rates at q = 1019, 4091, 8191 were 0.518, 0.486, 0.499. The worst atom for coordinate b, times q, was 3.17, 3.03, 3.61.

**Fix.**
1. Replace "q + O(√q)" with the exact statement above.
2. Note that the construction script takes h = d^((q+1)/4) and lists the roots in a fixed order, not a random one. It also does not reject half of the Δ = 0 draws. The theorem's sampler does both. The divisibility conclusions are unaffected, but the code is not literally the theorem's sampler.

---

## 5c. Central theorem (matched box) and the growing family

### Deterministic parts: certified

- **Gap identity.** D′ = DP₃ − MB·V = DP₃(1 − zΣ1/pᵢ), with P₃ = p1p2p3 and V = Σ_{i<j} pᵢpⱼ. Checked by integers on the example.
- **Box bounds.** With pᵢ ∈ [X, 2X) and X ≥ 6z we get zΣ1/pᵢ ≤ 1/2, so D X³/2 ≤ D′ < 8 D X³. The premium is at most 16.
- **G′ ≥ D′^{1/20}.** G′ ≥ q ≥ R = X/(log X)^8. D′ ≤ 8X^19, using D ≤ MN ≤ X^16. The claim then follows once X ≥ 8(log X)^160.
- **gcd(D′, M′N) = 1.**
  - gcd(D′, M′) = gcd(A′B, M′) = gcd(B, M′), since δ(M′) is coprime to M′. This is 1 by gcd(M, B) = 1 and by excluding B-factors among the added primes.
  - gcd(D′, N) = gcd(A′, N), since gcd(B, N) = 1.
  - For a prime l | N, A′ ≡ M′(A/M + Σuᵢ) mod l. For l ≥ 3, choosing u1 = u2 = 1 and avoiding one value for u3 works.
  - For l = 2, all uᵢ = 1, and A ≡ |P| (mod 2) because M is odd. So |P| even is exactly the condition needed. Correct.

### Analytic step: large sieve + Siegel–Walfisz. Checked; correct with one effectivity caveat.

**(i) Large sieve.** For a fixed set of L primes in an interval of length X and primes q ∈ [R, 2R]:

    Σ_q Σ_r |L(q,r) − L/q|² = Σ_q q⁻¹ Σ_{h≠0} |F(h/q)|² ≤ R⁻¹ (X + 4R²) L.

- This is the standard Gallagher/Montgomery arithmetic large sieve.
- The draft's sketch is a valid proof of it. The spacing between Farey points is ≥ 1/(4R²).
- Gallagher's lemma with |(|F|²)′| ≤ 2|F F′| applies.
- Σp² ≤ 4X²L gives ∫|FF′| ≤ 4πXL.
- Better to cite Montgomery's large sieve directly.
- Note that R² ≫ X here, so the R² term dominates. The bound is effectively ≪ R·L.

**(ii) Bad-pair probability.** A bad pair (L(q, r) < L/(2q)) contributes ≥ L²/(16R²). So:
- #bad ≪ R(X + R²)/L.
- q is uniform over ≫ R/log R primes, and residue atoms are O(1/R).
- P(bad) ≪ (X + R²) log R/(R L) ≍ log³X/log⁸X = (log X)^{-5} → 0, using L ≫ X/log²X.
- The arithmetic is correct. The union bound over the three coordinates needs no independence. Correct.

**(iii) Siegel–Walfisz.** The input is L ≫ X/(φ(N) log X) ≥ X/log²X for N ≤ log X.
- This is correct, but Siegel–Walfisz is ineffective, so "sufficiently large X" becomes ineffective.
- **Fix:** for moduli N ≤ log X an effective version suffices. Use Page's theorem plus the effective bound 1 − β ≫ N^{-1/2}(log N)^{-2} for a possible exceptional zero. Then X^{β−1} ≤ exp(−c√log X/(log log X)²) → 0 effectively. Alternatively, state the theorem with an ineffective threshold.

**(iv) Lift step.**
- A good class mod qN has ≫ log⁶X primes among ≤ X/(qN) + 1 ≤ log⁸X + 1 integers, so the prime density is ≫ (log X)^{-2}.
- With ⌈log⁴X⌉ trials, P(fail) ≤ exp(−c log²X).
- Distinctness and B-exclusion cost o(1).
- Correct.

**(v) Eligible q.** There are ≫ R/log R eligible q. Only O(1) primes of size about R divide MNB, because MN ≤ X^16 and B < N². Correct.

**Numerical sanity check of (i).** X = 2·10⁵, primes in [X, 2X):
- With no class restriction (L = 15,876), the ratio LHS/((X + 4R²)L/R) was 0.009, 0.012, 0.016, 0.017 for R = 50, 300, 1000, 3000.
- In the class 1 mod 15 (L = 1,986) the ratio was 0.002 to 0.021.
- The inequality holds with large room to spare. Bad pairs appear only where L/q is O(1), which is consistent with needing L/R → ∞.

### Growing family

Certified, with the following checks:
- Greedy over odd primes converges to 1 from below: if the gap stayed ≥ ε, all large primes would be added and the sum would diverge.
- A sum of reciprocals of distinct primes is never 1.
- |Q| ≥ n because additions happen infinitely often.
- N is odd, so the parity hypothesis is vacuous.
- Greedy P is chosen below 1/t, excluding Q and B-factors.
- s_P = N/B would force M = B (both fractions are in lowest terms), which is impossible when gcd(M, B) = 1 and M > 1.
- s′t → 1 from below, and the mass tends to 2.
- log D′ ~ 3 log X and log G′ ≥ (1 − o(1)) log X. So in the family G′ ≥ D′^{1/3 − o(1)}, which is stronger than 1/20.

**Fixes / caveats for 5c:**
1. **"Expected polynomial time."** Only the sampler is genuinely poly(log X). The family achieves poly(log X) overall by choosing log X ≥ N + (work already spent).
   - Greedy Egyptian-type selection makes the primes, and hence N, grow very fast. I expect roughly doubly exponential growth in n; this is a heuristic estimate, not verified.
   - Finding "the next prime" is not provably polylog.
   - So X is at least exp(N), and the polynomial-time claim is relative to a deliberately padded output size.
   - The draft does say "intentionally very large height". The packet's phrase "produced in expected polynomial time" should carry the qualifier: polynomial in log X, where log X is chosen to dominate the precomputation.
2. **Effectivity:** see (iii).
3. **"Log saving ≥ log X − O(log log X)".** This compares D′/G′ against the D′ of an ordinary triple with no common factor. Any particular ordinary triple may have G > 1 by chance. Reword as "relative to the gap of any triple in the box", or as "relative to an ordinary triple with G = 1". The phrase "pays less than q even charging … expected bit cost" mixes units. Mark it heuristic or drop it.
4. **Out-of-regime experiment.** The computed table in the construction note is outside the theorem's regime:
   - N ≈ e^110.4 ≫ log X ≈ 54.96, so the theorem's N-class step is omitted and liveness is measured (about 60%), not guaranteed.
   - R = X/log⁸X ≈ 8.88·10⁹ (33.0 bits), but q has 30, 45, 60 or 66 bits. Only the 30-bit row is below R, and none of the rows lies in [R, 2R].
   - It is an experiment on the 5a mechanism, not on 5c. The draft partly says this ("N exceeds the theorem window"); it should also say that q lies outside [R, 2R].

---

## 5d. Coupling reply: K-elimination and chain telescoping

**Certified (elimination).** Put U = MB, z = U/D and E = D′ = DP₃ − UV. For x < y < w put d = Dx − U, e = dy − Ux and R = Uxy. Then E = ew − R, and E/D = abc with a = x − z, b = y − Ux/d, c = w − R/e.
- If E > 0, then a, b, c > 0. This follows from Σ1/pᵢ < 1/z alone; the ordering x < y < w is not needed. Minor wording fix.
- For q ∤ RUN, q | G′ ⇒ q | K = R² + eN². From ew ≡ R and Rw ≡ −N², multiply crosswise.
- Conversely, q | K (with q ∤ R) ⇒ e is invertible, and w ≡ R/e (mod q) ⇔ q | G′.
- The window test (ew₀ − R ≥ DHq ⇒ the positive progression fails) is correct, because E increases in w.

**Certified (chaining).** Suppose g | G. Then g is coprime to MNB:
- a prime dividing g and M, or g and B, would divide N², which is impossible;
- a prime dividing g and N would divide MB, which is impossible.

For added primes coprime to g, G stays divisible by g iff P₃ ≡ 1 and s = V/P₃ ≡ 0 (mod g). Proof:
- top1′ ≡ MB(P₃ − 1);
- given P₃ ≡ 1, top2′ ≡ top2 + MNs.

**Telescoping.** The sum of log(G_{k+1}/G_k) − log(D_{k+1}/D_k) equals log(G_f/G_i) − log(D_f/D_i). This is a tautology. It is correctly used as an accounting identity, not as a constraint with content. If the added divisor is exactly gq, the per-step value log q − log(E/D) is correct.

**Conservation in the model.** The label (V/P₃, 1/P₃) of each triple is unique, so P(match) = 1/(q(q − 1)) exactly, and the interval-length formula Hq/V follows. Correct as a statement about the model. The reply labels the transfer to the fixed seed as heuristic, which is appropriate. The lattice counts O(X²/q) vs O(X³/q²) are correct.

**Computed.**
- Over the same 1.58M small cases as in 5a:
  - E = ew − R held with 0 failures;
  - every label hit had q | K;
  - "q | K with q ∤ R ⇒ (w in class R/e ⇔ q | G′)" had 0 failures.
- Chain rule: 85,110 random (core, g | G, triple) cases with 1,653 preserving cases; the rule (P₃ ≡ 1 and s ≡ 0 mod g) matched in every case.
- The adaptive.out live witness was re-verified exactly:
  - the three primes are prime (gmpy2, 50 rounds);
  - E > 0 and G′ = 38971;
  - gcd(E, M′N) = 1;
  - E/(Dq) = 64411.406…;
  - inflation 21.64362, gross −11.07305;
  - q | K and w ≡ R/e (mod q) both hold.

**Not verified.** I did not rerun couple.py or unequal.py, and I did not re-check their table rows, null ranks, or the gross balances −104.25201 and −15.86731. The HEURISTIC paragraphs (unequal-scale integral, chain model prices) were not refereed as proofs.

---

## Explicit example

The seed is rank 1 of free/top10k_free_350.tsv. After orientation |P| = 34 and |Q| = 25. In the oriented core 2 ∈ Q (N even) and |P| = 34 is even.
- **Seed checks:** gcd(M, B) = 1. log10 D = 90.124. gcd(D, MN) = 190.
- **X:** X = 6⌈z⌉ = 739085911928595964870530 (80 bits).
- **q:** q = 62652862215789926719 is prime (gmpy2 and PARI), q ≡ 3 (mod 4), and q ∤ MNB.
- **Lift primes:** 869152280472241355875097, 1165691968268445218581153 and 976914719114638159418923 are prime (gmpy2 and PARI), lie in [X, 2X), avoid B, P and Q, and their inverses sum to S and multiply to C mod q.
- **Gap and divisor:** E = DP₃ − MBV exactly. G′ = 62652862215789926719 = q exactly; it is no larger. E ≡ 0 (mod G′).
- **Liveness:** gcd(E, M′N) = 1, so the example is live.
- **Exponent:** log q/log E = 0.12227, so q^20 ≥ E. DX³/2 ≤ E ≤ 8DX³.
- **Balance:** ln(E/D) = 165.30826 and ln G′ = 45.58414, so gross = −119.72412 nats. This matches the draft's "adds 165.31, recovers 45.58".
- **Full rerun:** running the construction script again (seed 307) reproduced its output file byte-for-byte, including "PARI isprime passed 1600".
- **Scope caveat (as in 5c, item 4):** N ≫ log X and q ∉ [R, 2R], so this verifies 5a's mechanism, not an instance of the 5c theorem.
