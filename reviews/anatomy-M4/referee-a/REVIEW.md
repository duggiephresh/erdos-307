# Referee report M4 (referee A): C107, C108, C109, C110

Reviews claims C107, C108, C109, C110 of section M (statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../anatomy/NOTE-4.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Source: NOTE-4 §3.4–§4.5; rows in the CLAIMS file; items A14–A19 of the review-items list.
Date: 2026-12-13. PARI/GP 2.19.1. No other referee report read.

## Summary

| Claim | Verdict | Most serious issue |
|---|---|---|
| C107 (§3.4) | **REJECT as a proved statement** (keep only the two witnesses as EXACT) | No proof exists in the repository. The only text is a four-line summary of an outside sketch (the internal summary note item 3). Its author flagged two steps, and the statement uses terms that are never defined. |
| C108 (§3.5) | **ACCEPT WITH FIXES** | The core congruence is correct and trivial. The sentence about a "reciprocity identity" product is not proved in the note, and "no Legendre condition detects j" must be limited to conditions mod ℓ. |
| C109 (§§4.1–4.2) | **ACCEPT** (minor wording fixes) | The diamond statement in the row leaves out its hypotheses (p ≠ q, both odd, neither dividing U). |
| C110 (§§4.3–4.5) | **ACCEPT WITH FIXES** | (i) Rank 0 at p = 29 is **not** a 2-descent result: the 2-isogeny bound there is 2 and PARI closes it only with the Cassels-pairing term (s = 2). (ii) The family proof (A19) is now reproduced, with one invalid step in the draft sketch replaced. (iii) A18 is now proved for all c, not just at eight values. (iv) The family hypotheses include p = 2 literally, and the proof does not cover it. |

---

## C107: Simultaneous local approximation (§3.4, item A14)

**VERDICT: REJECT as PROOF-UNREFEREED. Downgrade to an announced claim by an outside source with no written proof, or remove. The witnesses stay EXACT.**

What I looked for: the sketch itself. It is not in `NOTE-4.md`, which only describes the sketch. The only source in the repo is the internal summary note item 3, a summary by the drafter of a reply pasted from an outside source ("proof sketch; needs referee – the coprimality-adjustment step and the arbitrary-L version flagged by the draft itself; cites a quadratic large sieve arXiv:2505.09637, not checked"). A search for "simultaneous local", "coprimality" and "2505.09637" across the working folders finds no longer text. There is nothing to referee line by line.

Gaps:
1. **No proof in the repository.** Fix: obtain and commit the full sketch, or relabel the row as a claim that has not been verified (not PROOF-UNREFEREED).
2. **The statement is not well defined.**
   - "Target masses" and "near the target masses" have no definition.
   - E_P and E_Q are never defined in NOTE-4. §2.1 defines only E = A − N. The witnesses suggest E_P = A − N − jM and E_Q = B − M + jN.
   - The terms "every quadratic-residue condition on the support" and "every exact support-prime congruence" are undefined. Which congruences, and modulo which power of ℓ?
   - The quantifier order (L fixed first, then the masses?) and the meaning of "prime extensions" (of what start? on which side?) are unstated.

   Fix: state it precisely, e.g. "for every finite P₀ ∋ 2, Q₀, every L, every j ∈ {0,1} and every (μ_P, μ_Q) with …, there exist primes … such that …".
3. **The step flagged by its own author** (coprimality adjustment, the arbitrary-L version) and the **cited large-sieve input** (Liu, arXiv:2505.09637, eq. (10) = Heath-Brown 1995 Thm 1, which needs odd squarefree moduli). Neither has been checked against the use made of it. The round-3 referees in `north-star/ac/round3` checked that citation for a *different* claim (C103), not this one.
4. **The consequence drawn is a meta-claim, not a theorem.** "No non-existence proof built only from congruences and reciprocity at the primes of the support can succeed" is an informal conclusion. Fix: label it HEURISTIC/interpretation.
5. **The witnesses do not witness the theorem.** They show only E_P = 0 exactly, with E_Q ≠ 0. Their masses Σ1/p are 0.703 and 1.062, far from the gate window (2, 2.5), and neither is a gate (T′ ± 2T are not squares). They illustrate the easy half (one side exact) only. Fix: say so in the row.

What I can certify (COMPUTED, `wit.gp`; recomputed independently of `exact_checks.py`):
- P = {2, 2003}, Q = {5, 401}: A = M′ = 2005 = N, so E_P = 0 (j = 0). E_Q = B − M = 406 − 4006 = −3600. D = MN − AB = 7,218,000. ((T/ℓ)/ℓ) = +1 at ℓ = 5, 401, 2003. Not a gate.
- P = {2, 3, 5, 59}, Q = {89}: M′ = 1859 = N + M, so E_P = 0 (j = 1). E_Q = B − M + N = −1680. D = 155,671. ((T/ℓ)/ℓ) = +1 at all four odd ℓ. Not a gate.

Remark (PROVED here, could replace part of the local content of the sketch): if E_P = 0 then for ℓ ∈ P, T/ℓ = (M/ℓ)N ≡ A·N ≡ N² (mod ℓ), because A ≡ M/ℓ (mod ℓ) and A = N + jM ≡ N. So the Legendre conditions at the primes of P hold automatically once E_P = 0. Only the primes of Q carry a real condition.

## C108: Reciprocity is blind to the split (§3.5)

**VERDICT: ACCEPT WITH FIXES.**

Check: for odd ℓ | T (T squarefree), T′ = Σ_p T/p ≡ T/ℓ (mod ℓ), because every other term contains ℓ, and 2T ≡ 0. So T′ ± 2T ≡ T/ℓ ≢ 0 (mod ℓ), and the gate (both are squares) forces ((T/ℓ)/ℓ) = 1. Correct.

Gaps and fixes:
1. "Every split and every j yields the same conditions" is literally true but nearly vacuous. By §2.1 the gate split of S is unique, so j is a function of S. Fix: state the content precisely. "Reduced mod ℓ for ℓ | T, the gate equations and the shift identities (2.1) contain no j. For ℓ ∈ P, A = N + jM ≡ N (mod ℓ) gives M/ℓ ≡ N, so T/ℓ ≡ N² is automatically a square. For ℓ ∈ Q, likewise T/ℓ ≡ M²."
2. "No Legendre-symbol condition at those primes detects j" must be limited to **conditions mod ℓ**. Mod ℓ² the shift does appear: for ℓ ∈ P, A ≡ N + jM (mod ℓ²) with M ≢ 0 (mod ℓ²). So "exact support-prime congruences" (the vocabulary of C107) can see j. Fix: say "no condition modulo the primes ℓ | T (in particular no Legendre symbol)".
3. "Their product is a reciprocity identity in which j does not appear" is not proved in the note. The formula (−1)^{C(a,2)}(2/U)^δ = 1 from the source note is not reproduced either. Fix: delete the sentence or write the computation out.

Certifiable statement: *For squarefree T and odd ℓ | T, T′ ± 2T ≡ T/ℓ (mod ℓ). The gate's conditions modulo ℓ are exactly ((T/ℓ)/ℓ) = 1, a function of S alone, and mod ℓ the shift relations (2.1) reduce to M/ℓ ≡ N (ℓ ∈ P) and N/ℓ ≡ M (ℓ ∈ Q), in which j does not occur.*

## C109: No chaining of gates (§§4.1–4.2)

**VERDICT: ACCEPT** (PROVED; I re-derived every step).

4.1, step by step:
- U odd: M and N are both odd, so U′ = M² + N² ≡ 2 (mod 8). Then (pU)′ = pU′ + U is odd, but pU is odd and would need (pU)′ ≡ 2 (mod 8). Contradiction, so 2 | U.
- U = 2u: the even side is 2m with m odd (squarefree), so U′ = 4m² + n² ≡ 5 (mod 8), and likewise (pU)′ ≡ 5. That gives 5p + 2u ≡ 5 (mod 8):
  - u ≡ 1 (mod 4) gives 5p ≡ 3, so p ≡ 7 (mod 8);
  - u ≡ 3 (mod 4) gives 5p ≡ 7, so p ≡ 3 (mod 8).

  Both mod-8 values are correct, so p ≡ 3 (mod 4).
- Odd ℓ | U: U′ ≡ U/ℓ ≢ 0 is a square mod ℓ (by C108), and (pU)′ ≡ pU′ (mod ℓ) is a nonzero square. So (p/ℓ) = 1.

4.2: from (U, pU) and (U, qU), p ≡ q ≡ 3 (mod 4). From (qU, pqU) with ℓ = q, (p/q) = 1. From (pU, pqU), (q/p) = 1. Quadratic reciprocity for two primes ≡ 3 (mod 4) gives (p/q) = −(q/p). Contradiction. Correct. The tournament remark is also correct: along a tower U ⊂ p₁U ⊂ p₁p₂U ⊂ …, every later prime is a QR modulo every earlier one, and all are ≡ 3 (mod 4).

Fixes (wording only):
1. Row: give the diamond its hypotheses: "p ≠ q odd primes, neither dividing U".
2. Add a caveat that the statement may be vacuous at accessible sizes. A gate needs Σ1/p ≥ 2, so the support must contain at least about 60 primes. An exhaustive search over squarefree T ≤ 3·10⁶ (`gates.py`) found **no gate at all**, so there is no empirical sanity check of the chain theorem. That is expected and not an error.

## C110: Deletion curves (§§4.3–4.5, items A18, A19)

**VERDICT: ACCEPT WITH FIXES.**

### Reduction (PROVED, re-derived)
If S is a gate with ratio X, then T′/T = X + 1/X. Deleting primes with reciprocal sum c leaves the ratio-sum X + 1/X − c. If that remainder is a gate with ratio Y, then (X + 1/X − c)² − 4 = (Y − 1/Y)². Multiplying by X² gives (4.1). The factorisation is correct (and checked in `identities.py`).

Rational points:
- The quartic is squarefree iff c ∉ {0, ±4}. The two quadratic factors have discriminants c(c + 4) and c(c − 4), and no common root (their difference is 4X).
- The curve (4.1) has the rational points (0, ±1) and two rational points at infinity (leading coefficient 1).
- If #E_c(ℚ) = 4, those are all the points, and none has 1 < X < ∞. Correct.

### A18: Jacobian, now PROVED for all c
The quartic X⁴ − 2cX³ + (c² − 2)X² − 2cX + 1 has invariants:
- I = c⁴ − 16c² + 16;
- J = −2t³ + 48t² − 240t − 128, with t = c².

E_c has:
- c₄ = 16(c⁴ − 16c² + 16), so c₄ = 16I;
- c₆ = −64(t − 8)³ + 4608(t − 8), so c₆ = 32J.

So the classical Jacobian Y² = X³ − 27IX − 27J (with c₄ = 1296I and c₆ = 23328J) is E_c twisted by u = 3: 1296I = 3⁴c₄(E_c) and 23328J = 3⁶c₆(E_c). I checked this identically in ℚ(c) in gp (`run2.gp`: both differences are 0) and by hand. Since (4.1) has a rational point, it is isomorphic over ℚ to E_c for every rational c ∉ {0, ±4}. **Fix:** replace "equal reduced minimal models at eight values of c" with this identity. The eight-value check stays as a sanity check.

### Ranks and torsion at depth 1 and depth 2
I ran an independent 2-isogeny descent written for this report (`desc.gp`, appendix). For E: y² = x(x² + ax + b) and Ê: y² = x(x² − 2ax + a² − 4b), it tests exact ℓ-adic solubility of every homogeneous space N² = dM⁴ + aM²e² + (b/d)e⁴ at ∞, at 2 and at every prime dividing b(a² − 4b). No case was left undetermined. Integral model for c = u/v: a = u² − 8v², b = 16v⁴.

| Case | Sel^φ | #Sel^φ̂ | isogeny bound | PARI ellrank | status |
|---|---|---|---|---|---|
| c = 1/2 | {1, 2} | 2 | 0 | [0,0] | rank 0 certified |
| c = 1/5, 1/17, 1/53 | {1} | 4 | 0 | [0,0] | rank 0 certified |
| **c = 1/29** | {1, 29} | 8 | **2** | [0,0] with s = 2 | **not certified by 2-descent** (see below) |
| the 8 depth-2 pairs (2,5) (2,7) (2,11) (2,17) (2,19) (3,5) (3,11) (3,19) | {1} | 4 | 0 | [0,0] | rank 0 certified |

The isogeny bounds for the other p ≤ 59 match the stated ranks (bound 1 for rank 1, bound 2 for 13 and 31). Torsion (elltors) and `ec.gp` were re-run, and the output is byte-identical to `ec.out`. Torsion ℤ/4 is generated by (4, ±4c) on E_c, since 64 + 16(c² − 8) + 64 = 16c².

**Gap 1 (p = 29).** At c = 1/29 the 2-isogeny descent bounds the rank only by 2. ellrank returns [0, 0, s = 2]: the upper bound uses the 2-part of the Cassels–Tate pairing, detecting Ш[2] ⊇ (ℤ/2)², per the PARI documentation's "technical explanation". PARI documents C, T and s as computed unconditionally. I did not audit PARI's internals, and the claim row's description "2-descent, unconditional" is inaccurate for this case. An independent check: the conductor is 130065 = 3·5·13·23·29, L(E,1) = 1.69379 ≠ 0 numerically (lfun), and ellanalyticrank = 0. With Gross–Zagier–Kolyvagin and modularity, a certified L(E,1) ≠ 0 would give rank 0 unconditionally; the lfun value is numerical, not certified. **Fix:** in the row and in §4.3, write "rank 0 (2-isogeny descent for p = 2, 5, 17, 53; for p = 29 PARI's 2-descent plus the Cassels pairing, s = 2, with L(E,1) ≈ 1.694 ≠ 0 as a cross-check)".

