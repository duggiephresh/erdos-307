# Referee 2: the elementary support count (the draft note)

> Editor's note. The report as written, anonymised (the referees are numbered 1–4), with details of how the work was
> organised removed; every finding and verdict is kept. File names and line numbers refer to the drafts that were reviewed, which
> are not reproduced. The results, with all repairs applied, are in `two-cycles/support-count/NOTE.md` (claim C81).
> `checks.py` was re-run for this repository (`checks.out`).
> Labels used below: **S9** is the count of C55 as recorded in the author's working notes; **S10** is a related count in those
> notes with saving exp(−c·y^{1/4}/log²y); **the GRH note** is a note giving a support count under GRH, which is not part of this
> repository.

2026-11-30. I wrote this before opening Referee 1's report; anything learned there is in the addendum.

## Verdict: VERIFIED

The theorem, both asymptotic estimates and their constants are correct, and so is C55 for all large y as a consequence. I found no
mathematical error. §3 lists small wording repairs, and none affects the proof.

**There is an easy and much larger improvement** (§2). It keeps the divisibility that gives determination instead of only its
consequence. It gives at most **1.479^{π(y)}** ordered solutions for all large y, against 1.8898…^{(1+o(1))π(y)}. That part is my own
work, it is **UNREFEREED**, and it needs its own referee.

## 1. The seven items

| # | Item | Result |
|---|---|---|
| 1 | Definition, lowest terms, determination, P6 | **Correct, re-derived.** For p ∈ S, A(S) ≡ M(S)/p ≢ 0 (mod p), so gcd(A(S), M(S)) = 1. From A(P)A(Q) = M(P)M(Q): A(P) divides M(Q), and M(Q) divides A(P), so they are equal. The same holds with P and Q swapped. Neither set is empty. Disjointness is automatic: p ∈ P∩Q would give p² dividing A(P)A(Q), which is coprime to p. P determines M(Q), and so Q. **P6:** put a = M(P), b = M(Q) and N = ab = M(U). Then A(U) = A(P)M(Q) + A(Q)M(P) = a² + b², so ab and a² + b² are determined by U, and so is {a, b}. At most two ordered solutions. |
| 2 | Size balance, cases, factor 3 | **Correct.** M(Q) = M(P)σ_P gives θ(Q) = θ(P) + log σ_P, and log σ_P can have either sign. σ_Q ≤ X (in fact <) gives log σ_P ≥ −log X, and that one-sided bound is all the proof uses. X ≥ 31/30 > 1 for y ≥ 5, so {θ(S) ≤ θ/3} lies inside the counted family. Case 2 is strict, which the non-strict family covers. The cases θ(P) ≤ θ/3 and θ(P) > θ/3 cover everything and don't overlap. Their small-set conditions can both hold, which only overcounts. Cost: 1 (P gives Q) + 2 (P6) = 3. This holds for every y ≥ 5. |
| 3 | Hoeffding | **Correct.** The summands lie in [0, log p], the mean is θ/2, and the lower-tail deviation is t = θ/6 − log X, which must be ≥ 0. The bound is exp(−2t²/Σlog²p). With Σlog²p ≤ θ log y, the exponent is at least (1 + o(1))·2(θ/6)²/(θ log y) = (1 + o(1))·θ/(18 log y). PNT (θ ~ y) gives 1/18. Mertens gives X ~ log log y, so log X = O(log log log y). The factor 3 goes into the o(1). |
| 4 | Chernoff | **Correct.** 1[θ(S) ≤ T] ≤ e^{λ(T−θ(S))} gives the stated product. For primes in (y/log y, y], log p/log y = 1 + O(log log y/log y), so p^{−λ} = 1/2 + o(1) uniformly. The other π(y/log y) = o(π(y)) factors are in [1, 2] and contribute e^{o(π(y))}. T/log y = (1/3 + o(1))π(y). With μ = λ log y, e^{μ/3}(1 + e^{−μ}) is smallest at e^{−μ} = 1/2, so this λ is asymptotically optimal. The constant is 3/2^{2/3} = 1.88988… = 2^{H(1/3)}. |
| 5 | Entropy, where it stops, improvement | **The claim is correct as worded** (§2.1), and it's sharp for determination alone. **But the same basic identity gives 1.479** (§2.2–2.3). |
| 6 | C55/S9 and S10 | **Fair, with two precision points.** C55's exponent tends to e^{−2} < 1, so y^{e^{−2}−o(1)} = o(y/log y). Hence the new bound implies **C55's bound on the number of solutions** for all large y. C55 counts unordered pairs and this counts ordered ones, which only helps. (i) It doesn't imply the intermediate bound on #{Q : σ(Q) < 1} in the C55 proof, or S9's separate third-largest-prime bound. (ii) The √y/log y GRH bound is from the GRH note. S10 still has z ≍ y^{1/4}/log y, so its saving is y^{1/4}/log²y. The new bound beats both. The 1/e cap on S9's method is correct: the subsets with no prime ≤ y^a (a > 1/e) already have σ < 1. |
| 7 | Prior art | **Not found in the sources in §4.** P6 and the frame are Bonfioli's (checked in the local copy of his paper). |

