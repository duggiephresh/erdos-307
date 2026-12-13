# Referee B: the draft, "One infinite partition, every compatible profinite answer"

Reviews claim C130 of section N (the "one infinite partition" compactness-barrier draft; statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../barriers/NOTE-5.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Referee B · 2026-12-13 · independent; no other referee report read.

## VERDICT: ACCEPT WITH FIXES

The mathematics is correct. I found no error in the interpolation lemma, the stage construction, the use of PNT in progressions, necessity, or the closing remark. The fixes are about the wording of the statement. One of them matters: the "chain" has to be the sequence of stage ends. Read as a prime-by-prime chain, the word "exactly" is false (gap 1).

## What I certify (PROVED, checked by hand, with code checks of the finite parts)

Let a, b > 0, and let P_0, Q_0 be finite disjoint prime sets with s(P_0) < a and t(Q_0) < b. Then there are finite disjoint sets P_0 ⊊ P_1 ⊊ P_2 ⊊ … and Q_0 ⊊ Q_1 ⊊ …, with unions U and V. Write M_k, N_k, A_k, B_k for the data of (P_k, Q_k). These sets satisfy:

1. s_k ↑ a, t_k ↑ b (strictly below), and N_k/M_k → a. If ab = 1, then also A_k < N_k and B_k < M_k for k ≥ 1, and A_k/N_k → 1, B_k/M_k → 1.
2. For k ≥ 1, A_k ≡ N_k (mod p) for every p ∈ P_k except x_k = max P_k. Likewise B_k ≡ M_k (mod q) for every q ∈ Q_k except y_k = max Q_k. If ab = 1, then for all large k we have A_k ≢ N_k (mod x_k) and B_k ≢ M_k (mod y_k).
3. Take the cluster set in Ẑ⁴ of the sequence k ↦ (M_k, N_k, A_k, B_k), indexed by stages, not by single primes. It equals the product over l of the sets L_l ⊂ Z_l⁴:
   - l ∈ U: v_l(m) = 1, v_l(n) = 0, m/l ≡ α ≡ n (mod l), β free;
   - l ∈ V: the same with the two sides exchanged;
   - l ∉ U ∪ V: m and n units, α and β free.
   At l = 2 the condition "m/l ≡ α ≡ n mod l" is vacuous, since all three are odd. The real data and the support indicators converge along the whole sequence.

The corollaries in the paragraph after the theorem also follow:
- the swapped limits (m, n, n, m) for every allowed (m, n);
- more than one derivative limit for fixed (m, n);
- continuum many swapped limits at a single absent prime.

## Section-by-section check

**Interpolation lemma.** Adjoin primes r ∤ L with product u and Σ1/r ≡ h (mod L). Then C ↦ Cu and F ↦ uF + Σ Cu/r = u(F + Ch). This is correct. The choice of one prime ≡ u and k ≡ h − u⁻¹ primes ≡ 1 realizes any unit u and any h.

Local image at l^e ∥ L:
- l ∤ C: z runs over all units and w over everything (h is free and C is a unit).
- l | C, C = lc: F ≡ c (mod l), because every other term of F is divisible by l. So w ≡ uc ≡ z/l (mod l), and Ch runs over lZ/l^e. The image is therefore {l·unit, with z/l ≡ w mod l} for e ≥ 2, and {0} × units for e = 1.

The proof's recipe works: u ≡ (c′/l)/c (mod l^{e−1}) and u ≡ f′/F (mod l) agree exactly under the stated condition, and then Ch ≡ f′/u − F ∈ lZ is solvable. For e = 1 any h works. At l = 2 nothing special happens. CRT across the prime powers of L is legitimate because the local choices of u and h are independent.

The "lost digit" example is right: C = 6, F = 5 mod 9, product 3 forces u ≡ 2 (mod 3), and the derivative runs over exactly {1, 4, 7}.

**Stage.** I checked these steps:
- The final A = Fx + C and N = Dy, with x ≡ y ≡ 1 (mod L), give (M, N, A, B) ≡ (C, D, F + C, G + D) (mod L). So the requests (m′, α′ − m′) and (n′, β′ − n′) are the right ones. They stay compatible because α′ − m′ ≡ α′ (mod l) when l | m′.
- At p | C with p ∤ L: A ≡ Fx and N ≡ Dy. F and D are units at p (F ≡ C/p, and the supports are disjoint). So y ≡ 1 and x ≡ D/F give a unit class, and likewise x ≡ G/C at q | D.
- At support primes l | L, the target's swap condition is exactly what is needed.

That covers every current support prime except x and y. This includes the initial, mass and interpolation primes, and earlier-stage primes that do not divide the current L.

**ab = 1 signs.**
- A < N ⇔ Dy/(Cx) > F/C + 1/x.
- B < M ⇔ Dy/(Cx) < D/G − D²/(GCx).
- F/C < a < D/G holds because F/C < a and G/D < b = 1/a. So the strict margins work for large x.

If x were not an exception, then M | N − A with 0 < N − A = o(N) = o(M), since N/M → a. That is impossible eventually. The same argument works for y.

**PNT in progressions.** At each stage only a fixed modulus Q = L·∏C·∏D and fixed classes are needed, with y/x in a fixed open interval. The standard PNT in arithmetic progressions for fixed modulus suffices, and no uniformity in L is needed. The cited lecture-note PDF is a secondary source, which I did not open. The fact itself is classical (de la Vallée Poussin).

**Scheduling and necessity.**
- Freezing membership at the primes of each processed L, and never adding them later, makes membership at l final once l divides some processed L.
- A request built from a compatible final tuple is processed after that point, so it is compatible and succeeds.
- Each (k!, tuple mod k!) recurs, which gives a convergent subsequence.
- Substituted requests produce outputs that still satisfy the necessary conditions, so they add no cluster points outside the product set.
- Necessity holds because l·Z_l^× and Z_l^× are closed, and each fixed l stops being max P_k.

There is no circularity: U and V do not depend on the target tuple.

**Closing remark.** It is correct. Suppose P_n → m ∈ Z_2^×. Then p_n = P_n/P_{n−1} → 1. Since A_n = p_nA_{n−1} + P_{n−1}, convergence of A_n would force 0 = lim(A_n − p_nA_{n−1}) = m ≠ 0. Equivalently, the increments 1/p_n of s_n tend to 1. The remark can be stronger: it holds in every Z_l for any nonzero limit, not only for 2-adic units.

## Gaps and fixes

1. **"Single strictly increasing chain" must mean the stage-end sequence.** As written, "chain" could be read as adding one prime at a time. In that reading the "exactly" claim fails. Counterexample mechanism: let l ∈ U and take a state with A ≡ N (mod l). Adjoining one fresh left prime p ≢ 1 (mod l) gives A′ = pA + M ≡ pA ≢ N (mod l), with N unchanged. The mass and interpolation steps adjoin such primes at infinitely many stages. The intermediate states then have A ≢ N (mod l) infinitely often, and since that is a clopen condition, they produce cluster points outside L_l.
   *Fix:* state that the chain is the sequence (P_k, Q_k) of stage ends, each step adjoining a finite block, and that "added stage" means a stage end. The closing remark already shows the author knows this, but the theorem statement must say it.
2. **"Largest" must be specified.** State that x_k > max(P_{k−1} ∪ interpolation and mass primes of stage k) and likewise for y_k. Also require x_k ≠ y_k, which is trivial given PNT in progressions, but necessary for disjointness. The proof gives both ("arbitrarily large"), but the exception clause in the statement depends on them.
3. **The COMPUTED line is narrow.** It tests only C ∈ {l, 1} with F ∈ {1, 0}, that is c = 1, at prime-power moduli. That does not test the role of F ≡ c (mod l) for c ≠ 1, or CRT across composite L. It is a check of the formula, not of the stage. *Fix:* cite the wider checks below, or reword.
4. **The "Quick kills" bullets are not part of the theorem and are not refereed here.** The parity bullet ("trace of the square … modulo two") is too terse to verify as written. Either label it HEURISTIC or expand it.
5. **Minor wording.**
   - The theorem says "One can keep A<N and B<M throughout the added stages". Make that "at every stage end k ≥ 1".
   - In the closing remark, "unordered infinite product" is misleading, because the argument is about the partial products of any one enumeration. Say "a prime-by-prime chain, in any order". Optionally note that the remark holds at every l for every nonzero l-adic limit.
   - The theorem uses "N/M tends to a" for all a, b. This is a design choice that only matters when ab = 1; say so.
6. **Status label.** The page says "PROVED (by hand, pending review)". After fixes 1 and 2 this is a correct PROVED result. It is not 'verified' in the lab's sense (no Lean). Its own framing of scope is accurate: a negative test, no existence claim.

## What I computed (COMPUTED; erdos-307 .venv python, nice -n 15, one process; script not shipped)

- **Interpolation image, full enumeration, 392 cases.** Moduli L ∈ {2, 4, 8, 16, 3, 9, 27, 5, 25, 7, 49, 12, 18, 24, 36, 60, 72, 90, 120, 180, 210, 360}. Supports were every subset of primes(L), together with extra outside primes from {∅, {11}, {11,13}, {17,19,23}}. F is the true derivative, so c ≠ 1 occurs. I enumerated all units u and all h mod L. In every case the image of (u, h) ↦ (Cu, u(F + Ch)) equals the predicted product-of-local-sets image exactly. 0 mismatches.
- **Lost-digit example.** C = 6, F = 5, mod 9, z = 3 gives w ∈ {1, 4, 7}, as claimed.
- **240 full stages run with actual primes:**
  - L ∈ {12, 36, 60, 72};
  - initial (P_0, Q_0) ∈ {({2},{3}), ({3,5},{2}), ({5},{7}), ({2,3},{5,7})}, so support primes divide L, including l = 2 at e = 2, 3;
  - 15 random compatible target quadruples each;
  - interpolation with one u-prime and k primes ≡ 1, then x by CRT (≡ 1 mod L, ≡ D/F mod p, ≡ G/C mod q), then y ≡ 1 prime near Cx/D.

  In all 240 stages:
  - (M, N, A, B) ≡ target (mod L);
  - A ≡ N (mod p) for every left prime except x;
  - B ≡ M (mod q) for every right prime except y.

  The mass-raising step and the real-ratio windows were not simulated (they are archimedean and standard).