**Gap 2 (p = 2 torsion wording).** "X = 2, 1/2 give the support {2}, which is degenerate" is wrong in the details, though the conclusion holds. Those points have W = 0. That would force the remaining support to have ratio Y with Y + 1/Y = 2, so Y = 1, i.e. M = N for a coprime split, which only the empty support has. The empty support has Σ1/p = 0 ≠ 2. So no gate arises; there is no "support {2}". **Fix:** reword it this way.

**Gap 3 (what the curve adds).** "The curve adds the rank-0 primes p ≡ 3 (mod 4)" is misleading. Among p ≤ 59 the odd rank-0 primes 5, 17, 29, 53 are all ≡ 1 (mod 4) and already excluded by 4.1. At depth 1 below 60 the curve adds **only p = 2**, which 4.1 does not cover. The primes ≡ 3 (mod 4) come only from the family (563, 683, 743, 827, 1607). **Fix:** say this.

### Root numbers (§4.4)
Re-run: 77 odd p ≤ 400, 0 mismatches. This is COMPUTED only; no proof is claimed. Correctly labelled.

### A19: the rank-0 family (§4.5), REPRODUCED. It can be upgraded to PROVED (refereed once) after the fixes below.

The sketch is the one in the elliptic-curve source note (§2). I re-derived it and replaced one invalid step.