## 2. Where the argument stops, and a stronger bound

h is binary entropy in bits. Sets with a subscript L are intersections with L.

### 2.1 The note's barrier is real for determination alone [PROVED]

The size balance gives |P| and |Q| equal up to o(π(y)). min(H(a), H(2a)) on 0 ≤ a ≤ 1/2 is largest where H(a) = H(2a), at
a = 1/3, so the claimed value H(1/3) is right.

It can't be improved using only "P, Q and U each determine the solution". Let 3 | n, and look at ordered partitions of an n-set
into three parts of size n/3. There are 3^{n−o(n)} of them. Choose them greedily, discarding any that shares a first, second or
third part with one already chosen. Each choice removes at most 3·C(2n/3, n/3) = 2^{2n/3+O(1)}. So at least
(3/2^{2/3})^{n−o(n)} remain, and any one part determines the whole partition. (This model has |P| = |Q| but doesn't impose the
exact log X balance.) A better bound therefore needs more arithmetic. The same value is the known capacity of uniquely solvable
puzzles, a related but stronger condition (cited, §4; not used here).

### 2.2 Lemma S (separation) [PROVED]

**Let (P, Q) ≠ (P′, Q′) be solutions with all primes ≤ y. Put D = P△P′ and K = Q∩Q′. Then M(K) < X·M(D), so
θ(P△P′) > θ(Q∩Q′) − log X.** The same holds with P and Q swapped.

*Proof.* P ≠ P′ by determination, so D ≠ ∅. Let c = M(D)(σ_P − σ_{P′}).
- **c is a nonzero integer.** The terms for P∩P′ cancel, leaving c = Σ_{p∈D} ±M(D)/p. For p ∈ D, exactly one term isn't
  divisible by p, so p ∤ c.
- **M(K) divides c.** Let q ∈ K. Then q divides M(Q) = A(P) and M(Q′) = A(P′), and q ∉ P∪P′. So q divides the numerators of
  σ_P and σ_{P′} but not their denominators. Since q ∤ M(D), q divides c. K's primes are distinct, so M(K) | c.
- **|c| < X·M(D).** σ_P and σ_{P′} both lie in (0, X], so their difference is less than X in absolute value.

So M(K) ≤ |c| < X·M(D). ∎

Determination is the case Q = Q′. Lemma S says more: solutions whose Q's overlap a lot must have P's that are far apart. So the
solutions behave like an error-correcting code.

### 2.3 Theorem R [PROVED here, UNREFEREED]

For 0 ≤ a ≤ 1/2 let

    v(a) = a²(1−a) / (2(1−a)² + a²),   δ(a) = (1 − √(1−4v(a)))/2,   G(a) = h(a) − h(δ(a)),   c* = max G.

**Theorem R. As y → ∞, the number of ordered solutions with all primes ≤ y is at most 2^{(c*+o(1))π(y)}. Also
0.5643 < c* < 0.56441 < log₂1.479 (check D), so for all large y the number is at most 1.479^{π(y)}.**

The method is the Elias–Bassalygo one: restrict to a typical cell around a centre, then use Plotkin averaging. Everything needed is
proved below.

**Step 0: large primes.** Let L be the primes in (y/log y, y] and n = |L|. Then n = (1 + o(1))π(y), and for p ∈ L, log p lies in
[log y − log log y, log y]. Split the solutions by how they meet the primes ≤ y/log y. That gives at most
3^{π(y/log y)} = 2^{o(n)} groups. Below, ε = ε(y) → 0 and may change from line to line.
- Let two different solutions be in the same group. Then P△P′ ⊆ L, so θ(P△P′) ≤ |P△P′| log y. Also
  θ(Q∩Q′) ≥ |Q_L∩Q′_L|(log y − log log y). Lemma S gives

      (1)   |P_L△P′_L| ≥ |Q_L∩Q′_L| − εn.

- |θ(P) − θ(Q)| ≤ log X, and the small primes contribute O(y/log y) = o(n log y). So | |P_L| − |Q_L| | ≤ εn.

**Step 1: fix the sizes.** Suppose the theorem fails. Then for some γ > 0 there are arbitrarily large y with more than
2^{(c*+3γ)n} solutions. The groups and the pairs (|P_L|, |Q_L|) number 2^{o(n)}. So for those y, some family F with one group and one
pair of sizes has |F| ≥ 2^{(c*+2γ)n}. Pass to a subsequence with |P_L|/n → a. Then |Q_L|/n → a too, and a ≤ 1/2 because P and Q are
disjoint. Within a group, P_L determines P, and so the solution. So |F| ≤ 2^{(h(a)+o(1))n}, which gives h(a) ≥ c* + 2γ. Since
c* > 0, a > 0.

