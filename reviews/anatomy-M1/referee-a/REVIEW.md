# Referee report M1 (referee A): C99, C100, C101 — NOTE-4 §1.1–§2.3, review-items list items A1–A6

Reviews claims C99, C100, C101 of section M (statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../anatomy/NOTE-4.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Date 2026-12-13. Sources read: the CLAIMS rows rows C99–C101, NOTE-4 §1–§2.3,
the review-items list rows 1–6, `toolkit/gate.py`, `anatomy/identities.py`. No other referee report was read.
Every step was re-derived by hand. The scripts I wrote are in `referee-a-checks/` (run with the repo .venv, `-I`).

## Summary

| Claim | Verdict | Most important point |
|---|---|---|
| C99 | ACCEPT WITH FIXES | The landing bound in §1.1 needs D ≠ 0 and T² + Dd ≠ 0, and should read 2τ(\|T² + Dd\|). The remark "the two factors have the same sign" is false (explicit counterexample below). The "iff" in §1.2 leaves out p ≠ q, which holds automatically (one-line proof below). |
| C100 | ACCEPT WITH FIXES (to the note; the claim row is correct) | The NOTE-4 §2.2 sentence "non-existence of solutions in the window is **equivalent** to: every even gate in the window has an odd number of primes on its odd side" is not proved. It ignores odd gates (2 ∉ S). Only the ⇒ direction holds. |
| C101 | ACCEPT | Correct as stated, including the edge case with an empty side. |

## C99 — child gap, play identity, forced closers, one divisibility (A1–A3)

**Certified statement.** Let P, Q be disjoint finite sets of primes, with M, A, N, B, T = MN and D = MN − AB as in §1. Let p, q be primes with p ≠ q and p, q ∉ P ∪ Q.
(i) The child gap is d = Dpq − ANp − MBq − MN, and (Dp − MB)(Dq − AN) = T² + Dd.
(ii) Suppose D ≠ 0 and K := T² + Dd ≠ 0. Then the number of admissible pairs (p, q) whose child gap equals d is at most 2τ(|K|).
(iii) (P ∪ {p}, Q ∪ {q}) is a solution iff D > 0, p = (N² + MB)/D and q = (M² + AN)/D.
(iv) A(N² + MB) = N(M² + AN) − MD and B(M² + AN) = M(N² + MB) − ND. If gcd(D, MN) = 1 then D | N² + MB ⇔ D | M² + AN. If gcd(D, MN) > 1 then neither divisibility holds, so no one-step close exists.

**Checks of each step.**
- (1.1) The child data are (Mp, Ap + M, Nq, Bq + N). Expanding MNpq − (Ap + M)(Bq + N) gives d. Then (Dp − MB)(Dq − AN) − Dd = ABMN + DMN = MN(AB + D) = T². Verified by hand and by `identities.py` 1.1–1.2. It was also verified exhaustively for 150 random parents (supports from the first 25 primes) against every child pair of primes < 400 (`check1.py`).
- (Landing count, A1.) For D ≠ 0 the map (p, q) ↦ (X, Y) = (Dp − MB, Dq − AN) is injective, and XY = K. A nonzero integer has exactly 2τ(|K|) ordered factorisations into integers. So the bound holds **for K ≠ 0**, whatever the signs. Gaps:
  - **Sign remark false.** "(the two factors have the same sign)" is not true in general. Counterexample (`check6.py`): P = {2, 3}, Q = the greedy set {5, 13, 17, 19, …} (253 primes < 3000, skipping 7 and 11, keeping st < 1), with p = 7 and q = 31357. Here D > 0, X = Dp − MB < 0, Y = Dq − AN > 0, so K < 0. The identity holds. Fix: delete the parenthesis and write 2τ(|T² + Dd|). (If D < 0, both factors are negative and K > 0. If D > 0, the signs can differ.)
  - **K = 0.** K = 0 iff Dp = MB (or Dq = AN). Here Dp − MB is exactly the gap of (P ∪ {p}, Q), so K = 0 iff the parent is **one prime away from a solution on one side**. Every q then lands on the same d = −(ANp + MN), so infinitely many landings occur and the bound fails. This cannot happen for primes unless #307 has a prime solution. (Exhaustive search: S ⊂ primes < 60, |S| ≤ 6, gives no instance, `check5.py`.) The same mechanism does occur in the coprime-integer variant: delete one element of C1's 973-integer certificate. Fix: state "for D ≠ 0 and T² + Dd ≠ 0". You can add: "T² + Dd = 0 only if P ∪ {p} or Q ∪ {q} is already a solution."
  - **D = 0.** The factorisation does not determine (p, q), and the number of (p, q) with Np + Mq = −d is not bounded by 2τ(T²). Fix: require D ≠ 0. (These parents are solutions already, so this is a wording fix.)
- (1.2, A2.) If d = 0, the frame C2 applied to the child (disjoint primes, so C2 applies) gives Ap + M = Nq and Bq + N = Mp. Eliminating q: p(MN − AB) = N² + MB, so D > 0 automatically, and likewise q. Conversely, if p and q are these quotients, then X = N² and Y = M², so XY = T² and Dd = 0, so d = 0. Checked by `identities.py` 1.3, and by a random search of 20,000 parents with closes verified when they occur (`check1.py`).
  - **Gap: p ≠ q is not stated** in "closes in one step iff … both quotients are primes not in P ∪ Q". It holds automatically. If N² + MB = M² + AN then N(N − A) = M(M − B), and gcd(M, N) = 1 gives N − A = kM and M − B = kN. Then D = k(M² + N² − kMN) and Dp = M² + N² − kMN, so p = 1/k, which is not a prime. Fix: add this sentence, or add "(p ≠ q is automatic)". Exhaustive check: there is no instance of N² + MB = M² + AN with D | it, for S ⊂ first 14 primes and |S| ≤ 6.
- (1.3, A3.) Both identities were expanded by hand and match `identities.py` 1.4. The equivalence uses gcd(D, N) = 1 in one direction and gcd(D, M) = 1 in the other. The local argument holds: for ℓ | D with ℓ | M, N² + MB ≡ N² ≢ 0 and M² + AN ≡ AN ≢ 0 (mod ℓ), because A ≡ M/ℓ ≢ 0 and ℓ ∤ N. Random test on 20,000 parents (`check1.py`): when gcd(D, MN) = 1 the two divisibilities always agree, and when gcd(D, MN) > 1 neither ever holds. No violations. `closing.py --selftest` passes.
- The note says "at D = 1 these are the closing formulas of C1's certificate". I did not check this against C1.

## C100 — square gate, shift, window, shift parity (A4–A5)

**Certified statement.** This is the claim row exactly as written, for a finite set S of primes. The proof checks out as follows.
- (A4) Gate ⇒ split. T′ ± 2T are squares u², v² with u > v ≥ 0. The case v = 0 forces T = 1, but then T′ + 2T = 2 is not a square. The case T′ < 2T has no square root, so "both squares" is the same as u > v > 0. u ≡ v (mod 2) because u² − v² = 4T. MN = T and M² + N² = T′. T is squarefree, so M and N are complementary coprime subproducts. T′ = AN + BM for every split. Uniqueness holds because (u, v) is determined by (T, T′). Split ⇒ gate: T′ ± 2T = (M ± N)².
- Shift. (A − N)N = (M − B)M with gcd(M, N) = 1 gives A − N = jM and M − B = jN. Then (s − j)(t + j) = (N/M)(M/N) = 1. j = 0 ⇔ D = 0: if D = 0, the frame gives A = N; alternatively, D = j(M² − N²) − j²MN = 0 with j ≠ 0 would need MN | M² − N², which is impossible for coprime M > N ≥ 1 unless M = N = 1.
- Window. T′/T = x + 1/x with x = M/N > 1, and x + 1/x < 5/2 ⇔ (2x − 1)(x − 2) < 0, so 1 < x < 2. The note says "s, t > 0", which needs P and Q nonempty. That is true here: N = 1 would need T′ = T² + 1, but T′ < T². In any case s, t ≥ 0 already gives −N/M ≤ j ≤ M/N, hence −1 < j < 2. So j ∈ {0, 1}, with orientation M > N (as in the row). No gap.
- (A5) Shift parity. For odd q, q² ≡ 1 (mod 8), so N/q ≡ Nq and NB ≡ Σ_Q q (mod 8). Then j ≡ N·jN = N(M − B) ≡ T − Σ_Q q (mod 8). The mirror case is the same with A − N = jM. Mod 2: T is even and each odd-side prime is odd, so j ≡ |odd side|. Correct.
  - Test: no prime gate exists below 60 primes, and my searches for synthetic gates on pairwise-coprime atoms found none (`check2.py` 400k random atom sets, `check3.py` constructive search). So I tested the only nontrivial input instead, NB ≡ Σ_Q q (mod 8) for pairwise-coprime odd Q: 200,000 random sets, 0 violations (`check4.py`). The rest is linear algebra mod 8, checked by hand.
  - The corollary in the claim row is correct: in the window j ∈ {0, 1}, an even gate with an even odd side has even j, so j = 0 and it is a solution.
- **Gap (NOTE-4 §2.2, not in the claim row).** The note says "non-existence of solutions in the window is equivalent to: every even gate in the window has an odd number of primes on its odd side". Only ⇒ is proved. The ⇐ direction needs every solution in the window to contain 2. Nothing in NOTE-4 or C82 proves this: C82 *assumes* 2 ∈ P, and §4.1 treats odd gates as possible, with T′ ≡ 2 (mod 8). An odd solution is a gate with T odd, and the parity law says nothing about it. Fix: either write "non-existence of **even** solutions (2 ∈ S) in the window is equivalent to …", or cite a result that excludes odd solutions.
- Minor: the row says "2 < Σ_S 1/p < 5/2 then j ∈ {0, 1}". The row should keep "with M > N" in view, because j changes sign under exchange of P and Q. The row already fixes M > N earlier, so this is acceptable as is.
- Bado's Thm 8.1–8.5 (cited as the source of the gate) was not read by me.

## C101 — determinant recovery (A6)

**Certified statement.** As in the row. For every split (P, Q) of a finite set S of primes (either side may be empty), AN + BM = T′ and AN·BM = T(T − D). For each p ∈ P, A ≡ M/p ≢ 0 (mod p) and p ∤ N, so p ∤ AN. Every q ∈ Q divides N. Hence S ∩ primes(AN) = Q exactly, and likewise S ∩ primes(BM) = P. The unordered pair of roots therefore determines {P, Q}, and D is symmetric under exchange. When P = ∅, the root AN = 0 is divisible by every prime of S, which correctly gives Q = S. Integer roots force T′² − 4T(T − D) = (AN − BM)² to be a square.

**Computed.**
- `gate.py --selftest` passes (2,000 splits).
- My independent recovery test (`check1.py`): 5,000 random splits of supports of size 1–12 drawn from primes < 200, including empty sides, gave 0 failures. Exhaustively, for S = the first k primes, k ≤ 10, distinct unordered splits always have distinct D (0 collisions).
- Tool note, not a math issue: `gate.recover` returns None when one side is empty (`if P and Q`), while the statement covers that case. Harmless, but the docstring says "ANY split".

## What I ran

`identities.py` (all OK), `closing.py --selftest` (OK), `gate.py --selftest` (OK), and my `referee-a-checks/check1.py`–`check6.py`. Results:
- No violation of (1.1), the 2τ(|K|) bound for K ≠ 0, divisibility equivalence/necessity, or recovery.
- 0 instances of p = q or K = 0 among primes.
- One explicit K < 0 landing (the counterexample to the sign remark).
- The mod-8 lemma behind §2.2 holds on 200k random sets.