Setup: E = E_{1/p} has integral model y² = x(x² + ax + b) with a = 1 − 8p², b = 16p⁴. Its 2-isogenous curve is Ê: y² = x(x² + (16p² − 2)x + 1 − 16p²) = x(x − 1)(x + 16p² − 1). Then 2^rank = |α(E(ℚ))|·|α̂(Ê(ℚ))|/4.

**Theorem (PROVED here).** Let p be an **odd** prime with p ≡ 2 (mod 3), q₁ = 4p − 1 prime and q₂ = (4p + 1)/3 prime. Then rank E_{1/p}(ℚ) = 0.

*Proof.*

**(a) Sel^φ(E) = {1}.**
- The classes are squarefree d | b, so d ∈ {±1, ±2, ±p, ±2p}.
- d < 0 is impossible over ℝ, since all three coefficients d, a, b/d are negative.
- d = 2 and d = 2p are impossible over ℚ₂. I checked this by hand for every odd p:
  - for d = 2, M and e odd gives F ≡ 3 (mod 8); M = 2m gives v₂ = 2 with unit ≡ 3 (mod 4), or v₂ = 3; e = 2f gives v₂ = 1;
  - for d = 2p, M and e odd gives F ≡ 2p + 1 ∈ {3, 7} (mod 8), and the other cases are the same as for d = 2.
