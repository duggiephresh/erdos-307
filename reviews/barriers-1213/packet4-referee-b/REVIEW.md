# Packet 4 referee report (referee B), 2026-12-13

Reviews claims C124-C128 of section N (packet 4 items 4a-4f (antichain, shared gap primes, the forced 1+1 close, three added primes, irreducibility); statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../barriers/NOTE-5.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Scope: the packet text notation and Packet 4 (4a-4f); for 4d also chip C2 of
the chips note. Scripts were run with the project
.venv under nice -n 15, one process at a time. Scripts are in the scratch folder (p4.py, p4b.py, p4c.py) and are not part of the repo.

Summary

| Item | Verdict |
|---|---|
| 4a | ACCEPT |
| 4b | ACCEPT |
| 4c | ACCEPT WITH FIXES (proof route plus a sharper iff statement) |
| 4d | ACCEPT WITH FIXES. The packet's statement is true, but the draft's general-ratio equation is wrong, the v_p(D)=1 hypothesis is not needed, and the C2 "escape by v_p(D) >= 2" advice is false |
| 4e | ACCEPT (fix the letter clash) |
| 4f | ACCEPT (it also holds for r = 2, and over any field) |

Most serious issue (4d / C2). For p | gcd(B, M) with p ∤ b, **every** 1+1
completion is impossible, whatever v_p(D) is. So the v_p(D) = 1 condition is
redundant, and chip C2's advice to "enforce v_p(D) >= 2 for every p | G" (and the
"+0.288 nats at p = 2" via 4 | D) does **not** rescue a 1+1 close. On the
r1_lowram cores, all 29 of the 32 that have G > 1 are dead for 1+1. That
includes 2 cores where every p | G has v_p(D) >= 2, which C2 would count as
alive. C2's own criterion actually gives 27 cores with some v_p(D) = 1, not 29;
the "29/32" matches the G > 1 count, not the criterion C2 states.

---

## 4a (antichain): ACCEPT

Certified statement: let (P1, Q1) and (P2, Q2) be pairs of finite nonempty prime
sets with P1 ⊆ P2, Q1 ⊆ Q2, and s_{P1}s_{Q1} = s_{P2}s_{Q2} = 1. Then
P1 = P2 and Q1 = Q2.

Proof: s_P is a sum of positive terms, so s_{P2} ≥ s_{P1} with equality iff
P1 = P2, and likewise for Q. All terms are positive, so
s_{P2}s_{Q2} ≥ s_{P1}s_{Q1}, with equality iff both inclusions are equalities.
Disjointness is not used. No gaps. No computation needed.

## 4b: ACCEPT

Certified statement: gcd(D, MN) = gcd(B, M)·gcd(A, N). This holds for all
disjoint P, Q, including D = 0.

Proof: MN is squarefree, so gcd(D, MN) = ∏_{r | MN, r | D} r. For p ∈ P:
A ≡ M/p ≢ 0 (mod p) and p | MN, so D ≡ −AB (mod p), and p | D ⟺ p | B. For
q ∈ Q, by symmetry q | D ⟺ q | A. Because M and N are squarefree and coprime,
gcd(B, M) = ∏_{p∈P, p|B} p and gcd(A, N) = ∏_{q∈Q, q|A} q.

Computation: 20,000 random disjoint (P, Q) drawn from primes < 60 with
|P|, |Q| ≤ 5. 0 failures.

## 4c (forced pair at ratio 1): ACCEPT WITH FIXES

The statement is correct, but the packet does not show the proof route, and the
naive route has a gap. From (Dx − MB)(Dy − NA) = (MN)² alone you **cannot**
read off Dx − MB = N²: any divisor split is a priori possible, and that route
needs gcd(D, MN) = 1, which is what is being proved. Use the forcedness argument:

- Let (P', Q') be any ratio-1 solution and p ∈ P'. Then A' ≢ 0 (mod p) and
  p | A'B' = M'N', so p | B'. Hence M' | B' and N' | A'. Then A'B' = M'N' gives
  A' = N' and B' = M'.
- For P' = P ∪ {x} and Q' = Q ∪ {y}: Ax + M = Ny and By + N = Mx. Eliminating
  gives Dx − MB = N² and Dy − NA = M² (checked symbolically, sympy residual 0).
  Also, if p ∈ P divides B, then By + N ≡ N ≢ 0 (mod p), which contradicts
  M | B'. So gcd(B, M) = 1, and likewise gcd(A, N) = 1. By 4b, gcd(D, MN) = 1.
- Signs: the solution identity forces D > 0 and Dx − MB = MN(1 + x·s_P)/y > 0,
  so there is no ± ambiguity.

Tightened statement I certify. Given disjoint P, Q, a 1+1 ratio-1 completion
exists **iff** all of the following hold:

- D > 0
- D | MB + N²
- x := (MB + N²)/D and y := (NA + M²)/D are primes outside P ∪ Q
- x ≠ y

When these hold, gcd(D, MN) = 1 follows automatically.

Supporting identity (sympy, residual 0): A(MB + N²) − N(NA + M²) = −M·D. So when
gcd(D, N) = 1, D | MB + N² ⟺ D | NA + M², which means y is automatically an
integer once x is. Converse: with these x and y, (Dx − MB)(Dy − NA) = (MN)²
holds identically, and that product identity is equivalent to the solution
equation when D ≠ 0 (sympy: lhs = −D·(solution polynomial)).

Computations:
- The ratio-1 identity (Dx − MB)(Dy − NA) − (MN)² = −D·[(Ax+M)(By+N) − MNxy]
  checks symbolically.
- 300,000 random cores with primes < 200 and gcd(D, MN) = 1, D > 1: 51 had
  D | MB + N², and all 51 also had D | NA + M², as the identity predicts.
