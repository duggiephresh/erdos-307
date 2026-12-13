# Packet 3 referee report (referee B), 2026-12-13

Reviews claims C122, C123 of section N (packet 3 items 3a-3f (payments and quotient completion); statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../barriers/NOTE-5.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Scope: Packet 3 (items 3a-3f) of the packet text, with its notation. I read no other report.
Checks script: not shipped (sympy, venv python, nice 15).

## Preliminary lemma used throughout (proved here, needed by 3d and 3f)

gcd(A, M) = 1: for p in P, A ≡ M/p ≢ 0 (mod p). Likewise gcd(B, N) = 1, and gcd(M, N) = 1.
So AB = MN forces A | N and B | M, and then A ≤ N, B ≤ M with AB = MN gives
**(P, Q) is a solution iff A = N and B = M.** The packet uses this silently in 3d and 3f; it should be
stated once. Computation: gcd(A,M)=gcd(B,N)=1 confirmed on 20,000 random disjoint splits of primes < 127
(no solutions occurred among them, so "iff" was checked only vacuously there; the proof above is complete).

## 3a. VERDICT: ACCEPT (with a cosmetic fix)

Certified statement: If q is a prime with q | gcd(A, N), then for every prime z ∉ P ∪ Q,
q ∤ Az + M. In particular, if gcd(A, N) > 1 no single fresh P-prime z gives N | Az + M, and a fortiori
no N' = N·y (any y) can divide Az + M.

Proof: Az + M ≡ M (mod q), and q ∤ M because P, Q are disjoint. Correct as written.

Fix: the hypothesis "y added to Q with M | By + N" plays no role; the conclusion already fails at the
factor N. State the general form (gcd(A,N) > 1) as the result and the y-version as a corollary, or drop
the y-hypothesis. Note also this is a size-1 obstruction only; size ≥ 2 batches are not blocked (see 3c).

## 3b. VERDICT: ACCEPT WITH FIXES (wording)

Certified statement: N | Ax + M has an integer solution iff gcd(A, N) = 1, and then the solutions are
exactly x ≡ −M·A^{-1} (mod N). This class is coprime to N (since gcd(M,N)=1), so by Dirichlet it contains
infinitely many primes, hence infinitely many fresh primes (P ∪ Q is finite); by Linnik the least is
≪ N^L.

Gap: "solvable in x" must say what x ranges over. In the intended use x is a fresh prime; that needs
the coprimality of the residue class (true, as above) plus Dirichlet/Linnik, which should be cited.
Necessity is the 3a argument. Computation: for 3,000 random (P,Q) with primes < 50, brute-force over
x mod N: solvability ⇔ gcd(A,N)=1 in all 3,000, and the solution set was exactly the stated class.

## 3c. VERDICT: ACCEPT WITH FIXES

Certified statement: Let R be a set of primes disjoint from P ∪ Q, U = ∏R, C = δ(U). Then M' = MU,
A' = AU + MC, and N | A' iff Σ_{r∈R} r^{-1} ≡ −A·M^{-1} (mod N). (Dividing AU + MC ≡ 0 by MU uses
gcd(MU, N) = 1, which needs R ∩ Q = ∅.) For any squarefree N coprime to M and any target t mod N there
is a fresh batch of size 2 or 3 meeting the condition: at odd q | N every residue is a sum of two, and of
three, nonzero residues; at q = 2 every r^{-1} ≡ 1, so the batch size must be ≡ t (mod 2); combine
residue classes by CRT (each class is a unit mod N) and pick distinct fresh primes by Dirichlet.

Fixes:
1. The packet only asserts the two-sum fact; the odd-parity case needs size 3 at every odd q too, so it
   needs "every residue mod odd q is a sum of three nonzero residues" (true: t = a + (t − a), any a ≠ 0,
   then write t − a as a sum of two nonzero residues). Add this line.
2. Make the q = 2 condition explicit: if 2 ∈ Q then M is odd and A ≡ |P| (mod 2), so the target at 2 is
   |P| mod 2, i.e. the batch size must make |P ∪ R| even. (Checked: A ≡ |P| mod 2 on 2,000 random P.)
3. "Squarefree" is essential: mod 4 a sum of two units is always even, so the statement fails for
   non-squarefree moduli. N is squarefree here, so no error, but say so.
4. Paying N | A' is only a necessary step toward a solution (which needs A' = N exactly); say so, so the
   "always" is not read as progress toward a solution.