- **The draft's reason ("good reduction at 2 ⇒ v₂(d) even") is not a valid argument:** at the residue characteristic the local Kummer image need not be unramified. Replace it with this direct check.
- d = p is impossible over ℚ₃. The identity w² = p(u² − v²)² + (4p + 1)((1 − 2p)u²v² + p(4p − 1)v⁴) holds; I verified it by expanding. Since (p/3) = (2/3) = −1, mod 3 we get w ≡ 0 and u² ≡ v² ≢ 0. The second bracket is then ≡ v⁴(4p² − 3p + 1) ≡ 2v⁴ ≢ 0 (mod 3). So the second term has v₃ = v₃(4p + 1) = 1 (because q₂ ≠ 3, as p ≠ 2), while the first has v₃ ≥ 2. Hence v₃(w²) = 1, which is impossible. (The cases u = ±v and v ≡ 0 are covered.)

**(b) Sel^φ̂(Ê) = {1, 4p + 1, 1 − 4p, 1 − 16p²} = α̂(Ê(ℚ)_tors).**
- The classes are squarefree divisors of b′ = 1 − 16p² = −3q₁q₂. This b′ is squarefree because 3, q₁ and q₂ are distinct primes.
- The point (1, 0) is 2R for R rational, since 1 − 0 = 1 and 1 − (1 − 16p²) = 16p² are squares, with x(R) = 1 ± 4p. So 4p + 1 and 1 − 4p lie in the image.
- The cosets of this subgroup of order 4 are represented by 1, −1, 3, −3.
- Identity: D·W² = X(X + 16p²V²) with X = DU² − V², checked by expanding.
- If D ≡ 3 (mod 4), every primitive (U, V) has v₂(X) ≤ 1, so 1 + 16p²V²/X ≡ 1 (mod 8) is a 2-adic square. That forces D to be a 2-adic square, which is impossible. This kills −1 and 3.
- D = −3: (−3/p) = (p/3) = −1 forces X ≢ 0 (mod p), so D ≡ (X/W)² is a square mod p. Contradiction.

