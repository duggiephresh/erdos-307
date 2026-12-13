# Referee report M4 (referee b): C107, C108, C109, C110

Reviews claims C107, C108, C109, C110 of section M (statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../anatomy/NOTE-4.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Source refereed: NOTE-4 §3.4–§4.5, rows in the CLAIMS file, items A14–A19 of
the review-items list. Date 2026-12-13. No other referee report was read.

Tools: PARI/GP 2.19.1 (`ellrank`, `ell2cover`, `elltors`, `ellanalyticrank`, `ellrootno`, `ellfromeqn`), and an
independent 2-isogeny Selmer program I wrote in Python (exhaustive p-adic local-solubility test of the quartics
N² = dM⁴ + aM²e² + (b/d)e⁴ at every bad prime and at ∞). Scratch scripts: `desc.py`, `iso.py`, `why.py`, `jac.gp`,
`fam.gp`, `rn.gp`, `s.gp` in the scratch folder (not shipped; the commands they ran are listed in §5).
`anatomy/ec.gp` was rerun: output identical to `ec.out` except for the PARI stack-size warning line.

| Claim | Verdict |
|---|---|
| C107 | **REJECT** as a proved claim (no proof in the repository); the two witnesses are correct as stated |
| C108 | **ACCEPT WITH FIXES** (wording only) |
| C109 | **ACCEPT WITH FIXES** (say "prime"; state p ≠ q in the diamond) |
| C110 | **ACCEPT WITH FIXES**: the reduction, the Jacobian for all c, the counts and the family are all correct. A19's family descent is reproduced below, but it must go through a *different* 2-isogeny than the curve's own one. Smaller fixes: the label at p = 29, the count 13 vs 14, one sentence of §4.3 |

---

## C107: simultaneous local approximation (NOTE-4 §3.4; item A14)

**Verdict: REJECT as PROOF-UNREFEREED (sketch). Downgrade to "announced, proof not in repository" (or HEURISTIC/OPEN)
until the sketch is shipped.**

1. **There is no proof to referee.** §3.4 has only the statement and two witnesses. The sketch, the step its author
   flagged (the coprimality adjustment and the arbitrary-L version) and the large-sieve input are not in NOTE-4 and
   not anywhere in the release. The only other trace in the project is a summary line in
   the internal summary note item 3, which repeats the statement with "proof sketch; needs
   referee". A1/A14 asks a referee to check "a sketch with a flagged step", but the sketch was never written into the
   repository. So the label PROOF-UNREFEREED (sketch) overstates what exists: no step can be checked, flagged or not.
2. **The statement is not precise enough to certify even with a proof.** It does not define "target masses", "near",
   "every quadratic-residue condition on the support", or "every exact support-prime congruence". E_P and E_Q are
   defined only implicitly, by the witnesses (E_P = M′ − N − jM, E_Q = N′ − M + jN). The quantifiers are also
   missing: is L fixed before the masses? Does "near" mean a multiplicative 1 + ε? Are the exceptional primes allowed to
   depend on L? The conclusion "no non-existence proof built only from congruences and reciprocity … can succeed" is a
   meta-statement, not a theorem. It needs a formal class of "congruence proofs" before it can be claimed.
3. **The large-sieve citation.** arXiv:2505.09637 (Liu, explicit quadratic large sieve, eq. (10) = Heath-Brown
   Thm 1) has been read elsewhere in the project, for a different argument
   (an internal working folder). That does not help here, because the step of C107 that uses it is not available.
4. **What I certify (EXACT, recomputed):**
   - P = {2, 2003}, Q = {5, 401}: M′ = 2005 = N, so E_P = 0 (j = 0). E_Q = 406 − 4006 = −3600.
     ((T/ℓ)/ℓ) = 1 for ℓ = 5, 401, 2003. The support congruences M/ℓ ≡ N (mod ℓ) hold for ℓ | M. N/ℓ ≡ M (mod ℓ) holds
     at ℓ = 5 and fails only at ℓ = 401.
   - P = {2, 3, 5, 59}, Q = {89}: M′ = 1859 = N + M, so E_P = 0 (j = 1). E_Q = −1680. All Legendre conditions hold
     (ℓ = 3, 5, 59, 89), and the only failing support congruence is at ℓ = 89.
   These match the Dickson-shape "one exceptional prime". They are small illustrations, not evidence for the
   general theorem: they say nothing about arbitrary L or about prescribed masses.
5. **Fix.** Either ship the sketch as a numbered argument with the flagged step marked, a precise statement
   (quantifiers, definitions of E_P, E_Q, "near", and the list of conditions), and the exact form of the large-sieve
   input used; or reclassify C107 as an announced result (author's sketch not in repository) and keep only the
   witnesses as EXACT. The downstream uses ("congruence/reciprocity versions DEAD", block-sweep K2) should then cite it
   as heuristic guidance, not as a theorem.

---

## C108: reciprocity is blind to the split (NOTE-4 §3.5; item A15)

**Verdict: ACCEPT WITH FIXES (wording).**

Proof checked. For odd ℓ | T, T′ = Σ_{p|T} T/p ≡ T/ℓ (mod ℓ), because every other term contains ℓ, and 2T ≡ 0. So
T′ ± 2T ≡ T/ℓ ≢ 0 (mod ℓ), as T is squarefree. Stronger than stated: since T′ ± 2T is an ℓ-adic unit and ℓ is odd, Hensel
shows that "T′ ± 2T is a square in ℤ_ℓ" is *exactly* ((T/ℓ)/ℓ) = 1. So the gate's full ℓ-adic content at odd
ℓ | T depends on S alone. (The split-level congruences A ≡ N (mod ℓ) for ℓ | M, i.e. M/ℓ ≡ N, and B ≡ M (mod ℓ) for
ℓ | N, are also j-free modulo ℓ. They imply the Legendre condition: T/ℓ ≡ N² or M² (mod ℓ).)

**Certified statement:** for every odd prime ℓ | T, each of T′ + 2T and T′ − 2T is a square in ℤ_ℓ if and only if
((T/ℓ)/ℓ) = 1. This condition depends only on S, so it is the same for every split and every j.

Gaps / fixes:
- The clause "no Legendre-symbol condition at those primes detects j" is informal. It is true only for the conditions
  coming from the gate equations modulo ℓ (equivalently ℓ-adically), and the statement should say exactly that.
  Conditions modulo ℓ² at the same primes *do* see j: for ℓ | M, A ≡ M/ℓ + ℓ·(…) and N + jM ≡ N + jℓ(M/ℓ) (mod ℓ²).
  So "at the primes of the support" must not be read as "any arithmetic condition at those primes".
- NOTE-4 §3.5's last sentence says "at the primes of the support" without "odd". At ℓ = 2, §2.2 gives a congruence
  (j ≡ T − Σ_Q q (mod 8)) that **does** detect j's parity. Add "odd" there, and note the contrast with §2.2.
- The product "is a reciprocity identity in which j does not appear" is trivially true, because no factor involves j.
  Say so rather than presenting it as a separate fact.

---

## C109: no chaining of gates (NOTE-4 §§4.1–4.2; items A16, A17)

**Verdict: ACCEPT WITH FIXES (statement hygiene only; the mathematics is correct).**

4.1 checked line by line:
- U odd: M, N odd, so U′ = M² + N² ≡ 2 (mod 8). Then (pU)′ = pU′ + U is odd, but pU is odd and needs (pU)′ ≡ 2 (mod 8).
  Contradiction. ✓
- U = 2u: the even factor is 2·odd (squarefree), so U′ ≡ 4 + 1 = 5 (mod 8), and likewise (pU)′ ≡ 5. Then 5p ≡ 5 − 2u,
  so p ≡ 1 − 2u (mod 8): 7 if u ≡ 1 (mod 4), 3 if u ≡ 3 (mod 4). Hence p ≡ 3 (mod 4). ✓
- At odd ℓ | U: U′ ≡ (the cofactor not divisible by ℓ)², a nonzero square, and (pU)′ ≡ pU′ (mod ℓ) is also a nonzero
  square. Hence (p/ℓ) = 1. ✓

4.2 checked: 4.1 on (U, pU), (U, qU) gives p ≡ q ≡ 3 (mod 4). On (qU, pqU) it gives (p/q) = 1, and on (pU, pqU) it gives
(q/p) = 1, contradicting reciprocity. The hypotheses of 4.1 hold in each case (p ∤ qU, q ∤ pU). ✓ The "transitive
tournament" remark also follows.

Fixes:
- The row says "p odd, p ∤ U". It must say **p an odd prime**: the step (pU)′ = pU′ + U uses p′ = 1.
- The second sentence needs "p ≠ q odd primes not dividing U".
- Remark, not an error: no gate support is known (none below 60 primes, per review-items list A5). The theorem may be
  vacuous, which the row could say.

---

## C110: deletion curves (NOTE-4 §§4.3–4.5; items A18, A19)

**Verdict: ACCEPT WITH FIXES.** Everything claimed is true. A18's gap is closed below for all c, and A19's family
descent is reproduced below as a complete argument. Several labels and one sentence need correcting.

### (a) Reduction to the quartic (4.1): correct
Deleting primes with reciprocal sum c from a gate support S with X = M/N gives Σ_{S′} 1/p = X + 1/X − c. If S′ is a gate
with ratio Y, then (X + 1/X − c)² − 4 = (Y − 1/Y)² is a rational square. Multiplying by X² gives
W² = (X² − cX + 1)² − 4X² = (X² − (c+2)X + 1)(X² − (c−2)X + 1). ✓ The quartic is squarefree for c ∉ {0, ±4}: the
factors have discriminants c(c ± 4), and any common root would have to be X = 0, which is not a root.

### (b) Jacobian = E_c for **all** c (A18): now proved, not just checked at eight values
The quartic is x⁴ − 2cx³ + (c² − 2)x² − 2cx + 1. Its classical invariants are I = c⁴ − 16c² + 16 and
J = (c² − 8)(c⁴ − 16c² − 8) (up to the normalisation used). The Jacobian y² = x³ − 27Ix − 27J has
c₄ = 1296·I and c₆ = 23328·J. For E_c: V² = X³ + (c² − 8)X² + 16X, symbolically in ℚ(c),
c₄(E_c) = (1/3)⁴·1296 I and c₆(E_c) = (1/3)⁶·23328 J. So the two curves are isomorphic over ℚ(c) with u = 1/3, and
hence over ℚ at every specialisation c ∉ {0, ±4} (disc E_c = 2¹²·c²(c − 4)(c + 4)). Independently, `ellfromeqn` on the
generic quartic returns a model with c₄, c₆ identical to E_c's. **Fix:** replace "equal reduced minimal models at
eight values of c" by this identity (two lines; script `jac.gp` above), and keep [4.2] as a spot check.

Point count: the quartic has the rational point (0, 1), so the smooth projective model C ≅ E_c over ℚ. Its monic
leading coefficient gives exactly two rational points at infinity. So #C(ℚ) = #E_c(ℚ), and if #E_c(ℚ) = 4 the
rational points are (0, ±1) and ∞±, all with X ∈ {0, ∞}. ✓ For c = 1/2, the eight points are these four plus X = −1
(two points, W = ±3/2), X = 2 and X = 1/2 (W = 0). That is exactly eight, matching ℤ/8, so the list in §4.3 is complete.
X = 2 forces M = 2, N = 1, S = {2}, S′ = ∅, neither of which is a gate. ✓

### (c) Computed ranks and torsion: reproduced, but one label is wrong
- `ec.gp` reruns identically. `elltors` is rigorous. ✓
- Cross-check, L(E,1) ≠ 0 (`ellanalyticrank`), for all 5 depth-1 and 8 depth-2 rank-0 curves and all 13 family
  members. L(1/53) = 0.127, L(1/977-member) = 0.0099, the rest larger. With Kolyvagin/Gross–Zagier this independently
  gives rank 0, modulo the numerics.
- **Label error at p = 29:** E_{1/29} has `ellrank` = [0, 0, 2] and a 2-Selmer basis of size 3 (`ell2cover`). A plain
  2-descent bounds the rank by **2**, not 0. PARI reaches 0 only by computing a nontrivial Sha[2] of order 4 (the
  Cassels–Tate pairing / higher descent). That is still unconditional, but "ellrank upper bound 0 is an unconditional
  2-descent" is false for p = 29. **Fix:** say "PARI ellrank (2-descent plus Cassels–Tate pairing); for p = 29,
  Sha(E)[2] ≅ (ℤ/2)² is used", and cite L(E,1) ≠ 0 as a cross-check. All other rank-0 curves listed have trivial
  2-Selmer beyond torsion (s = 0).
- **Sentence error in §4.3:** "the curve adds the rank-0 primes p ≡ 3 (mod 4)". Among p ≤ 59 the rank-0 primes are
  2, 5, 17, 29, 53, and none is ≡ 3 (mod 4). The depth-1 statements below 60 add **only p = 2**, which 4.1 cannot reach
  because it needs p odd. The added p ≡ 3 (mod 4) primes come only from the family (563, 683, 743, 827, 1607, …).

### (d) Root numbers: reproduced and extended
W(E_{1/p}) = (−1)^{ω₁(16p² − 1)} has 0 mismatches on all 429 odd primes p ≤ 3000, and it also holds at p = 2. The
formula is EXACT as a finite check, with no proof given (none is claimed). ✓

### (e) The family (A19): the descent is reproduced, but **not** on E_{1/p}'s own 2-isogeny

**Finding: the obvious 2-isogeny descent cannot work.** Write E = E_{1/p} as y² = x(x² + ax + b) with a = 1 − 8p²,
b = 16p⁴, and let E′: y² = x(x² − 2ax + a² − 4b) be its 2-isogenous curve. For **every** odd p, d = p lies in the
Selmer group on E's side:
- at p: p ∤ e and N ≡ ±Me (mod p);
- at 2: x = 2t, t odd gives 4(4pt⁴ + (1 − 8p²)t² + 4p³) with inner value ≡ 1 (mod 8);
- at ∞: the leading coefficient p > 0.

But the image of E(ℚ)_tors there is {1}, because (0,0) and the 4-torsion points (4p², ±4p²) have square x. My program
gives |Sel| = 2 and 8 on the two sides for every family member below 2000, i.e. a rank bound of **2**. This is a
genuine Sha[φ]/Sha[ψ] phenomenon, not a rank. **If the unshipped sketch used this isogeny, it was wrong.**

**A descent that does work (complete proof, odd family members).** Write R = 4p − 1 = r and S = 4p + 1 = 3s, with r, s
prime and p odd. Then r ≡ 3 (mod 8), s ≡ 7 (mod 8), and 3, r, s are distinct, so RS = 3rs is squarefree. E′ is
y² = x(x − 1)(x + 16p² − 1). Translating x ↦ x + 1 gives

  E₁: y² = x(x² + (16p² + 1)x + 16p²),  with 2-isogenous  Ē₁: y² = x(x − R²)(x − S²),

and rank E = rank E′ = rank E₁. Use Silverman–Tate's 2^r = |α(E₁)|·|ᾱ(Ē₁)|/4.
- α(E₁) ⊆ {±1, ±2, ±p, ±2p}. Torsion gives −1 = α(−1,0), p = α(4p, ·) and −p = α(−4p, ·). The classes ±2 and ±2p are not
  2-adically soluble. Take (M, e) primitive in ℤ₂ with M odd, e odd: then N² ≡ 2 + 1 ≡ 3, 2p + 1 ≡ 3 or 7, −2 + 1 ≡ 7, or
  −2p + 1 ≡ 3 or 7 (mod 8). The cases with e even or M even give odd valuation or a unit part ≡ 3 (mod 8). Checked
  exhaustively by the program. So |α(E₁)| = 4.
- ᾱ(Ē₁): candidates are d = ± products of {3, r, s}. Negative d fail at ∞: all three coefficients are negative because
  −(R² + S²) < 0. For positive d ≠ 1, pick ℓ ∈ {3, r, s} with ℓ | d. Then ℓ divides exactly one of R, S, and exactly
  once. The quartic factors as dN² = (dM² − R²e²)(dM² − S²e²). In every case (ℓ ∤ Me; ℓ | e; ℓ | M), either the
  valuations have the wrong parity or one reduces to N² ≡ −(MSe)² (resp. −(MRe)²) (mod ℓ). That is impossible since
  ℓ ≡ 3 (mod 4). So ᾱ(Ē₁) = {1}.
- Hence 2^r ≤ 4·1/4 = 1, so r = 0. ∎

The argument actually needs only this: p odd, and 16p² − 1 squarefree with every prime factor ≡ 3 (mod 4). That is
exactly the ω₁ = 0 case of §4.4. Computational confirmation:
- the program finds Sel(E₁) = {±1, ±p} and Sel(Ē₁) = {1} for all 47 odd family members below 20,000, and the killing
  places (r, s, 3, 2) match the hand argument;
- `ellrank` upper bound 0 for all 107 family members p ≤ 60,000;
- the generalised condition (ω₁ = 0, squarefree) holds for 31 odd p ≤ 5000, all with `ellrank` upper bound 0.

**Fixes for (e):**
1. Ship this descent, naming the isogeny E₁ → Ē₁, and relabel the family claim PROVED (pending a second referee) rather
   than "sketch, not reproduced".
2. **Count:** p = 2 satisfies the stated conditions (2 ≡ 2 (mod 3); 7 and 9/3 = 3 are prime), so there are **14**
   primes ≤ 2000, not 13. Either say "odd primes" (the proof needs p odd, since 63 is not squarefree) or list 2, which
   has rank 0 by computation.
3. "p ≡ 2 (mod 3)" is implied by "(4p + 1)/3 is an integer" and can be dropped or marked as automatic.
4. The infinitude needs the prime k-tuples conjecture for the three linear forms p, 4p − 1, (4p + 1)/3. Calling this
   "Dickson's conjecture" is fine.

### Certified statement for C110
For c ∉ {0, ±4}, the curve (4.1) is ℚ-isomorphic to E_c. If #E_c(ℚ) = 4, every rational point has X ∈ {0, ∞}, so no gate
support stays a gate after deleting primes with reciprocal sum c. #E_c(ℚ) = 4 for c = 1/p, p ∈ {5, 17, 29, 53}, and for
the eight depth-2 pairs listed. For c = 1/2 it is 8, and the extra points are degenerate. These are unconditional: PARI
2-descent, with Cassels–Tate needed at p = 29, plus L(E,1) ≠ 0 as a cross-check. The root-number formula holds for odd
p ≤ 3000. **For every odd prime p with 4p − 1 and (4p + 1)/3 prime (more generally, 16p² − 1 squarefree with all
prime factors ≡ 3 (mod 4)), E_{1/p} has rank 0 and torsion ℤ/4.** The proof is by 2-isogeny descent on the isogenous
pair E₁ → Ē₁ above. (Torsion ℤ/4 for all such p is not proved here. It was computed for the listed p, and it holds
generically since E_c always has (4, ±4c) of order 4. An exact torsion of order 4 for all p needs a short argument,
e.g. reduction at two small good primes.)

---

## 5. What I computed (reproducible)
- `gp -q anatomy/ec.gp`: identical to `ec.out` apart from the stack warning.
- Symbolic invariants of the quartic against c₄, c₆ of E_c over ℚ(c) (ratio 1/81, 1/729); `ellfromeqn` generic check.
- `ellrank` + `ell2cover` + `elltors` + `ellanalyticrank` for all curves named in C110; `ellrank` for 107 family
  members ≤ 60,000 and 31 generalised members ≤ 5000; `ellrootno` against the ω₁ formula for odd p ≤ 3000.
- Independent Python 2-isogeny Selmer computation (exhaustive p-adic solubility) for all three 2-isogenies of E′,
  p ≤ 59 and family members ≤ 20,000. One bug in my own real-place test (a sign) was found and fixed before the
  results quoted here. All quoted results are post-fix and agree with PARI wherever PARI gives the same quantity.
- C107 witnesses: E_P, E_Q, Legendre conditions and support congruences recomputed with exact integers.
