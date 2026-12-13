# Packet 4 referee report (referee A), 2026-12-13

Reviews claims C124-C128 of section N (packet 4 items 4a-4f (antichain, shared gap primes, the forced 1+1 close, three added primes, irreducibility); statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../barriers/NOTE-5.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Scope: Packet 4 items 4a to 4f of the packet text; 4d against chip C2 of the chips note. Notation as in the packet text. A "1+1 completion at ratio a/b" means fresh primes x ∉ P ∪ Q ∪ {y}, y ∉ P ∪ Q with s_{P∪{x}} · s_{Q∪{y}} = a/b (lowest terms). Primes on the completed pair are written M' = Mx, A' = Ax + M, N' = Ny, B' = By + N.

Scripts (scratch folder, not kept in the repo): p4sym.py (sympy identities), p4num.py and p4num2.py (random tests on primes < 200). All runs `nice -n 15`, one process, the erdos-307 .venv Python.

Summary

| Item | Verdict |
|---|---|
| 4a | ACCEPT |
| 4b | ACCEPT |
| 4c | ACCEPT (proof supplied below; the forced pair follows from a one-line identity) |
| 4d | ACCEPT WITH FIXES: true but vacuous at general ratio; at ratio 1 strictly weaker than what is true; the "v_p(D)=1" condition plays no role |
| 4e | ACCEPT WITH FIXES (notation clash, nonvanishing conditions) |
| 4f | ACCEPT (holds for r ≥ 2, over any field) |

Most serious issue: 4d. If p ∈ P and p | B, every completion has v_p(b) = 1 exactly, so the hypothesis "p ∤ ab" is never met by a completion; the veto is automatic and has nothing to do with v_p(D). At ratio 1 the right statement is: p | gcd(B, M) alone rules out every 1+1 completion. The downstream claims in chip C2 built on the v_p(D) = 1 vs v_p(D) ≥ 2 split (the "90.6% vetoed because v_p(D)=1" diagnosis, the p²|D "landing gain", the "+0.288 nats at p = 2 via 4 | D") are therefore wrong for ratio-1 1+1 closes: every core with G > 1 is vetoed whatever v_p(D) is.

---

## 4a (antichain)

VERDICT: ACCEPT.

Certified: if (P1, Q1), (P2, Q2) satisfy s_{P1}s_{Q1} = s_{P2}s_{Q2} (any common value, not only 1) with P1 ⊆ P2, Q1 ⊆ Q2, then P1 = P2 and Q1 = Q2.

Proof: s is a sum of positive terms, so s_{P2} ≥ s_{P1} > 0 with strict inequality if P2 ≠ P1; likewise for Q. Hence s_{P2}s_{Q2} > s_{P1}s_{Q1} unless both inclusions are equalities. Disjointness is not needed. No computation required.

## 4b

VERDICT: ACCEPT.

Certified: gcd(D, MN) = gcd(B, M) · gcd(A, N), for every (P, Q) (including D = 0).

Proof: MN is squarefree, so gcd(D, MN) is the product of primes of MN dividing D. For p ∈ P: A ≡ M/p ≢ 0 (mod p) (all other terms M/p' are multiples of p), so gcd(A, M) = 1; and D ≡ −AB (mod p), so p | D iff p | B. Symmetrically, for q ∈ Q: B ≢ 0 (mod q), and q | D iff q | A. Since M and N are squarefree and coprime, the two products are gcd(B, M) and gcd(A, N). (D = 0 forces A = N, B = M, and the identity reads MN = M·N.)

Computation: 20,000 random disjoint (P, Q) from primes < 200, sizes 2 to 10: 0 failures.

## 4c (forced pair at ratio 1)

VERDICT: ACCEPT. The packet gives no proof; here is a complete one.

Certified: if (P ∪ {x}, Q ∪ {y}) is a ratio-1 solution with x, y fresh, then
  (i) A' = N' and B' = M', i.e. Ax + M = Ny and By + N = Mx;
  (ii) Dx − MB = N² and Dy − NA = M²;
  (iii) gcd(D, MN) = 1, equivalently gcd(B, M) = gcd(A, N) = 1 (by 4b); D > 0; D | MB + N² and D | NA + M².

Proof. (i) A'B' = M'N'. As in 4b, gcd(A', M') = gcd(B', N') = 1, and gcd(M', N') = 1. So M' | B' and N' | A'; writing B' = M'u, A' = N'v gives uv = 1, so u = v = 1. (This holds for completions of any size.)
(ii) Dx − MB = MNx − B(Ax + M) = MNx − BNy = N(Mx − By) = N·N, using (i) twice; symmetrically for Dy − NA.
(iii) If p ∈ P divides D then p | N², impossible; same for q ∈ Q. D > 0 because s_P s_Q < s_{P'} s_{Q'} = 1.

Remark (independent of the above): multiplying the solution equation by D gives the identity (Dx − MB)(Dy − NA) = (MN)² + D·[(Ax+M)(By+N) − MNxy], verified in sympy (difference expands to 0). A p-adic analysis of that product alone only yields Dx − MB = (gcd(B,M)·N/gcd(A,N))²; it is (i), not the product equation, that forces gcd = 1. A write-up that derives 4c from the product equation alone ("hence") would have a gap; the derivation through (i) closes it.

## 4d (v_p veto at general ratios)

VERDICT: ACCEPT WITH FIXES. Both sentences are true as stated, but the first is vacuous at general ratio and weaker than the truth at ratio 1.

The 1+1 equation at ratio a/b, stated precisely. Let D_{a/b} = aMN − bAB. Then s_{P∪{x}} s_{Q∪{y}} = a/b iff b(Ax+M)(By+N) = aMNxy, and
  (D_{a/b}·x − bMB)(D_{a/b}·y − bNA) = ab(MN)² + D_{a/b}·[b(Ax+M)(By+N) − aMNxy]
(sympy: difference expands to 0). So a completion satisfies (D_{a/b}x − bMB)(D_{a/b}y − bNA) = ab(MN)². The gap in the veto must be D_{a/b}, not D = MN − AB; at a = b = 1 they coincide. The draft (chip C2) writes the ratio-1 equation and asserts the general case "for every p ∤ ab" without stating it; with the packet's D the statement is not the right one for a ≠ b.

Error 1 (vacuity). Let p ∈ P with p | B. For any completion, v_p(M'N') = 1, v_p(A') = 0 (A' ≡ M'/p mod p), and v_p(B') = v_p(By + N) = 0 (p | B, p ∤ N). So v_p(A'B'/(M'N')) = −1, i.e. v_p(b) = 1 exactly. Hence "p | gcd(B, M) and p ∤ ab" is never satisfied by any completion, and the veto holds for a trivial reason: no v_p(D) condition is involved. Moreover v_p(bAB) ≥ 2 and v_p(aMN) = 1 give v_p(D_{a/b}) = 1 automatically for every completion.
  Computation (p4num2.py): 100,000 random completions from primes < 200; 5,814 instances of p ∈ P, p | B. Every one had (v_p(a), v_p(b), v_p(D_{a/b})) = (0, 1, 1); v_p(D) (packet's D) was 1 in 4,312, 2 in 900, ≥3 in 602. Concrete completion with p | gcd(B, M): P = {71, 43, 131}, Q = {89, 173}, x = 137, y = 11, p = 131: ratio a/b = 52354017198/9279989013097 with 131 | b, and v_131(D_{a/b}) = 1. So "p ∤ ab" cannot be dropped, and the empirical "0/94 real 1+1 closes have p | G coprime to ab" in the draft is a tautology, not evidence.

Error 2 (at ratio 1 the veto is far stronger than stated). With a = b = 1, Error 1 gives a contradiction outright: p | gcd(B, M) rules out every 1+1 completion regardless of v_p(D). (Same conclusion from 4c(i): By + N = Mx ≡ 0 mod p forces p ∤ B.) Symmetrically q | gcd(A, N) rules it out. So at ratio 1 every core with G = gcd(D, MN) > 1 has no 1+1 close.

Consequences for the draft (chip C2, outside the packet text but load-bearing there): the "14/165 factors with v_p(D) ≥ 2" are vetoed too; the 90.6% figure should be "every state with G > 1" for ratio-1 1+1 closes; the "landing gain when p² | D" (+2 ln p − ln 3) and the advice to target 4 | D at p = 2 for "+0.288 nats" do not apply to 1+1 closes at ratio 1 (2 ∈ P with 2 | B is an outright veto). These should be struck or re-derived.

Generalisation worth recording (ratio 1, any number of fresh primes Y added to Q): with N_Y = ∏Y and B_Y = N_Y Σ_{y∈Y} 1/y, the requirement M | B' reads N_Y B + N B_Y ≡ 0 (mod p); so for p | gcd(B, M) a completion needs p | B_Y. For |Y| = 1, B_Y = 1, which is the veto; for |Y| ≥ 2 it is a nontrivial congruence on the added Q-primes. (Proved here; not computationally tested.)

Second sentence (p² law). Certified: for p ∈ P with p | B, p² | D iff B ≡ pN (mod p²). Proof: write M = pm, B = pβ; D = p(mN − Aβ) and A ≡ m (mod p), so p² | D iff m(N − β) ≡ 0 iff β ≡ N (mod p). Symmetric: for q ∈ Q with q | A, q² | D iff A ≡ qM (mod q²). At ratio a/b the analogue is p² | D_{a/b} iff bB ≡ apN (mod p²).
  Computation: 5,814 P-side and 5,894 Q-side instances, 0 disagreements (P: 1,502 both true, 4,312 both false; Q: 1,438 / 4,456). The ratio-a/b version also 0 failures (p4num.py).

Certifiable replacement for 4d:
"(a) For p ∈ P with p | B, every 1+1 completion (P ∪ {x}, Q ∪ {y}) has v_p(b) = 1 in its reduced ratio a/b. In particular at ratio 1, p | gcd(B, M) (or q | gcd(A, N)) rules out every 1+1 completion. (b) For p ∈ P with p | B: p² | D iff B ≡ pN (mod p²)."

## 4e

VERDICT: ACCEPT WITH FIXES (presentation only).

Certified: adding x, then y, then w to P (ratio-1 gap D, U = MB): the gaps are D1 = Dx − U, D2 = e = (Dx − U)y − Ux, D3 = D' = ew − Uxy. These three polynomial identities hold unconditionally. When D, Dx − U and e are nonzero, with a = x − U/D, b = y − Ux/(Dx − U), c = w − Uxy/e: ab = e/D and D'/D = abc.

Checked in sympy: D1 − (Dx − U), D' − (ew − Uxy) expand to 0; D'/D − abc and ab − e/D simplify to 0. Structure behind it: adding a prime z to P sends (M, A, U) to (Mz, Az + M, Uz) and D to Dz − U.

Fixes: (1) a, b, c clash with the packet's ratio a/b; rename (e.g. α, β, γ). (2) State the nonvanishing conditions for the quotient forms, or state only the polynomial forms D1 = Dx − U, D2 = D1·y − Ux, D3 = D2·w − Uxy.

## 4f (irreducibility)

VERDICT: ACCEPT. Holds for all r ≥ 2 (for r = 2, e_1 = p1 + p2 is linear), over any field.

Proof: f = e_{r−1}(p_1, …, p_r) is homogeneous of degree r − 1 and has degree exactly 1 in each variable. If f = FG with F, G nonconstant, then F, G are homogeneous and each variable occurs in exactly one of them, with degree 1; let S, T (both nonempty) be the variable sets of F, G. Take i ∈ S. The monomial ∏_{k≠i} p_k of f is a product of a monomial of F and one of G; its T-part is ∏_{k∈T} p_k, so deg G = |T|. A multilinear form in the |T| variables of T of degree |T| is c·∏_{k∈T} p_k. Then p_j | f for j ∈ T, but the monomial ∏_{k≠j} p_k of f does not contain p_j: contradiction.

Computation: sympy factor_list over Q returns a single irreducible factor for r = 2..7 (consistent; the proof above covers C).

## Not verified

- I did not re-run the draft's r1_lowram / solutions_v2.csv / states.tsv counts; my Error 1 shows the solutions_v2 "0/94" check is forced by algebra.
- No ratio-1 solutions were tested (none were provided); 4c is proved, not tested.