**(c)** So 2^rank ≤ 1·4/4 = 1. ∎

Computed confirmation with my descent code:
- All 13 members below 2000 give Sel^φ = {1} and Sel^φ̂ = {1, 4p + 1, 1 − 4p, 1 − 16p²}.
- All **64 members 3 ≤ p < 30000** give isogeny bound 0, with no failures.

Fixes:
1. Add "p odd" to the hypotheses. p = 2 satisfies them literally (7 and 3 are prime), but the proof fails there (4p + 1 = 9, b′ = −63 not squarefree). Rank 0 at p = 2 holds by the descent above, so the statement is still true; only the proof needs the case split.
2. Replace the draft's "good reduction at 2" step with the ℚ₂ computation above.
3. Infinitude: the triple (6k + 5, 24k + 19, 8k + 7) is admissible (I checked the product mod 2 and mod 3). Its infinitude is the prime k-tuples / Dickson conjecture. Correctly stated as conditional.

### Certifiable statement for C110
*For gate S ∋ p with ratio X and deletion sum c ∉ {0, ±4}: if S minus the deleted primes is a gate, then (4.1) has a rational point with 1 < X < ∞. (4.1) ≅ E_c over ℚ (proved for all c). #E_c(ℚ) is finite with only the four trivial points of (4.1) for:*
- *c = 1/p, p ∈ {2, 5, 17, 53} (2-isogeny descent, certified here; p = 2 with ℤ/8 torsion, whose extra points give no gate);*
- *c = 1/29 (PARI 2-descent with Cassels pairing; L(E,1) ≈ 1.694);*
- *c = 1/p + 1/q for the 8 listed pairs (certified here);*
- *c = 1/p for every odd p in the family (PROVED above).*

