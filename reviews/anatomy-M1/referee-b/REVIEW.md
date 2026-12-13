# Referee report M1 (referee b): C99, C100, C101

Reviews claims C99, C100, C101 of section M (statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../anatomy/NOTE-4.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Scope: NOTE-4 §1.1–§2.3, rows C99–C101 in the CLAIMS rows, items A1–A6 of the review-items list.
Every step was re-derived by hand. I also re-ran the shipped checks and wrote my own independent checks (scripts in the
scratch folder. They are not shipped, and their logic is described below).

Notation as in NOTE-4: M = ∏P, A = M Σ_P 1/p, N = ∏Q, B = N Σ_Q 1/q, T = MN, T′ = AN + BM, D = MN − AB,
s = A/M, t = B/N. Two basic facts are used throughout. For p ∈ P, A ≡ M/p ≢ 0 (mod p). For q ∈ Q, B ≢ 0 (mod q).

## Summary

| Claim | Verdict |
|---|---|
| C99 | ACCEPT WITH FIXES (one false parenthetical in §1.1, plus redundant hypotheses) |
| C100 | ACCEPT as the row is worded. NOTE-4 §2.2 needs one fix: its "equivalent to" sentence is false as written |
| C101 | ACCEPT |

## C99: closing condition (A1–A3)

**§1.1 identity (A1).** The child has M′ = Mp, A′ = Ap + M, N′ = Nq, B′ = Bq + N. Then
d = MNpq − (Ap + M)(Bq + N) = Dpq − ANp − MBq − MN. ✓

Expanding (Dp − MB)(Dq − AN) gives D²pq − DANp − DMBq + ABMN. Expanding T² + Dd gives
D²pq − DANp − DMBq − DMN + M²N². These agree because ABMN = MN(MN − D). ✓

A useful reading: Dp − MB is the gap D(P ∪ {p}, Q), and Dq − AN is the gap D(P, Q ∪ {q}). So
T² + Dd = D(P+p, Q) · D(P, Q+q).

**Gap 1: the sign remark is false.** NOTE-4 says "a parent has at most 2τ(T² + Dd) landings at d (the two factors have the
same sign)". The two factors can have opposite signs, which makes T² + Dd negative. Counterexample (computed, and checked
directly from the child's frame):

- P = {3, 5, 7}, Q = {the 63 primes 11, …, 331}. Here D > 0.
- Append p = 2 to P and q = 337 to Q.
- Then Dp − MB < 0 and Dq − AN > 0, so T² + Dd < 0 (and d < 0).

Opposite signs occur exactly when D > 0, p < MB/D and q > AN/D.

There is also the zero case. T² + Dd = 0 iff Dp = MB or Dq = AN, that is, iff (P ∪ {p}, Q) or (P, Q ∪ {q}) is already a
solution of #307. In that case d is independent of the other added prime, and there are infinitely many landings.

*Fix:* "if T² + Dd ≠ 0, a parent has at most 2τ(|T² + Dd|) landings at d (ordered factorisations into two integers of
either sign). T² + Dd = 0 happens only when appending one prime to one side already gives a solution." The counting
bound itself survives with |·|. No other claim in M1 uses the sign.

**§1.2 forced closers (A2).** Use of the frame is correct. The child is disjoint and coprime, d = 0, and C2 gives
A′ = N′ and B′ = M′, that is, Ap + M = Nq and Bq + N = Mp. Eliminating q gives p(MN − AB) = N² + MB, and symmetrically
for q. ✓

The converse also holds, and it does not need the frame. If Dp = N² + MB and Dq = M² + AN, then
(Dp − MB)(Dq − AN) = N²M² = T², so Dd = 0. Since D > 0, d = 0. ✓

**Redundancies in the closing criterion (not errors).** The phrase "both quotients are primes not in P ∪ Q" can be
shortened to "both quotients are primes":

- **p ∉ P ∪ Q is automatic.** If p ∈ P, then p | N², which is impossible. If p ∈ Q, then p | MB, which forces p | B,
  also impossible. The same argument works for q.
- **p ≠ q is automatic.** NOTE-4 does not state this condition explicitly, and it needs it. If N² + MB = M² + AN, then
  N(N − A) = M(M − B). This gives A = N − kM and B = M − kN, so D = k(M² + N² − kMN) and p = q = 1/k. That is never a
  prime.