Computation: formula M' = MU, A' = AU + MC verified exactly, and the iff verified, on 3,000 random
instances (P, Q from primes < 73, |R| = 1..4 fresh primes < 200): 0 failures. Two- and three-sum
coverage verified for all odd primes 3..173; mod 2 the two-sum set is {0} only, as expected.

## 3d. VERDICT: ACCEPT WITH FIXES

Certified statement: If (P ∪ R, Q) is a solution with R nonempty and disjoint from P ∪ Q, then
U = ∏R = B/M (so M | B), U is squarefree and coprime to MN, AU + Mδ(U) = N, and AU < N, i.e.
U < N/A ≤ N. Hence every prime of R is < N/A; in particular no prime of R is ≡ 1 (mod N) (all such
primes exceed N), and no element of R exceeds N/A.

Proof: by the preliminary lemma, solution ⇔ A' = N and B = M' = MU. A' = AU + Mδ(U) by 3c. Since
Mδ(U) > 0, AU < N. Since P is nonempty, A ≥ 1, so N/A ≤ N.
Fixes: (i) cite the lemma "solution ⇔ A = N, B = M"; (ii) the inequality needs A > 0, i.e. P nonempty
(true by the notation, but if P = ∅ then A = 0 and the bound is vacuous); (iii) the "consequently" is
much weaker than what is proved: the clean statement is "every r ∈ R satisfies r ≤ U < N/A", which
excludes every prime > N/A, not just primes ≡ 1 (mod N). Not tested on a genuine solution (none found
in small searches); the argument is purely algebraic and I certify it by proof.

## 3e. VERDICT: ACCEPT

(x − 1)(x + y) = (x − 1)(x² + 1) = x³ − x² + x − 1 = x·(x² − x + 1) − 1 = xy − 1, and x + y = x² + 1 ≥ 1
is never 0, so the divisibility holds for every integer x. Computation: checked for all x in [−1000, 1000].

## 3f. VERDICT: ACCEPT WITH FIXES (minor)

Certified statement: Let y be a prime ∉ P ∪ Q with M | By + N, C = (By + N)/M, and suppose C is
squarefree and gcd(C, MNy) = 1. With P' = P ∪ primes(C), Q' = Q ∪ {y}: M' = MC = By + N = B', and
(P', Q') is a solution ⇔ AC + Mδ(C) = Ny ⇔ DC − BMδ(C) = N².
Converse: if (P', Q') is any solution, then |P'| ≥ 2 and |Q'| ≥ 2 automatically (|P'| = 1 gives A' = 1 ≠ N'),
and for every y ∈ Q' and every nonempty proper P ⊂ P' (Q = Q' \ {y}), the hypotheses hold with
C = ∏(P' \ P), so the solution arises this way.

Proof of the second equivalence: using By = MC − N,
B·(AC + Mδ(C) − Ny) = ABC + BMδ(C) − N(MC − N) = −(DC − BMδ(C) − N²),
and B ≠ 0. Converse: B' = M' gives M | M' = By + N, C = M'/M is the product of P' \ P, squarefree and
coprime to MNy by disjointness.
Fixes: (i) again cite "solution ⇔ A' = N', B' = M'"; (ii) "for any choice" should also say "and any
y ∈ Q'"; (iii) note C = 1 is allowed by the hypotheses (P' = P) and is handled correctly (δ(1) = 0), but
the converse with proper P never produces C = 1; harmless.
Computation: 713 random instances (P, Q from primes < 37, fresh prime y < 3000, M | By + N, C squarefree
and coprime to MNy): B' = M' held in all 713, and "solution", "AC + Mδ(C) = Ny", "DC − BMδ(C) = N²" agreed
in all 713. Caveat: all 713 were non-solutions, so only the "false ⇔ false" side was exercised
numerically; the "true" side rests on the identity above (which is exact).

## Summary

No item is false. Most serious issue: 3c's "size 2 or 3" claim is justified only by the two-sum fact,
but odd-size batches also need every residue mod odd q to be a sum of three nonzero residues (true,
one line) plus the q = 2 parity bookkeeping (batch size ≡ |P| mod 2 when 2 ∈ Q). Secondary: 3d/3f rely on
the unstated lemma "solution ⇔ A = N and B = M"; 3d's corollary is much weaker than what it proves
(all r ∈ R are < N/A); 3a's y-hypothesis is unused; 3b needs Dirichlet/Linnik named for prime x.
Not verified: nothing numerically on genuine solutions (none in reach); all items certified by proof.