*Root-number formula and the 13 members: COMPUTED, reproduced.*

## What I computed (scripts in scratch folder, not shipped)
- `ec.gp` re-run: output identical to `ec.out`.
- `desc.gp` + `run1.gp`: 2-isogeny Selmer groups for the 13 family members, all p ≤ 59 and the 8 depth-2 pairs.
- `run2.gp`: family 3 ≤ p < 30000 (64 members, all bound 0); p = 2; the symbolic Jacobian identity (both differences are 0 in ℚ[c]).
- `p29.gp`: conductor, ellrank [0,0,2], ellanalyticrank 0, L(E,1) = 1.69379.
- `wit.gp`: the C107 witnesses (E_P, E_Q, D, gate test, Legendre symbols).
- `gates.py`: exhaustive gate search for T ≤ 3·10⁶ (none exist).

### Appendix: the descent code (`desc.gp`), so the A19 check can be reproduced
```
sqdet(z,l,k)={my(v,u,need); if(z==0,return(-1)); v=valuation(z,l); u=z/l^v; need=if(l==2,3,1);
  if(v+need>k,return(-1)); if(v%2,return(0)); if(l==2,return(u%8==1),return(kronecker(u,l)==1));}
node(F,x0,k,l,K)={my(z,s,und=0,r); z=subst(F,'x,x0); s=sqdet(z,l,k); if(s>=0,return(s)); if(k>=K,return(-1));
  for(t=0,l-1,r=node(F,x0+t*l^k,k+1,l,K); if(r==1,return(1)); if(r==-1,und=1)); if(und,-1,0);}
locsol(d,a,b,l,K=14)={my(F1,F2,r1,r2); F1=d*'x^4+a*'x^2+b/d; F2=d+a*l^2*'x^2+(b/d)*l^4*'x^4;
  r1=node(F1,0,0,l,K); if(r1==1,return(1)); r2=node(F2,0,0,l,K); if(r2==1,return(1)); if(r1==-1||r2==-1,-1,0);}
realsol(d,a,b)=(d>0||b/d>0||(a^2-4*b>0&&a>0));
selmer(a,b)={my(S,res=List(),bad,d,ok,r); S=concat([-1],factor(abs(b))[,1]~);
  bad=Set(concat([2],factor(abs(b*(a^2-4*b)))[,1]~));
  forvec(e=vector(#S,i,[0,1]), d=prod(i=1,#S,S[i]^e[i]); ok=realsol(d,a,b);
    if(ok,for(i=1,#bad,r=locsol(d,a,b,bad[i]); if(r==0,ok=0;break); if(r==-1,print("UNDETERMINED ",d," ",bad[i]))));
    if(ok,listput(res,d))); Vec(res);}
isobound(a,b)={my(S1,S2); S1=selmer(a,b); S2=selmer(-2*a,a^2-4*b); [S1,S2,valuation(#S1*#S2,2)-2];}
\\ E_{u/v}: isobound(u^2-8*v^2, 16*v^4)
```