- **D > 0** follows from the quotients being positive.

The selftest code in `closing.py` checks all three conditions separately, which is harmless. In my exhaustive check (below), all 10
parents with integral closers had closers outside S and distinct from each other, as the argument predicts.

**§1.3 one divisibility suffices (A3).** Both identities are correct (checked by hand and by sympy):
A(N² + MB) = N(M² + AN) − MD and B(M² + AN) = M(N² + MB) − ND. The implication D | X ⇒ D | Y needs only gcd(D, N) = 1.
The reverse implication needs only gcd(D, M) = 1. ✓

The local argument for necessity is also correct. If ℓ | D and ℓ | M, then N² + MB ≡ N² ≢ 0 and M² + AN ≡ AN ≢ 0
(mod ℓ). If ℓ | D and ℓ | N, then N² + MB ≡ MB ≢ 0 and M² + AN ≡ M² ≢ 0. ✓

*Strengthening (optional):* when gcd(D, MN) > 1, the argument shows that **both** divisibilities fail. So
"D | N² + MB ⇔ D | M² + AN" holds for every parent with D ≠ 0, with no hypothesis. The row's conditional form is true, just
weaker than it needs to be.

**Certifiable statement (C99).** For disjoint finite prime sets P, Q, appending primes p ∉ P ∪ Q to P and q ∉ P ∪ Q ∪ {p}
to Q gives:

- the child gap d = Dpq − ANp − MBq − MN, and (Dp − MB)(Dq − AN) = T² + Dd;
- (P ∪ {p}, Q ∪ {q}) is a solution iff p = (N² + MB)/D and q = (M² + AN)/D, which requires D > 0.

Moreover A(N² + MB) = N(M² + AN) − MD and B(M² + AN) = M(N² + MB) − ND. Hence D | N² + MB ⇔ D | M² + AN, which holds
whenever gcd(D, MN) = 1 and in fact for every D ≠ 0. A one-step close requires gcd(D, MN) = 1, and the closers are then
automatically distinct and outside P ∪ Q. The counting remark should be stated with |T² + Dd|, with the zero case
excluded.

## C100: square gate and shift (A4, A5)

**Gate (A4).** (⇐): T′ ± 2T = (M ± N)². ✓

(⇒): u² − v² = 4T forces u ≡ v (mod 2). Then M = (u + v)/2 and N = (u − v)/2 are integers with MN = T and M² + N² = T′.
T is squarefree, so gcd(M, N)² | T forces gcd(M, N) = 1. Hence {M, N} is the pair of products of a split. ✓

Uniqueness: any split with T′ = M² + N² and M > N has u = M + N and v = M − N, which are the positive square roots, so the
split is determined. ✓

The edge case v = 0 is impossible for nonempty S. T′ = 2T would force p | T/p for every p ∈ S, which is false. So the
row's "both squares" (without v > 0) is equivalent to NOTE-4's version.

**Shift.** (A − N)N = (M − B)M and gcd(M, N) = 1 give A − N = jM and M − B = jN. ✓ Then (s − j)(t + j) = (N/M)(M/N) = 1. ✓

j = 0 ⇔ A = N, B = M ⇔ D = 0. The direction D = 0 ⇒ j = 0 uses the frame C2. ✓

Window: T′/T = M/N + N/M, and x + 1/x < 5/2 with x > 1 gives x < 2. Positivity of s and t gives −N/M < j < M/N, so
j ∈ {0, 1}. ✓ (Both sides are nonempty because M > N ≥ 2 inside the window.) Note that j ≥ 0 holds for every gate, since
−N/M > −1.

**Shift parity (A5).** For odd q, q⁻¹ ≡ q (mod 8), so B = Σ N/q ≡ N Σ q (mod 8). Then jN = M − B. Multiplying by
N ≡ N⁻¹ (mod 8) gives j ≡ MN − Σq = T − Σ_Q q. ✓

The mirror case: if M is odd, then A ≡ M Σp, jM = A − N, and j ≡ Σ_P p − T. ✓

Which side is odd: N odd means 2 ∈ P. For j ≡ ω(odd side) (mod 2): T is even and the odd primes on the odd side each
contribute 1 mod 2. ✓

