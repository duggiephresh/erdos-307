# Packet 3 (Linnik-type payments): referee A

Reviews claims C122, C123 of section N (packet 3 items 3a-3f (payments and quotient completion); statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../barriers/NOTE-5.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Date: 2026-12-13. Statements refereed are taken from the Packet 3 section of the packet text only. The notation is the one at the top of that file. Throughout I use two standard facts:
(F1) gcd(A, M) = 1, because A ≡ M/p ≢ 0 (mod p) for each p ∈ P. Likewise gcd(B, N) = 1.
(F2) If (P, Q) is a solution, then AB = MN. By (F1), M | B and N | A. Write B = kM and A = jN. Then jk = 1, so B = M and A = N.

Computation: script kept in a scratch folder (not shipped). It uses random disjoint P, Q drawn from the first 30 primes, 3000 trials, seed 1, run under nice 15 on one process. All asserts passed.

## 3a: ACCEPT WITH FIXES (cosmetic)
Proof. If q | gcd(A, N), then for any z, Az + M ≡ M (mod q), and M is nonzero mod q because P and Q are disjoint. So q ∤ Az + M, and hence N ∤ Az + M, so certainly Ny ∤ Az + M. A' = Az + M is the correct added numerator for a fresh z ∉ P.

Certified statement: if gcd(A, N) > 1, then no prime z ∉ P makes N | Az + M.
- The hypotheses involving y (y added to Q, and M | By + N) play no role. The conclusion already fails at the N-part, before y matters. The y-version is a correct special case (N | A gives gcd(A, N) = N > 1). It should be labelled as an instance, not as extra strength.
- This is exactly the "only if" direction of 3b. Say so, to avoid stating the same fact twice.

Checked: in 234 trials with gcd(A, N) > 1, every fresh prime z < 200 was tested. Each time A' = Az + M matched the value computed directly with fractions, and N never divided A'.

## 3b: ACCEPT WITH FIXES (scope of "x")
Proof. Let g = gcd(A, N). If g > 1 and g | Ax + M, then g | M, which contradicts gcd(M, N) = 1. If g = 1, the congruence Ax ≡ −M (mod N) has the unique solution x ≡ −M·A^{-1} (mod N).

Certified statement: for integers x, as stated. For a prime payment x (fresh: x ∉ P ∪ Q), add the following. The class −M·A^{-1} is a unit mod N. So by Dirichlet it contains infinitely many primes, and all but finitely many of them avoid P (none lies in Q, because the class is a unit). The formula A' = Ax + M needs x ∉ P. "Linnik-type" refers to the size of the least such prime, ≪ N^L. That bound is a citation, not part of this statement.

Checked: for every trial with N < 10^5, a brute-force solve over x in [0, N) found the solution set to be exactly {−M·A^{-1} mod N} when gcd = 1, and empty otherwise.

## 3c: ACCEPT WITH FIXES (wording)
Formula. M' = MU, and A' = M'(s_P + Σ_R 1/r) = AU + M·Σ_R U/r = AU + MC. This is correct. Since U and M are units mod N (R is fresh, so R ∩ Q = ∅), N | A' ⇔ A·M^{-1} + C·U^{-1} ≡ 0 ⇔ Σ_R r^{-1} ≡ −A·M^{-1} (mod N), using C·U^{-1} ≡ Σ (U/r)·U^{-1} ≡ Σ r^{-1}. Correct.

Additive claim. For an odd prime q and any target t, pick a ∉ {0, t} (possible since q ≥ 3). Then t = a + (t − a) with both terms nonzero. So sums of three nonzero residues also cover every class. Mod 2, a sum of k units is ≡ k. Combining by CRT over a squarefree modulus, and choosing distinct fresh primes in the required unit classes by Dirichlet, gives the following.

Certified statement: let N be squarefree, and let the batch be required to consist of primes coprime to N. If N is odd, a batch of size 2 achieves any target class. If 2 | N, use size 2 when the target is even and size 3 when it is odd. Here the target parity is −A·M^{-1} ≡ A ≡ |P| (mod 2).
- Fix: say explicitly that the batch primes are chosen by Dirichlet in prescribed unit classes, distinct, and outside P ∪ Q. As written, "can always meet such conditions" leaves this implicit.
- Fix: "such conditions" should mean a single congruence on Σ r^{-1} modulo a squarefree modulus. This lemma does not handle any further simultaneous constraints (for example on B' for the same batch).

Checked:
- 3000 random fresh batches of size 1 to 3: A' and M' computed directly matched AU + MC and MU, and the congruence criterion agreed with N | A' every time.
- For 1426 cases with N < 500, a batch of the predicted size (2 or 3 by the parity rule) was actually found among fresh primes < 4000.
- Every residue mod q is a sum of two nonzero residues, for all odd primes q < 300.
- A first version of my checker failed on P = {37, 53, 89}, Q = {2, 3}. That was a bug in my checker (it kept only one prime per residue class), not in the claim.

## 3d: ACCEPT WITH FIXES (nonemptiness)
Proof. Apply (F2) to (P ∪ R, Q): B = M' = MU and A' = AU + Mδ(U) = N. U is squarefree because R consists of distinct primes, and coprime to MN because R is fresh. Since R ≠ ∅, Mδ(U) > 0, so AU < N, i.e. U < N/A.

Corollary. Every r ∈ R satisfies r ≤ U < N/A ≤ N, using A ≥ 1 because P is nonempty. Any prime ≡ 1 (mod N) is ≥ N + 1. So no nonempty terminal batch contains even one such prime. The packet's claim that no batch can consist only of such primes is a weakening of this.

- Fix: the strict inequality U < N/A needs R nonempty. With R = ∅ one gets U = 1 and A = N, i.e. equality. State "nonempty" in the principal clause, not only in the corollary.
- Suggested sharpening: every prime of a terminal batch is < N/A. This contains the ≡ 1 (mod N) statement, and covers the case of a single such prime, not just batches made only of them.

Checked: no computational solutions exist to test against (none are known). The lemma rests only on (F1) and (F2). I checked (F1) implicitly in every trial, since A' = N' and B' = M' are forced in the 3f checks below.

## 3e: ACCEPT
xy − 1 = x³ − x² + x − 1 = (x − 1)(x² + 1), and x + y = x² + 1 ≥ 1. So the identity and the divisibility hold for every integer x. It was checked for all x in [−500, 500].

## 3f: ACCEPT WITH FIXES (hypothesis redundant)
Forward direction. Q' = Q ∪ {y} gives N' = Ny and B' = By + N = MC. C is squarefree and coprime to MNy, so P' = P ∪ primes(C) is disjoint from Q' and M' = MC = B'. Then AB-type equality A'B' = M'N' ⇔ A' = N', and A' = AC + Mδ(C) (3c with U = C). The case C = 1 is allowed: P' = P and δ(1) = 0.

Equivalence. Exact identity: DC − BMδ(C) − N² = −B·(AC + Mδ(C) − Ny), using By = MC − N. Since B ≠ 0, the two conditions are equivalent.

Converse. Let (P', Q') be a solution, y ∈ Q' any element with Q = Q' \ {y} nonempty, and P ⊂ P' any nonempty subset. By (F2), B' = M', so By + N = M·∏(P' \ P). Then C = ∏(P' \ P) is squarefree and coprime to MNy, and y is fresh for (P, Q). So the solution arises as described.
- Fix: the hypothesis |Q'| ≥ 2 is automatic. By (F2), if |Q'| = 1 then B' = 1 = M', which is impossible. Symmetrically, every solution has |P'| ≥ 2. State this rather than assume it.
- Fix: "proper" is unnecessary. P = P' also works (C = 1), though it is harmless to exclude. The choice of y ∈ Q' is also arbitrary, which is worth saying.

Checked:
- 1332 random (P, Q, y) with M | By + N: the displayed identity holds exactly.
- 634 of those had C squarefree and coprime to MNy. For each I rebuilt (P', Q') explicitly and confirmed B' = M', and that "solution" ⇔ AC + Mδ(C) = Ny. No case was a solution, so the iff was exercised only on the false side. The algebraic identity covers the true side.

## Overall
No item is wrong. There are no counterexamples, and every claim has a short complete proof (given above).

The most serious issue is 3d. U < N/A is stated without requiring R ≠ ∅ (it fails as equality for R = ∅), and its corollary is weaker than what the proof gives: every prime in a terminal batch is < N/A.

Second is 3a's y-hypotheses, which are vacuous and should be dropped or labelled as an instance of the gcd statement.

Not verified: nothing about Linnik's constant or the size of the least prime is claimed or checked here.