- No ratio-1 solutions exist in solutions_v2.csv (0 of 101), so the forced pair
  could not be tested on real solutions. It rests on the proof.

## 4d (v_p veto at general ratios): ACCEPT WITH FIXES

**The equation at ratio a/b.** Read "ratio a/b" as the target: s_{P'}s_{Q'} = a/b
in lowest terms. That is how solutions_v2.csv uses it, e.g. r = 1/29. The draft
writes (Dx − MB)(Dy − AN) = (MN)² and says the veto "holds for general ratio".
That equation is only the ratio-1 equation. The correct one is

  (D_r x − bMB)(D_r y − bAN) = ab·(MN)²,  where D_r := aMN − bAB.

Sympy check: lhs − ab(MN)² = −D_r·[b(Ax+M)(By+N) − aMN·xy], residual 0.
Numeric check: this holds exactly on all 2,396 (core, x, y) splits of the 101
solutions in solutions_v2.csv (both orientations).

**The veto, stronger than stated.** Certified statement: if p ∈ P, p | B, and
p ∤ b, then there is no completion at ratio a/b that adds any number of fresh
primes to P and **exactly one** fresh prime y to Q. In particular there is no
1+1 completion. **No condition on v_p(D) or v_p(D_r) is needed, and p ∤ a is not
needed.**

Proof: let X be the product of the primes added to P. Then
A' = AX + Mδ(X) ≡ AX ≢ 0 (mod p). From bA'B' = aM'N' and p ∤ b, p | M', we get
p | B' = By + N ≡ N (mod p). That is a contradiction, since p ∤ N.

Consequences:
- The packet's sentence as written is true but redundant. The draft's
  valuation proof is valid only once the equation is corrected to the D_r form
  above. It also implicitly suggests that v_p(D) ≥ 2 escapes the veto, which is
  **false**.
- C2's operational advice ("enforce v_p(D) ≥ 2 for every p | G", "4 | D via
  q1 − q3 ≡ 2 (mod 4) for +0.288 nats", "landing gain 2 ln p − ln 3") is void
  for 1+1 closes when p ∤ b. At ratio 1, 4c already says any p | G kills every
  1+1 close.
- r1_lowram recount (32 states, recomputed from the .st files):
  - 29 have G > 1, so all 29 are dead for 1+1 by 4c.
  - 27 have some p | G with v_p(D) = 1. This is C2's criterion, so C2's own
    count should have been 27, not 29.
  - 2 have G > 1 with every v_p(D) ≥ 2. C2 treats these as alive, but they are
    dead too.
  - The headline number 29/32 is right only under 4c's criterion.
- solutions_v2.csv: 0 violations of the strong veto over 2,396 splits. This
  counts p in the core's P side dividing B, or q in the core's Q side dividing A,
  with the prime ∤ b. It matches the draft's "0/94" but is a theorem, not
  evidence.

**The p² law.** Certified statement: for p ∈ P with p | B,
p² | D ⟺ B ≡ pN (mod p²). Proof: write M = pM1 and B = pB1. Then A ≡ M1
(mod p), so D = p(M1N − AB1) ≡ pM1(N − B1) (mod p²), and M1 is a unit mod p.
At general ratio the analogue for D_r is p² | D_r ⟺ bB ≡ apN (mod p²), assuming
p ∤ b.

Computation:
- Ratio 1: 4,833 random cases (p ∈ P, p | B), 0 failures. On r1_lowram the
  source reports 165/165, which I did not re-tally.
- General ratio: 15,761 random cases with random a/b ≤ 40, 0 failures.

Not verified: C2's construction-cost and nat estimates, the states.tsv
comparisons, and the p = 2 "q1 − q3 (mod 4)" criterion. These are outside the
packet item, and the veto result makes the nat accounting moot for 1+1.

## 4e: ACCEPT (with a notation fix)

Certified statement: let P gain fresh primes x, y, w in turn, with Q fixed, and
U = MB. Then:

- D1 = Dx − U = D·a
- D2 = D1·y − Ux = e = D·a·b
- D' = D3 = e·w − Uxy = D·a·b·c

Here a, b, c are as in the packet, and the formulas hold whenever D, Dx − U and
e are nonzero, which the divisions need.

Checks, all symbolic with residual 0: D'/D − abc = 0; ab − e/D = 0;
D' − (ew − Uxy) = 0.

Fixes:
1. The names a and b clash with the ratio a/b in the global notation. Rename
   them, e.g. α, β, γ.
2. D' = ew − Uxy and e = (Dx − U)y − Ux are polynomial identities, so they need
   no nonvanishing or freshness assumptions. Freshness only matters for the
   result to be a valid prime set.
3. Note that U = MB uses the **original** M. Each step subtracts (current M)·B,
   and that equals U, Ux and Uxy at the three steps.

## 4f (the independent write-up's irreducibility): ACCEPT

Certified statement: for r ≥ 2, e_{r−1}(p_1, …, p_r) is irreducible over any
field, so in particular over C. The packet's r ≥ 3 is correct but
conservative: at r = 2 the polynomial is p1 + p2.

Proof: F = p1·e_{r−2}(p2..pr) + p2⋯pr has degree 1 in p1. If F = GH, one factor,
say H, is free of p1, so H divides both coefficients. H | p2⋯pr makes H a
monomial times a constant. But no p_j divides e_{r−2}(p2..pr): the single term
that omits p_j is not divisible by it, and that term exists because r − 1 ≥ 1
variables remain and r − 2 < r − 1. So H is a constant. The argument works over
any field, so it gives absolute irreducibility.

Computation: sympy factor_list over Q and over Q(i) for r = 2..7 gives one
factor each time. This is a sanity check only, since absolute irreducibility
comes from the proof.