The row's corollary holds: in the window j ∈ {0, 1}, and an even count on the odd side forces j = 0. It is consistent
with C82(1) (2 ∈ P ⇒ |Q| even).

**Gap 2 (NOTE-4 §2.2 only; the row is fine).** NOTE-4 says "non-existence of solutions in the window is equivalent to:
every even gate in the window has an odd number of primes on its odd side." Only one direction is proved. The "⇐"
direction would also need every solution in the window to have 2 ∈ S. Nothing cited excludes all-odd solutions: C56
gives only |P ∪ Q| ≥ 1414 for them. A rough mass count (1414 odd primes give Σ 1/p ≈ 2) shows that all-odd supports
reaching the window are not ruled out by size.

*Fix:* replace "solutions" with "solutions with 2 ∈ P ∪ Q", or add a proof that every solution in the window is even.

**Checks.** No genuine gate exists below 60 primes, so the gate and the parity law can only be checked symbolically or on
synthetic T′. I confirmed:

- the identities in `identities.py` (all OK, re-run);
- `gate.py --selftest` (synthetic T′ = M² + N² recovered on 500 splits, and T′ + 2 rejected), OK;
- the two congruences behind §2.2 (B ≡ NΣq and MN² ≡ M mod 8) on 20,000 random odd Q, OK;
- by exhaustive enumeration over all 3¹³ splits on the first 13 primes, zero genuine gates, as expected.

**Certifiable statement (C100):** the row exactly as written, with S nonempty.

## C101: determinant recovery (A6)

AN + BM = T′ and AN·BM = AB·T = (T − D)T, which gives (2.2). ✓ N | AN, and p ∤ AN for p ∈ P, because A ≢ 0 and
gcd(p, N) = 1. ✓

So the root AN has S-support exactly Q, and BM has S-support exactly P. Hence the unordered root pair determines the
unordered split. ✓

The roots are distinct for nonempty P and Q. AN = BM would force N | M. ✓ The degenerate case of an empty side gives roots
{A, 0} and still returns the split up to exchange. D is symmetric under exchange, so "up to exchange" is the best
possible. ✓ The discriminant equals (AN − BM)², which gives the square condition. ✓

**Computed.** Exhaustive check over all 3¹³ − 2·2¹³ + 1 splits with both sides nonempty and S ⊆ {first 13 primes}:

- 788,970 (S, D) classes, and **each contains exactly one unordered split**;
- in every case, the larger root and the support rule return the split.

`gate.py --selftest` (2,000 random splits) was re-run: OK.

**Certifiable statement (C101):** the row exactly as written.

## On the shipped checks

- `identities.py`: re-run; all identities OK. Its labels are shifted against NOTE-4. Script "1.3" is note §1.2, and
  script "2.2" is note §2.3. review-items list A2 cites the script label correctly, so this is cosmetic only.
- `closing.py --selftest`, step 2 ("at ratio 1 every closing prime pair found … is the forced pair"), is **vacuous**. I
  re-ran its exact 300 parents, and none has any closing pair, as expected, since a hit would be a #307 solution. The
  NOTE-4 §1 "Checks" line should say that this comparison is non-vacuous only at the other ratios (step 1 and
  solutions.csv). At ratio 1 the forced-closer formula is supported by the algebra alone, which I have re-derived.
- `closing.py` step 4 (the two divisibilities agree when gcd = 1) passes. My own run of 20,000 random parents also covered
  2,474 parents with gcd(D, MN) > 1, and in all of them both divisibilities failed, which confirms the strengthening above.

## Fixes required before release

1. §1.1: replace "at most 2τ(T² + Dd) landings (the two factors have the same sign)" with the |·| form and the zero case
   (counterexample above).
2. §2.2: restrict "non-existence of solutions in the window is equivalent to …" to solutions with 2 ∈ S, or prove that
   all-odd solutions cannot lie in the window.
3. (Recommended) §1.2 and C99: note that p ∉ P ∪ Q and p ≠ q are automatic. Note also that the divisibility equivalence
   in §1.3 holds unconditionally.
4. (Recommended) §1 Checks: label the ratio-1 part of the closing.py selftest as vacuous.