Here v(a) < a(1−a), because 2(1−a)² + a² − a = (1−a)(2−3a) > 0. So 0 < δ(a) < a. By continuity choose 0 < δ < δ(a) with
h(a) − h(δ) ≤ G(a) + γ ≤ c* + γ. Put v = δ(1−δ) < v(a), r = a/(1−a) and c = (a−δ)/(1−2δ), so 0 < c < 1. v(a) is the
solution of 2v = r²(1−a−v), so

      (2)   η := r²(1−a−v) − 2v > 0.

**Step 2: choose a centre.** Choose C ⊆ L with, up to rounding and o(n) corrections, these cell sizes (divided by n):

| | in P | in Q | in neither |
|---|---|---|---|
| inside C (total c) | c(1−δ) | cδ·r | cδ·(1−r) |
| outside C (total 1−c) | (1−c)δ | (1−c)(1−δ)·r | (1−c)(1−δ)·(1−r) |

The rows and columns have the right sums: c(1−δ) + (1−c)δ = a, and (1−a)r = a. (If a = 1/2, the last column is o(n).) Use the same
exact cell sizes for every solution in F, and let |C| be their sum. Let W ∈ {P, Q, neither} and let Z be the indicator of C. In this table, given 1_P, Z is independent of whether an
element is in Q or neither. Counting type classes, the fraction of sets C of the chosen size that fit a given solution is
2^{−n(I(W;Z)+o(1))}, where

    I(W;Z) = I(1_P;Z) = h(a) − h(δ).

(Given Z, the chance of being in P is 1−δ or δ.) Averaging over C, some C fits a subfamily F_C ⊆ F with

    m := |F_C| ≥ |F|·2^{−n(h(a)−h(δ)+o(1))} ≥ 2^{(γ−o(1))n} → ∞.

**Step 3: average over pairs.** For i ∈ L, let f_i and g_i be the fractions of F_C with i ∈ P and i ∈ Q. Add (1) over the ordered
pairs of different members of F_C, and divide by m². Since Σ|P_L△P′_L| = m²·Σ_i 2f_i(1−f_i) and
Σ|Q_L∩Q′_L| = m²·Σ_i g_i² − m|Q_L|,

      (3)   Σ_i 2f_i(1−f_i) ≥ Σ_i g_i² − |Q_L|/m − εn.

The average of f_i is 1−δ+o(1) on C and δ+o(1) off C. The average of g_i is δr+o(1) on C and (1−δ)r+o(1) off C. x(1−x) is
concave and x² is convex, so

    Σ 2f_i(1−f_i) ≤ (2v + o(1))n,
    Σ g_i² ≥ (r²[cδ² + (1−c)(1−δ)²] + o(1))n = (r²(1−a−v) + o(1))n.

The last equality uses E(1−f)² = E(1−f) − E f(1−f) = 1−a−v. By (3) and (2), 2v + o(1) ≥ 2v + η − a/m − o(1), so
m ≤ a/(η − o(1)) is bounded. But m → ∞, a contradiction. ∎

**The value of c*.** h increases on [0, 1/2]. So does v: its numerator has derivative a(2−3a) ≥ 0 and its denominator has
derivative 6a−4 < 0. Hence δ increases too. So on [a₀, a₁], G ≤ h(a₁) − h(δ(a₀)). Check D applies this on 10,000 intervals with
40-digit decimals (not formal interval arithmetic). It gives c* ≤ 0.564409. The largest grid value is 0.564325, at
a = 0.23965. The base 2^{c*} is between 1.47869 and 1.47879, and the margin below log₂1.479 = 0.564622 is about 2·10⁻⁴.

**Remarks.**
- Theorem R needs no P6, no support count and no GRH. It implies both estimates in the note for large y. The note's bound with
  factor 3 is still useful because it's explicit for every y ≥ 5.
- At a = 1/3, G = 0.514, against H(1/3) = 0.918. Both bounds are exponential in π(y).
- I don't claim 1.479 is the limit. A numerical search over more general centres (2 to 4 symbols, not a certificate) gave about
  0.562 at a = 0.25 and 0.5085 at a = 1/3, only slightly better. I didn't try linear-programming bounds or conditions on three or
  more solutions.
- It doesn't change N(x), decide whether a solution exists, or bound solutions by their third-largest prime.

## 3. Repairs to the draft note (minor; line numbers as of this review)

1. **Lines 47–49, "Where this argument stops".** True, but after §2 a reader could take it as the limit of elementary methods.
   Say that it covers determination alone, and point to Lemma S / Theorem R as unreferred until someone checks them.
2. **Lines 44–45, "the GRH bound".** Cite the GRH note, say "under GRH", and note that S10
   still has the older y^{1/4}/log²y saving. Say that only C55's bound on the number of solutions follows.
3. **Lines 53–54, "required size balance".** Say which balance was tested. The proof uses only the one-sided bound
   θ(Q) ≥ θ(P) − log X. For nonempty disjoint P, Q with primes ≤ 31, I get **91,053** one-sided ordered pairs and **9,054** two-sided
   ones, all covered by the size split. 9,054 isn't the note's 9,055. The addendum covers that difference. It's only about a check.
4. **Line 54, "with floating-point logs".** The four ratios are now confirmed exactly (§5 A), so this can say so.

## 4. Prior art

**Bound of this kind, or Lemma S: not found in** the sources below. This is a limited search, not a claim of novelty.
- **The working notes and this repository.** I searched Markdown, plus some Lean and TeX, for counts by π(y), size balance, Hoeffding, Chernoff, Elias,
  Bassalygo, Plotkin, Hamming, symmetric difference and Q∩Q′. I skipped every review folder, so an earlier count
  recorded only in one of those would be missed. The counts I found were C55/S9, S10/C2, the GRH note and this note. Output was
  capped, so this wasn't an exhaustive read. I searched the local copy of Bonfioli's paper for matching terms but didn't
  reread it in full. His rigidity passage (about l. 431) has N′ = a² + b² and N′ ± 2N = (a ± b)². So P6 is his, and so is
  determination (his frame, per PRIOR_ART.md).
- **Web.** I ran eight generic searches: the problem statement twice, arithmetic-derivative 2-cycles twice, Egyptian fractions
  with codes twice, Giuga and pseudoperfect numbers, and uniquely solvable puzzles. I used search summaries and didn't
  read the papers.
- **Related, from those summaries only:** Conlon et al., arXiv 2404.16016, count subsets of {1..n} with a fixed reciprocal sum
  using entropy, after Steinerberger's 2^{0.93n}. It's the same kind of exponential count for a different problem. For puzzles,
  Cohn–Kleinberg–Szegedy–Umans, arXiv math/0511460, give capacity 3/2^{2/3}, with Coppersmith–Winograd for the matching
  lower bound. Elias–Bassalygo is a standard coding bound.
- **Not reached:** erdosproblems.com/307 (HTTP 403, not retried), Bado's three preprints, MathSciNet, zbMATH and the full text
  of the papers above.

## 5. Checks (`checks.py`, one thread, about 3 seconds)

| Check | Result | What it shows and doesn't show |
|---|---|---|
| **A.** Count the theorem's family, using M(S)³ ≤ M(V)X³ in integers | 3·count/2^{π(y)} = 1.125000, 0.588867, 0.343895, 0.194368, 0.129248 at y = 5, 30, 60, 100, 130. The last four match the note. | Exact for those y. It shows nothing about the asymptotics. At y = 5 the bound is weaker than 2^{π(y)} but still true. |
| **B.** Size split and P6, primes ≤ 31 | Size split: 91,053 one-sided pairs, 0 uncovered. P6: over 173,052 ordered splits, at most 2 with the same U and the same σ_Pσ_Q; none has product 1. | Exact. These aren't solutions. It tests the case split and a more general form of P6 with σ_Pσ_Q = any fixed value. |
| **C.** Lemma S's divisibility step, over all pairs of nonempty subsets of primes ≤ 31, with gcd(A(P), A(P′)) in place of M(K) | 2,094,081 pairs, 230,970 with gcd > 1, 0 failures. Largest gcd/(X·M(D)) is 0.687752. | Exact, and a nontrivial test of the algebra. These aren't solutions, so it doesn't test Theorem R's counting. |
| **D.** c* | See §2.3. | Monotonicity on a grid, with 40-digit decimals. It only checks the constant. |

The unused `two_sided` placeholder line in `checks.py` has no effect on the results. The numerical search in §2.3 was a throwaway
script with random restarts and wasn't saved. Nothing in the proof depends on it.

## 6. What each claim rests on

- **Proved here by hand:** items 1–5, C55's bound on the number of solutions as a consequence (item 6, using C55 as stated), §2.1,
  Lemma S and Theorem R. Theorem R's constant also uses check D.
- **Checked by computer:** A–D, and the unsaved search (a numerical guide only).
- **Standard results used:** PNT, Chebyshev, Mertens, Hoeffding's inequality, Stirling/type counting and Jensen's inequality.
- **Taken from a citation:** puzzle capacity and the related papers (from search summaries), and the attribution of determination to
  Bonfioli (PRIOR_ART.md). The proofs use none of these.
