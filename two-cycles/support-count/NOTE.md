# Counting prime solutions of #307 by their largest prime: support counts and the separation of two solutions

Date 2026-11-30. Claim C81. Status: REFEREED (five referees; §8 says who checked what). Theorems R3 and R4 rest on
Proposition K, which is proved in §5.1 from textbook facts, so they do not depend on a cited coding bound. Proposition K is the
known Kabatiansky–Levenshtein method, not a new bound. The integer divisibility behind Lemma S2 is in Lean (§2.3). The set
counted is conjecturally empty, so every bound below is an upper bound for a set believed to be empty. None of them decides #307,
and none changes the density N(x) of 2-cycles or its shape.

## Summary

Let S(y) be the number of **ordered** solutions (P, Q) of #307 in primes with every prime ≤ y. Then:

| Bound | Result | Valid for | Uses |
|---|---|---|---|
| 3·#{S ⊆ V : θ(S) ≤ θ/3 + log X}, hence 1.8898…^{(1+o(1))π(y)} and 2^{π(y)}·exp(−(1/18 + o(1))·y/log y) | Theorem A (§1) | every y ≥ 5 (the first form) | determination, P6, size balance |
| 2^{(c*+o(1))π(y)} ≤ **1.479^{π(y)}** | Theorem R (§3) | all large y | Lemma S, Elias–Bassalygo and Plotkin |
| 2^{(c₂+o(1))π(y)} ≤ **1.358^{π(y)}** | Theorem R2 (§4) | all large y | Lemma S2, Elias–Bassalygo and Plotkin |
| 2^{(κ(60°)+o(1))π(y)} ≤ **1.321^{π(y)}** | Theorem R3 (§5.2) | all large y | Lemma S2 and Proposition K (§5.1), the Kabatiansky–Levenshtein (KL) method |
| 2^{(κ*+o(1))π(y)} ≤ **1.3204^{π(y)}** | Theorem R4 (§5.4) | all large y | Lemma S2, Proposition K and Lemma C (§5.3), a known type of cap step |

"All large y" means: for y ≥ y₀ with y₀ not computed. The constants are certified by interval arithmetic (§3, §4, §5.2, §5.4).

The new arithmetic input is **Lemma S2** (§2): for two different solutions (P, Q) ≠ (P′, Q′),

  (M(P∩P′)·M(Q∩Q′))² divides M(P′)M(Q) − M(P)M(Q′), which is not 0,

so solutions whose Q's overlap must have P's that differ a lot. The solutions then behave like a code, and standard coding bounds
apply. **Credits:** determination and P6 (§0) are Bonfioli's. The Elias–Bassalygo and Plotkin bounds are standard. Proposition K is
the standard linear-programming method behind the KL bound. The method of Theorem R3, slicing points so that any two in a slice
are nearly 60° apart and then applying KL, follows Helfgott–Venkatesh (J. Amer. Math. Soc. 19 (2006), Prop. 3.7). Lemma C is a
known type of inequality (Sardari–Zargar, Prop. 2.2, and earlier work they credit). See §7.

## 0. Setting and three facts

A **solution** is an ordered pair (P, Q) of finite sets of primes with σ_P·σ_Q = 1, where σ_S = Σ_{p∈S} 1/p. Let y ≥ 5 and let
V be the set of primes ≤ y. Write M(S) = ∏_{p∈S} p, A(S) = M(S)·σ_S (an integer), θ(S) = Σ_{p∈S} log p, θ = θ(V) and
X = Σ_{p≤y} 1/p. Then X ≥ 31/30 > 1.

**(F1) Lowest terms and determination (Bonfioli).** For p ∈ S, A(S) ≡ M(S)/p ≢ 0 (mod p), so gcd(A(S), M(S)) = 1 and
σ_S = A(S)/M(S) is in lowest terms. Hence σ_Pσ_Q = 1 if and only if A(P) = M(Q) and A(Q) = M(P). Both sets are nonempty, and
they are disjoint (a common prime p would give v_p(σ_Pσ_Q) = −2). **P determines Q**: Q is the set of primes dividing A(P). In
the same way Q determines P. (Lean: `Erdos307.forcing`, C2.)

**(F2) At most two ordered solutions per support (Bonfioli; called P6 below).** Put U = P ∪ Q, a = M(P), b = M(Q). Then
ab = M(U) and A(U) = A(P)M(Q) + A(Q)M(P) = a² + b². So U determines ab and a² + b², hence the pair {a, b}, hence {P, Q}. At most
two ordered solutions have support U.

**(F3) Size balance.** M(Q) = A(P) = M(P)σ_P gives θ(Q) = θ(P) + log σ_P. Both σ_P and 1/σ_P = σ_Q are at most X, so
|θ(Q) − θ(P)| ≤ log X. Section 1 uses only the one-sided form θ(Q) ≥ θ(P) − log X.

## 1. Theorem A (explicit for every y ≥ 5)

**Theorem A.** For every y ≥ 5,

  S(y) ≤ 3·#{S ⊆ V : θ(S) ≤ θ/3 + log X}.

Consequently, as y → ∞,

  S(y) ≤ 2^{π(y)}·exp(−(1/18 + o(1))·y/log y)   and   S(y) ≤ (3/2^{2/3})^{(1+o(1))π(y)} = 1.88988…^{(1+o(1))π(y)}.

*Proof.* Let (P, Q) be a solution and U = P ∪ Q. Either θ(P) ≤ θ/3, or θ(P) > θ/3, and then by (F3) and disjointness

  θ(V∖U) = θ − θ(P) − θ(Q) ≤ θ − 2θ(P) + log X < θ/3 + log X.

- If θ(P) ≤ θ/3, the small set S = P determines the solution (F1): at most one solution for each such S.
- Otherwise the small set S = V∖U determines U, and (F2) allows at most two ordered solutions for each U.

Since X > 1, both kinds of S lie in the counted family (the second case is strict, the family is not). The two cases can overlap,
which only overcounts. This gives the factor 1 + 2 = 3.

*Hoeffding.* For a uniformly random S ⊆ V, θ(S) is a sum of independent terms in [0, log p] with mean θ/2. If θ/6 ≥ log X,

  #{S : θ(S) ≤ θ/3 + log X} ≤ 2^{π(y)}·exp(−2(θ/6 − log X)²/Σ_{p≤y} log²p).

With Σ_{p≤y} log²p ≤ θ·log y, θ ~ y (prime number theorem) and log X = O(log log log y) (Mertens), the exponent is at least
(1 + o(1))·θ/(18 log y), and the factor 3 is absorbed in the o(1).

*Chernoff.* For λ > 0 and T = θ/3 + log X, 1[θ(S) ≤ T] ≤ e^{λ(T − θ(S))}, so #{S : θ(S) ≤ T} ≤ e^{λT}·∏_{p≤y}(1 + p^{−λ}). Take
λ = log 2/log y. For the primes in (y/log y, y], p^{−λ} = 1/2 + o(1) uniformly, so their factors are 3/2 + o(1); the other
π(y/log y) = o(π(y)) factors lie in [1, 2]. Also e^{λT} = 2^{(1/3+o(1))π(y)}. The product is (2^{1/3}·3/2)^{(1+o(1))π(y)}. This λ is
asymptotically optimal for the method, and 3/2^{2/3} = 2^{H(1/3)}, where H is the binary entropy in bits. ∎

**Exact values.** Including the factor 3, the bound of Theorem A is 1.125, 0.589, 0.344, 0.194 and 0.129 times 2^{π(y)} at
y = 5, 30, 60, 100 and 130 (exact integer computation, Referee 2, check A). At y = 5 it is weaker than the trivial bound but true.

**Where this argument stops.** If |P| ≈ |Q| ≈ a·π(y), counting by P gives about 2^{H(a)π(y)} and counting by U about
2^{H(2a)π(y)}; the smaller exponent is largest at a = 1/3, which is the constant above. This is sharp **for determination alone**:
there are (3/2^{2/3})^{n−o(n)} ordered partitions of an n-set into three parts of size n/3 in which any one part determines the
partition (greedy choice; Referee 2, §2.1). Going further needs more arithmetic, which Lemma S supplies.

## 2. Separation of two solutions

Let (P, Q) ≠ (P′, Q′) be solutions with all primes ≤ y. Put

  D = P△P′,  J = P∩P′,  K = Q∩Q′,  c = M(D)·(σ_P − σ_{P′}).

### 2.1 Lemma S

**Lemma S.** c is a nonzero integer, M(K) divides c, and |c| < X·M(D). Hence M(K) < X·M(D), that is,
θ(P△P′) > θ(Q∩Q′) − log X. The same holds with P and Q swapped.

*Proof.* By (F1), P ≠ P′ (otherwise Q = Q′), so D ≠ ∅. The terms for J cancel in σ_P − σ_{P′}, so c = Σ_{p∈D} ±M(D)/p. For
p ∈ D exactly one term is not divisible by p, so c is an integer and p ∤ c; in particular c ≠ 0. Let q ∈ K. Since q ∈ Q and
q ∈ Q′, (F1) gives q ∉ P ∪ P′, so q ∤ M(D), while q | M(Q) = A(P) and q | M(Q′) = A(P′). So q divides the numerators of σ_P and
σ_{P′} (in lowest terms) and not their denominators, hence q | c. The primes of K are distinct, so M(K) | c. Finally σ_P and σ_{P′}
lie in (0, X], so |σ_P − σ_{P′}| < X and |c| < X·M(D). The swapped version follows because (Q, P) is also a solution. ∎

What gives determination is c ≠ 0: if Q = Q′ then σ_P = σ_{P′}, so c = 0 and D = ∅. (Determination is **not** the case Q = Q′ of
the inequality, which then reads M(Q) < X·M(P△P′) and is no contradiction.)

### 2.2 Lemma S2

**Lemma S2.** M(K)² divides c. Hence

  M(K)² < X·M(D),   equivalently   (M(J)·M(K))² < X·M(P)·M(P′).      (S2)

The same holds with P and Q swapped.

*Proof.* By Lemma S, c is a nonzero integer with |c| < X·M(D). Since σ_P = 1/σ_Q and σ_{P′} = 1/σ_{Q′},

  σ_P − σ_{P′} = (σ_{Q′} − σ_Q)/(σ_Qσ_{Q′}).

Let q ∈ K. The two terms 1/q cancel in σ_{Q′} − σ_Q, so its q-adic valuation is ≥ 0, while v_q(σ_Q) = v_q(σ_{Q′}) = −1 by lowest
terms (this includes q = 2). So v_q(σ_P − σ_{P′}) ≥ 2, and since q ∤ M(D), q² | c. The primes of K are distinct, so M(K)² | c and
M(K)² ≤ |c| < X·M(D). For the equivalent form multiply by M(J)² and use M(D)·M(J)² = M(P)·M(P′). If K or J is empty its product
is 1, and for K = ∅ the claim 1 < X·M(D) follows from 1 ≤ |c|. The swapped version follows from the solutions (Q, P) and
(Q′, P′). ∎

### 2.3 The integer form, in Lean

Write a = M(P), b = M(Q), a′ = M(P′), b′ = M(Q′). By (F1), σ_P = b/a, so σ_P − σ_{P′} = (a′b − ab′)/(aa′), and with
M(D) = aa′/M(J)² this gives c = (a′b − ab′)/M(J)². So Lemma S2's divisibility is

  (gcd(a, a′)·gcd(b, b′))² = (M(J)·M(K))² divides a′b − ab′,   and   a′b − ab′ ≠ 0.

**Lean** (`lean/Erdos307/TwoSolutions.lean`, standard axioms only): `Erdos307.two_solutions` proves, for two different solutions in
sets of primes, that (gcd(a, a′)·gcd(b, b′))² divides a′b − ab′, that a′b − ab′ ≠ 0, and that
(gcd(a, a′)·gcd(b, b′))² < max(a′b, ab′). It rests on `Erdos307.sq_dvd_det` (the divisibility for admissible sets, that is,
positive and pairwise coprime) and `Erdos307.sq_inter_dvd` (for any two finite sets S, T of positive integers,
M(S∩T)² divides A(T)M(S) − A(S)M(T)). The size bound |c| < X·M(D) of S2, which the counting uses, is **not** in Lean; the Lean
size bound is the weaker one by max(a′b, ab′).

## 3. Theorem R: 1.479^{π(y)}

h is the binary entropy in bits. For 0 ≤ a ≤ 1/2 let

  v(a) = a²(1−a)/(2(1−a)² + a²),  δ(a) = (1 − √(1 − 4v(a)))/2,  G(a) = h(a) − h(δ(a)),  c* = max_{[0,1/2]} G.

**Theorem R.** As y → ∞, S(y) ≤ 2^{(c*+o(1))π(y)}. Moreover 0.56432494 < c* < 0.56433766 < log₂1.479 = 0.56462205…, so
S(y) ≤ 1.479^{π(y)} for all large y (base 2^{c*} between 1.47869 and 1.47879).

The method is the Elias–Bassalygo one: restrict to a typical cell around a centre, then use Plotkin averaging. Everything needed is
proved below. It uses (F1), Lemma S, the size balance, the prime number theorem (or Chebyshev), Mertens and type counting; it uses
neither P6 nor any hypothesis such as GRH.

**Step 0 (large primes).** Let L be the primes in (y/log y, y] and n = |L|; n = (1 + o(1))π(y), and log p ∈ [log y − log log y,
log y] for p ∈ L. Group the solutions by how they meet the primes ≤ y/log y: at most 3^{π(y/log y)} = 2^{o(n)} groups. Below,
ε = ε(y) → 0 may change from line to line. For two different solutions in the same group, P△P′ ⊆ L, so
θ(P△P′) ≤ |P△P′| log y, and θ(Q∩Q′) ≥ |Q_L∩Q′_L|(log y − log log y). Lemma S gives

  (1)  |P_L△P′_L| ≥ |Q_L∩Q′_L| − εn.

The balance (F3), with the small primes contributing O(y/log y) = o(n log y), gives | |P_L| − |Q_L| | ≤ εn.

**Step 1 (fix the sizes).** Suppose the theorem fails. Then for some γ > 0 there are arbitrarily large y with more than
2^{(c*+3γ)n} solutions. The groups and the pairs (|P_L|, |Q_L|) number 2^{o(n)}, so for those y some family F within one group and
with one pair of sizes has |F| ≥ 2^{(c*+2γ)n}. Pass to a subsequence with |P_L|/n → a; then |Q_L|/n → a, and a ≤ 1/2 because P
and Q are disjoint. Within a group P_L determines P, hence the solution, so |F| ≤ 2^{(h(a)+o(1))n} and h(a) ≥ c* + 2γ. Since
c* > 0, a > 0.

Here v(a) < a(1−a), because 2(1−a)² + a² − a = (1−a)(2−3a) > 0, so 0 < δ(a) < a. By continuity choose 0 < δ < δ(a) with
h(a) − h(δ) ≤ G(a) + γ ≤ c* + γ. Put v = δ(1−δ) < v(a), r = a/(1−a) and c = (a−δ)/(1−2δ), so 0 < c ≤ 1/2. Since v(a) solves
2v = r²(1 − a − v) and the left side minus the right strictly increases in v,

  (2)  η := r²(1 − a − v) − 2v > 0,

and η is a constant fixed before y → ∞.

**Step 2 (choose a centre).** Choose C ⊆ L with, up to rounding and o(n) corrections, these cell sizes (divided by n):

| | in P | in Q | in neither |
|---|---|---|---|
| inside C (total c) | c(1−δ) | cδ·r | cδ·(1−r) |
| outside C (total 1−c) | (1−c)δ | (1−c)(1−δ)·r | (1−c)(1−δ)·(1−r) |

The P column sums to c(1−δ) + (1−c)δ = a and the Q column to r(1−a) = a. (If a = 1/2, the last column is o(n).) Use the same
exact cell sizes for every member of F; then |C| is fixed. Let W ∈ {P, Q, neither} and Z the indicator of C; in this table, given
1_P, Z is independent of whether an element is in Q or in neither. Counting type classes, the fraction of sets C of the chosen
size that fit a given solution is 2^{−n(I(W;Z)+o(1))}, with

  I(W;Z) = I(1_P;Z) = h(a) − h(δ)

(given Z, the chance of being in P is 1−δ or δ). Double counting the pairs (solution, C), some C fits a subfamily F_C ⊆ F with

  m := |F_C| ≥ |F|·2^{−n(h(a)−h(δ)+o(1))} ≥ 2^{(γ−o(1))n} → ∞.

**Step 3 (average over pairs).** For i ∈ L let f_i, g_i be the fractions of F_C with i ∈ P and i ∈ Q. Add (1) over the ordered pairs
of different members of F_C and divide by m². Since Σ|P_L△P′_L| = m²·Σ_i 2f_i(1−f_i) (the diagonal contributes 0) and
Σ|Q_L∩Q′_L| = m²·Σ_i g_i² − m|Q_L|,

  (3)  Σ_i 2f_i(1−f_i) ≥ Σ_i g_i² − |Q_L|/m − εn.

Because the type is fixed, the average of f_i is exactly 1−δ+o(1) on C and δ+o(1) off C, and the average of g_i is δr+o(1) on C and
(1−δ)r+o(1) off C. By concavity of x(1−x) and convexity of x²,

  Σ 2f_i(1−f_i) ≤ (2v + o(1))n,   Σ g_i² ≥ (r²[cδ² + (1−c)(1−δ)²] + o(1))n = (r²(1 − a − v) + o(1))n,

the last equality from E(1−f)² = E(1−f) − E f(1−f) = 1 − a − v. Dividing (3) by n, and writing |Q_L|/(mn) = (a + o(1))/m,
(2) gives (a + o(1))/m ≥ η − o(1). So m is bounded, contradicting m → ∞. ∎

**The constant.** v increases on [0, 1/2] (its numerator has derivative a(2−3a) ≥ 0 and its positive denominator has derivative
6a − 4 < 0), so δ increases too, and on [a₀, a₁], G ≤ h(a₁) − h(δ(a₀)). Referee 3's certificate (`certify.py`: integers scaled by
2¹²⁸, every bound rounded outwards, 65,536 cells covering [0, 1/2], lower bound from one exact grid point) gives the enclosure
above; Referee 2's 10,000-interval check with 40-digit decimals (not interval arithmetic) agrees.

**Remarks.** At a = 1/2, (1) describes a binary code of relative distance 1/3 and G(1/2) = 0.255992 is exactly the classical
Elias–Bassalygo value. At a = 1/3, G = 0.514 against H(1/3) = 0.918. No claim is made that 1.479 is the limit of the method.

## 4. Theorem R2: 1.358^{π(y)}

Let v₂(a) = a²(1−a)/((1−a)² + a²), δ₂(a) = (1 − √(1 − 4v₂(a)))/2, G₂(a) = h(a) − h(δ₂(a)), and c₂ = max_{[0,1/2]} G₂.

**Theorem R2.** As y → ∞, S(y) ≤ 2^{(c₂+o(1))π(y)}. Moreover 0.44131694 < c₂ < 0.44133375 < log₂1.358 = 0.44148347…, so
S(y) ≤ 1.358^{π(y)} for all large y.

*Proof.* Follow Theorem R with these changes.
- **Step 0.** Lemma S2 gives |D| log y ≥ θ(D) > 2θ(K) − log X ≥ 2|K_L|(log y − log log y) − log X, so

  (1′)  |P_L△P′_L| ≥ 2|Q_L∩Q′_L| − εn.

  The groups and the size balance do not use S2.
- **Step 1.** Replace c*, G, δ(a) by c₂, G₂, δ₂(a). As before a > 0. Since (1−a)² + a² − a = (1−a)(1−2a) ≥ 0, we have
  0 < v₂(a) ≤ a(1−a), so 0 < δ₂(a) ≤ a, with equality only at a = 1/2 (where δ₂ = 1/2 and G₂ = 0). Choose 0 < δ < δ₂(a) with
  h(a) − h(δ) ≤ G₂(a) + γ ≤ c₂ + γ; then 0 < δ < a, also at a = 1/2, and 0 < c ≤ 1/2. Since v₂(a) solves v = r²(1 − a − v),
  v = δ(1−δ) < v₂(a) gives (2′) η₂ := 2[r²(1 − a − v) − v] > 0.
- **Step 2** is unchanged (it needs only 0 < δ < a ≤ 1/2 and the fixed sizes): m ≥ 2^{(γ−o(1))n}.
- **Step 3.** Adding (1′) over ordered pairs: Σ 2f_i(1−f_i) ≥ 2Σ g_i² − 2|Q_L|/m − εn. The same convexity bounds give
  2v + o(1) ≥ 2r²(1 − a − v) − 2(a + o(1))/m − o(1), so 2(a + o(1))/m ≥ η₂ − o(1), and m is bounded, a contradiction. ∎

*Constant.* v₂ has numerator derivative a(2−3a) ≥ 0 and a positive denominator 1 − 2a + 2a² with derivative 4a − 2 ≤ 0, so v₂ and δ₂
are nondecreasing and the same cell bound applies. The enclosure is Referee 3's certificate; Referee 4 certified it independently
with outward-rounded 40-digit decimal intervals on 581 adaptive cells: 0.4413169 < c₂ ≤ 0.44135 < log₂1.358.

## 5. Theorems R3 and R4: 1.321^{π(y)} and 1.3204^{π(y)}

### 5.1 Proposition K: the asymptotic KL bound, with a proof

Let A(n, φ) be the largest number of points on the unit sphere S^{n−1} ⊂ R^n whose pairwise angles are all at least φ. Here φ is the
full minimum angle (not φ/2). For 0 < φ < π/2 and s = sin φ put

  κ(φ) = ((1+s)/(2s))·log₂((1+s)/(2s)) − ((1−s)/(2s))·log₂((1−s)/(2s)).

With r = (1 − sin φ)/(2 sin φ), this is κ(φ) = (1+r)·log₂(1+r) − r·log₂r. Its derivative in r is log₂((1+r)/r) > 0, and r decreases
continuously from ∞ to 0 as φ goes from 0 to 90°. So κ is positive, continuous and decreasing in φ, and κ(φ) → 0 as φ → 90°.

**Proposition K.** Let n ≥ 4, k ≥ 1 and 0 < θ < π/2, and put s = cos θ. Let λ be the largest zero of the Gegenbauer polynomial of
degree k+1 for S^{n−1}. If s < λ, then

  A(n, θ) ≤ ((1−s)/(λ−s))·(C(n+k−1, k) + C(n+k−2, k−1)).

Consequently, **limsup_{n→∞} (1/n)·log₂A(n, θ) ≤ κ(θ) for every fixed 0 < θ < π/2.**

This is the standard linear-programming (Christoffel–Darboux) method behind the Kabatiansky–Levenshtein bound. **It is not a new
bound**; the proof is written out so that nothing below depends on a paper that was not read.

**Textbook facts used.**
- *Spherical harmonics:* the addition theorem, the orthogonality of the spaces of harmonics of different degrees in L²(S^{n−1}), and
  their dimensions d_j = C(n+j−1, j) − C(n+j−3, j−2) (the second term is 0 for j < 2).
- *The Schur product theorem:* an entrywise product of positive semidefinite matrices is positive semidefinite.
- *Orthogonal polynomials:* the three-term recurrence and norms of the Gegenbauer polynomials, the interlacing of zeros, the
  Christoffel–Darboux identity, and the description of the zeros as the eigenvalues of a Jacobi matrix.
- *Linear algebra:* Cauchy interlacing (or the Rayleigh quotient), and the largest eigenvalue 2cos(π/(L+1)) of the path on L
  vertices, with its positive eigenvector.
- *Stirling's formula* (or the entropy bound on binomial coefficients).

*Proof of the finite bound.* Let ν be the law of t = ⟨x, y⟩ for independent uniform x, y ∈ S^{n−1}. Its density on [−1, 1] is
proportional to (1−t²)^{(n−3)/2}. Let q₀ = 1, q₁, q₂, … be its orthonormal polynomials, with positive leading coefficients. These
are the Gegenbauer polynomials for S^{n−1}, rescaled. Write

  t·q_j = a_{j+1}q_{j+1} + a_jq_{j−1},  with a_j > 0 for j ≥ 1 (and no second term when j = 0).

*(i) Positivity.* Let Y_{j,1}, …, Y_{j,d_j} be an orthonormal basis of the harmonics of degree j. By the addition theorem,
Σ_r Y_{j,r}(x)Y_{j,r}(y) = d_jP_j(⟨x, y⟩), where P_j is a polynomial of degree j with P_j(1) = 1. Squaring and integrating over x
and y gives d_j = d_j²·∫P_j² dν. Harmonics of different degrees are orthogonal, so the P_j are orthogonal under ν. Their leading
coefficients are positive, since P_j(1) = 1 and all their zeros lie in (−1, 1). So q_j = √d_j·P_j, and q_j(1)² = d_j. Hence for
every finite set C ⊂ S^{n−1},

  Σ_{x,x′∈C} q_j(⟨x, x′⟩) = d_j^{−1/2}·Σ_r (Σ_{x∈C} Y_{j,r}(x))² ≥ 0.

With weights c_x on the points, the same identity shows that q_j(⟨x, y⟩) is a positive-definite kernel.

*(ii) Products.* Let i, j ≥ 0. By the Schur product theorem, q_i(⟨x, y⟩)q_j(⟨x, y⟩) is a positive-definite kernel, and it is
continuous. Write q_iq_j = Σ_m c_mq_m. Integrating the kernel against Y_{m,1}(x)Y_{m,1}(y) gives c_m/√d_m, which is nonnegative
because the kernel is positive definite. So c_m ≥ 0: every product of two q's has nonnegative coefficients in the q's.

*(iii) The polynomial.* Let F(t) = Σ_{j≤k} q_j(λ)q_j(t), which has degree k. Zeros of successive q_j interlace, so for each j ≤ k,
λ is larger than every zero of q_j, and q_j(λ) > 0. Since q_{k+1}(λ) = 0, Christoffel–Darboux gives
(t−λ)F(t) = a_{k+1}q_k(λ)q_{k+1}(t). Put

  f(t) = (t−s)F(t)² = a_{k+1}q_k(λ)q_{k+1}(t)F(t) + (λ−s)F(t)².

- By (ii), both terms have nonnegative coefficients in the q's, since the coefficients of F, a_{k+1}q_k(λ) and λ − s are all
  positive. So f does too.
- The first term has mean 0 under ν, because deg F = k < k+1. So the mean of f is f₀ = (λ−s)·Σ_{j≤k} q_j(λ)² > 0.
- f ≤ 0 on [−1, s].

*(iv) The count.* Let C ⊂ S^{n−1} have M points and all angles ≥ θ. By (i) and the first two points of (iii), Σ_{x,x′∈C} f(⟨x, x′⟩)
≥ M²f₀. Different points have ⟨x, x′⟩ ≤ s, so their terms are ≤ 0, and the sum is at most M·f(1). By Cauchy–Schwarz,

  f(1) = (1−s)F(1)² ≤ (1−s)·Σ_{j≤k} q_j(λ)²·Σ_{j≤k} q_j(1)².

Dividing by M·f₀ gives M ≤ ((1−s)/(λ−s))·Σ_{j≤k} d_j. The sum telescopes to C(n+k−1, k) + C(n+k−2, k−1).

*Proof of the asymptotic bound.* The Gegenbauer recurrence and norms, with parameter (n−2)/2, give

  a_j² = j(j+n−3)/((2j+n−2)(2j+n−4)) = (1/4)·(z²−(n−3)²)/(z²−1),  z = 2j+n−3.

This equals (1/4)·(1 − ((n−3)²−1)/(z²−1)), so for n ≥ 4 a_j is nondecreasing in j. The zeros of q_{k+1} are the eigenvalues of
the (k+1)×(k+1) Jacobi matrix with 0 on the diagonal and a₁, …, a_k beside it. Fix L ≥ 2 and take n large enough that k + 1 ≥ L,
where k = ⌈τn⌉ and τ > 0 is fixed. Keep only the last L rows and columns. The entries beside the diagonal are then
a_{k−L+2}, …, a_k, all at least a_{k−L+2}. By Cauchy interlacing, λ is at least the largest eigenvalue of this smaller matrix. The
Rayleigh quotient at the positive eigenvector of the path on L vertices (entries sin(πr/(L+1)) for r = 1, …, L) then gives

  λ ≥ 2a_{k−L+2}·cos(π/(L+1)).

Let n → ∞ with L fixed, so that k − L + 2 = τn + O_L(1), and then let L → ∞:

  liminf_{n→∞} λ ≥ 2√(τ(1+τ))/(1+2τ) = √(1 − (1+2τ)^{−2}).

The right side is more than cos θ exactly when τ > ρ := (1 − sin θ)/(2 sin θ). Fix such a τ. For all large n, λ − s is at least a
positive constant, so the factor (1−s)/(λ−s) is bounded. By Stirling's formula, the binomial factor grows at rate
(1+τ)·log₂(1+τ) − τ·log₂τ. Let τ decrease to ρ. The rate tends to κ(θ), because 1 + ρ = (1 + sin θ)/(2 sin θ). ∎

**Pointwise in the angle.** Proposition K bounds the limsup for each fixed angle. It does not claim that the error is uniform in the
angle. Theorems R3 and R4 do not need that. For each ε, they use one fixed angle φ_ε = arccos(1/2 + ε) for the O_ε(1) ranges, let
y → ∞, and only then let ε → 0. Theorem R4 reaches Proposition K through Lemma C, whose proof also fixes its angle φ before
n → ∞. The limits in the angle use only the continuity of κ and of the sines.

**Sources for the KL bound.** The bound is due to Kabatiansky and Levenshtein. Their 1978 paper was **not read** (its full-text link
returned an access error). With the proof above, it is no longer a dependency. The statement was read in Helfgott–Venkatesh,
J. Amer. Math. Soc. 19 (2006), Prop. 3.7 and (3.26) (range 0 < θ < π/2, minimum angle at least θ, o(1) uniform on closed
subintervals; 0.40141… at π/3), and in Cohn–Zhao, Duke Math. J. 163 (2014) (arXiv:1212.5966), (2.6), which attributes it to
Theorem 4 of the 1978 paper. Both were read in part, as passages of the arXiv versions. Their formula and angle convention match
those above.

### 5.2 Theorem R3: 1.321^{π(y)}

**Theorem R3.** As y → ∞, S(y) ≤ 2^{(κ(60°)+o(1))π(y)}. Moreover κ(60°) = 0.4014135460… < log₂1.321 = 0.40163046…, so S(y) ≤
1.321^{π(y)} for all large y.

*Proof.* Let N = π(y). Map each solution to x ∈ R^N with x_p = √(log p)·(1_P(p) − 1_Q(p)) for p ≤ y, and put U = P ∪ Q, so
|x|² = θ(U). For different solutions,

  ⟨x, x′⟩ = θ(J) + θ(K) − θ(P∩Q′) − θ(Q∩P′) ≤ θ(J) + θ(K) < (θ(P) + θ(P′) + log X)/2,

the last step by (S2) in its logarithmic form. The size balance gives θ(P) ≤ (|x|² + log X)/2, and likewise for P′, so

  ⟨x, x′⟩ < (|x|² + |x′|²)/4 + log X.

Fix a small ε ∈ (0, 1/4) with h(ε) + ε < κ(60°).
- *Small supports.* The solutions with |U| ≤ εN number at most Σ_{k≤εN} C(N, k)·2^k ≤ 2^{(h(ε)+ε)N}.
- *The others.* Then θ(U) is at least the sum of log p over the first ⌈εN⌉ primes, which is ≥ εy/2 for large y, and θ(U) ≤ θ < 2y.
  Split [εy/2, 2y] into O_ε(1) ranges [R, (1+ε)R) of the **squared length** |x|² = θ(U). Within one range, ⟨x, x′⟩ <
  (1+ε)R/2 + log X and |x||x′| ≥ R, so the cosine of the angle between different x, x′ is less than 1/2 + ε/2 + (log X)/R ≤ 1/2 + ε
  once (log X)/R ≤ ε/2, which holds for every range at once for large y (log X = o(y), R ≥ εy/2). A cosine ≤ 0 is covered too.
  Since 1/2 + ε < 1, different solutions give different unit vectors. So the unit vectors of the solutions in one range are at
  pairwise angles of at least φ_ε = arccos(1/2 + ε), and a range holds at most A(N, φ_ε) solutions. By Proposition K at this fixed
  angle, that is at most 2^{(κ(φ_ε)+o(1))N}, with one o(1) for all the ranges.

Let y → ∞, then ε → 0. κ is continuous at 60° and decreasing in the angle (so κ(φ_ε) ≥ κ(60°) > h(ε) + ε), and the limsup of
(1/N)·log₂S(y) is at most κ(60°). ∎

*Constant.* `certify_r4.py` certifies κ(60°) < log₂1.321. It uses only integers and exact fractions, with every rounding an explicit
floor or ceiling. Referees 3, 4 and 5 each checked the inequality with their own interval code (for the rounding in Referee 5's
script, see the editor's note in that report).

Theorem R3 needs no groups, centre or P6. It uses Lemma S2 (with determination, which gives c ≠ 0, and disjointness), the size
balance, the prime number theorem, log X = o(y) and Proposition K. **κ(60°) is the direct KL exponent at 60°, not the best exponent
known for that angle** (Cohn–Zhao, footnote 1, note that (2.6) can be improved below about 63°). Theorem R4 uses a known step of
that kind.

**Method precedent.** Helfgott–Venkatesh bound integral points on elliptic curves by slicing them so that any two points in a slice
are almost 60° apart in the Mordell–Weil lattice, and then applying KL. They follow §4 of H. A. Helfgott, "On the square-free sieve",
Acta Arith. 115 (2004), 349–402 (not read here), and credit the idea that such points stay apart to Silverman (1987) and
Gross–Silverman (1995) (not read here). Theorem R3 is this strategy with Lemma S2 as the gap principle. The general strategy is not
new; only its use on #307, with Lemma S2, was not found in the sources searched (§7).

### 5.3 Lemma C (the cap step)

This is Lemma C of the support-count note. It is not any of the other results called Lemma C in this repository (for example, the
ones cited in C69–C70, C77 and C80).

**Lemma C.** For fixed 0 < θ < θ′ < π/2,

  limsup_{n→∞} (1/n)·log₂A(n, θ) ≤ κ(θ′) + log₂(sin(θ′/2)/sin(θ/2)).

**Credit.** This is a known type of inequality, and no novelty is claimed. Proposition 2.2 of Sardari–Zargar (arXiv:2001.00185;
statement and proof read in part by Referee 4) also implies it when combined with the KL bound. They credit an earlier version to
Sidelnikov and another to Barg–Musin, building on Agrell–Vardy–Zeger (none of these read). Here is a direct proof.

*Proof.* Choose ρ ∈ (0, π/2) with sin ρ = sin(θ/2)/sin(θ′/2), which is less than 1. (This ρ is not the one in §5.1.) Fix
φ ∈ (0, θ′). Let C ⊂ S^{n−1} be a set of A(n, θ) points with all angles ≥ θ. For w ∈ S^{n−1} and η ∈ (0, ρ), let T(w) be the set of
points of S^{n−1} whose angle from w lies in [ρ−η, ρ]. Take different points x, x′ ∈ C ∩ T(w), at angles α and α′ from w. Both
sines are positive. Write x = cos α·w + sin α·u with u a unit vector orthogonal to w, and define u′ in the same way. Since
⟨x, x′⟩ ≤ cos θ,

  ⟨u, u′⟩ ≤ (cos θ − cos α·cos α′)/(sin α·sin α′).

The right side is continuous in (α, α′). At α = α′ = ρ it is 1 − (1 − cos θ)/sin²ρ = 1 − 2sin²(θ′/2) = cos θ′, which is less than
cos φ. So there is an η₀ > 0, depending only on θ, θ′ and φ, such that for η < η₀ every such pair has ⟨u, u′⟩ ≤ cos φ < 1. Fix such
an η. Then different points of C ∩ T(w) have different u's. These lie on the unit sphere S^{n−2} of the space orthogonal to w,
at pairwise angles of at least φ. So |C ∩ T(w)| ≤ A(n−1, φ) for every w.

Now average over a uniformly random w. By rotation invariance, each point of C lies in T(w) with the same probability μ, where

  μ = ∫_{ρ−η}^{ρ} sin^{n−2}t dt / ∫_0^π sin^{n−2}t dt ≥ (η/(2π))·sin^{n−2}(ρ−η/2).

This holds because the denominator is at most π, and sin t increases on [ρ−η/2, ρ], an interval of length η/2. So
A(n, θ)·μ ≤ A(n−1, φ). Apply Proposition K on S^{n−2} at the fixed angle φ. This needs n − 1 ≥ 4, that is n ≥ 5, which holds in
the limit. As n → ∞,

  limsup (1/n)·log₂A(n, θ) ≤ κ(φ) − log₂sin(ρ−η/2).

Let η → 0 first, because η₀ depends on φ. Then let φ → θ′ from below. Since κ is continuous and
−log₂sin ρ = log₂(sin(θ′/2)/sin(θ/2)), the bound follows. ∎

### 5.4 Theorem R4: 1.3204^{π(y)}

For 60° ≤ θ′ < 90° let g(θ′) = κ(θ′) + log₂(2 sin(θ′/2)), and let **κ\* = min_{60° ≤ θ′ < 90°} g(θ′)** (the proof shows that the
minimum exists).

**Theorem R4.** As y → ∞, S(y) ≤ 2^{(κ\*+o(1))π(y)}. Moreover κ\* < 0.400945 < log₂1.3204 = 0.40097504…, so S(y) ≤ 1.3204^{π(y)}
for all large y.

*Proof.* *The minimum exists.* g is continuous, and g(60°) = κ(60°). As θ′ → 90°, g(θ′) → log₂√2 = 1/2 > κ(60°). At cos θ′ = 0.454
(an angle between 60° and 90°), the certified value below gives g(θ′) < 0.400945 < κ(60°). So the minimum is attained at some θ\*
with 60° < θ\* < 90°. Also κ\* = g(θ\*) > 0, since κ(θ\*) > 0 and 2 sin(θ\*/2) > 1.

*The count.* Follow the proof of Theorem R3 with the same N = π(y), vectors, inner-product bound and ranges, but fix
ε ∈ (0, 1/4) with h(ε) + ε < κ\*. Let φ_ε = arccos(1/2 + ε).
- *Small supports.* As in R3, the solutions with |U| ≤ εN number at most 2^{(h(ε)+ε)N}.
- *The others.* As in R3, for large y they fall into O_ε(1) ranges of |x|², each holding at most A(N, φ_ε) solutions. Since
  0 < φ_ε < 60° < θ\* < 90°, Lemma C applies at the fixed angles θ = φ_ε and θ′ = θ\*. So each range holds at most 2^{(E_ε+o(1))N}
  solutions, with one o(1) for all the ranges, where

  E_ε = κ(θ\*) + log₂(sin(θ\*/2)/sin(φ_ε/2)).

Since φ_ε < 60°, sin(φ_ε/2) < 1/2, so E_ε > κ\* > h(ε) + ε, and the small supports do not change the limsup. So the limsup of
(1/N)·log₂S(y) is at most E_ε. Let ε → 0. Then φ_ε → 60° and E_ε → κ(θ\*) + log₂(2 sin(θ\*/2)) = κ\*.

*Constant.* By definition, κ\* is at most g(θ′) for any θ′ with 60° ≤ θ′ < 90°. At cos θ′ = 0.454, Referee 4's interval arithmetic
puts g(θ′) in [0.40094423335, 0.40094423336], which is below 0.400945 and below log₂1.3204. `certify_r4.py` certifies the
same two inequalities, and Referee 5 checked them with a third program. ∎

**Remarks.**
- **The limit of this method.** κ\* > 0.400878 > log₂1.3203 = 0.40086577…, so optimising θ′ in Theorem R4 cannot give 1.3203. This is
  about this method only. It is not a lower bound for S(y) and does not rule out better bounds by other methods. Referee 5 found
  this, but a few steps in that script are not rounded outwards (see the editor's note in that report). `certify_r4.py` certifies it
  without that gap: its 1,343 cells cover 0 ≤ cos θ′ ≤ 1/2 exactly. No referee has reviewed that script.
- **Numerical only** (no proof uses this): the minimum is near θ′ = 62.9975°, with κ\* ≈ 0.4009442331 and 2^{κ\*} ≈ 1.3203718.
- **The gain over R3 is small.** The exponent falls by about 0.00047. This agrees with the literature that Referee 4 read in part:
  Sardari–Zargar (near (8)) say that for angles below 62.997…°, Levenshtein's direct bound is exponentially weaker than the bound
  with the cap step. Cohn–Zhao, footnote 1, also say that (2.6) can be improved below about 63°. That the minimiser θ\* above is
  Sardari–Zargar's angle was checked only numerically.
- Theorem R4 uses what Theorem R3 uses, plus Lemma C. Like R3, it needs no groups, centre, P6 or GRH.

## 6. What these results do and do not do

- **C55.** For all large y, Theorem A (and so each of R, R2, R3, R4) implies C55's bound on the number of solutions,
  2^{π(y)}·exp(−y^{e^{−2}−o(1)}), since y^{e^{−2}−o(1)} = o(y/log y); C55 counts unordered solutions and these count ordered ones,
  which only helps. They do **not** imply C55's intermediate bound on #{Q ⊆ V : σ(Q) < 1}, and they give no bound by the
  third-largest prime of a solution. C55 remains true as stated, and the remark that C55's method cannot pass the exponent 1/e
  still applies to that method.
- **No decision, no density.** Nothing here decides whether a solution exists, and nothing changes N(x) or its shape.
- **No explicit starting point** for Theorems R, R2, R3 and R4, or for the asymptotic forms of Theorem A. The first form of
  Theorem A is explicit for every y ≥ 5. The bound in the first part of Proposition K is explicit, but no y₀ is computed from it.
- **What is used.** Theorem A uses (F1), (F2) and (F3). Theorems R and R2 use (F1), Lemma S or S2 and (F3), not (F2). Theorems R3
  and R4 use (F1), Lemma S2, (F3) and Proposition K, not (F2); R4 also uses Lemma C. The asymptotic results also use standard
  facts: the prime number theorem, Mertens and entropy or type counting, as stated in each section, and the textbook facts of §5.1
  for Proposition K. No cited coding bound is used without proof.
- **Not in Lean:** every counting theorem, Proposition K, Lemma C, the size bounds with X and the numerical constants. Of the
  results in §§1–5, only the integer form in §2.3 is in Lean, with the weaker size bound given there.

## 7. Credits, sources and prior art

- **V. Bonfioli** (see `../../PRIOR_ART.md`): the frame (F1), including determination, and (F2). His rigidity passage has
  N′ = a² + b² and N′ ± 2N = (a ± b)², which is (F2).
- **Elias–Bassalygo and Plotkin**: the restriction to a typical cell and the averaging over pairs in Theorems R and R2 are the
  standard Elias–Bassalygo and Plotkin arguments of coding theory, written out here for this setting.
- **Kabatiansky–Levenshtein**: G. A. Kabatiansky and V. I. Levenshtein, Problemy Peredachi Informatsii 14 (1978), no. 1, 3–25.
  **Not read**, and no longer a dependency. Proposition K (§5.1) proves the asymptotic bound by the standard linear-programming
  (Christoffel–Darboux) method behind theirs. It is not a new bound. Their statement was read in Helfgott–Venkatesh, Prop. 3.7, and
  Cohn–Zhao, (2.6) (§5.1).
- **Helfgott–Venkatesh**, "Integral points on elliptic curves and 3-torsion in class groups", J. Amer. Math. Soc. 19 (2006),
  527–550 (arXiv:math/0405180), Prop. 3.7: the method of Theorem R3 follows theirs (§5.2), and so does Theorem R4, which adds a cap
  step.
- **The cap step (Lemma C)** is a known type of inequality. Sardari–Zargar, arXiv:2001.00185, Prop. 2.2 (statement and proof read
  in part by Referee 4), together with the KL bound, also implies it. They credit Sidelnikov with an earlier version, and
  Barg–Musin, building on Agrell–Vardy–Zeger, with another. **None of these was read**, and no bibliographic details are given
  because none were checked.
- **Related work, not used.** Conlon et al., arXiv:2404.16016, count subsets of {1, …, n} with a fixed reciprocal sum by an entropy
  argument (improving Steinerberger's 2^{0.93n}); it is the same kind of exponential count for a different problem, known here from
  a search summary only. The capacity 3/2^{2/3} of uniquely solvable puzzles (Cohn–Kleinberg–Szegedy–Umans, arXiv:math/0511460;
  search summary only) equals the constant of Theorem A, for a related but stronger condition.
- **Novelty.** Lemma S, Lemma S2, and a bound of the kind of Theorems A, R, R2 and R3 for #307, for 2-cycles of the arithmetic
  derivative or for unit-fraction equations were **not found in the sources searched**: this repository and the working notes behind
  it (text searches, capped), the local copy of Bonfioli's paper (searched for matching terms, not reread in full), and 26
  generic web searches across three referees (search summaries, plus passages of the arXiv papers named above). Those searches
  missed Helfgott–Venkatesh at first, so they can miss real precedents. **Not reached:** erdosproblems.com/307, Bado's preprints,
  MathSciNet, zbMATH and the 1978 KL paper. No novelty claim is made beyond this. In particular, none is made for Proposition K or
  Lemma C, and Theorem R4 adds none to that for Theorem R3.

## 8. Refereeing and checks

The reports are in `../../reviews/support-count/`, with the referees' scripts and outputs.

| Referee | Covers | Verdict |
|---|---|---|
| 1 | Found and proved Theorem A (§1 of that report), while refereeing a different note | Proof given in full |
| 2 | Theorem A, both asymptotic forms, (F1), (F2), the barrier for determination alone; proposed Lemma S and Theorem R | Theorem A **VERIFIED**; repairs to wording only |
| 3 | Lemma S, Theorem R, the constant c* | **VERIFIED**, constant certified; errata E1–E4 (none affects a result); proposed Lemma S2, R2, R3 |
| 4 | Lemma S2, Theorem R2, Theorem R3 (given KL), the constants c₂ and κ(60°) | **VERIFIED** (R3 given the cited KL bound, the only form reviewed there); constants independently certified; errata E1–E5 to Referee 3's text (none affects a result); proved Proposition K, Lemma C and Theorem R4, unrefereed at that point |
| 5 | Proposition K, Lemma C, Theorem R4 and its constant; whether Proposition K gives all that R3 needs | All three **VERIFIED**, and Proposition K gives everything R3 needs, so R3 no longer depends on a cited bound; constants checked independently; two optional clarifications. Took Lemma S2 and R3's inner-product bound as already refereed |

All the repairs are applied above: E1 (determination comes from c ≠ 0), E2 (wording), E3 (the a/m term is |Q_L|/(mn)), E4 (the
certificate replaces the decimal check) of Referee 3, and E1 (Helfgott–Venkatesh precedent), E2 (κ(60°) is the direct KL bound),
E3 (citations), E5 (squared lengths) of Referee 4; E4 of Referee 4 concerns only an analogue used in a test. Both of Referee 5's
clarifications are applied too: L ≥ 2 is fixed and n is large enough that k + 1 ≥ L (§5.1), and Lemma C needs n ≥ 5 (§5.3).

Proposition K, Lemma C and Theorem R4 come from Referee 4's report (its §§3, 4.1 and 4.2). Its labels say UNREFEREED because
Referee 5, who did not write those proofs, reviewed them later. The other results in Referee 4's report that are marked UNREFEREED
or heuristic (its §4.3) were not reviewed and are not claimed here.

| Check | Result | What it shows |
|---|---|---|
| Referee 2, `checks.py` | Theorem A's family counted exactly at y = 5, 30, 60, 100, 130; the case split on all 91,053 one-sided pairs of primes ≤ 31 (0 uncovered); (F2) in a more general form; Lemma S's divisibility on 2,094,081 pairs (0 failures) | Exact finite checks; not solutions, so not a test of the asymptotics |
| Referee 3, `certify.py` | c*, c₂, κ(60°) enclosures | Computer-assisted certificate (not a formal proof) |
| Referee 3, `tests.py` | Lemmas S and S2 on 64 exact solutions of the analogue (u + σ_P)(w + σ_Q) = ±1 (0 failures); abstract families against the finite bounds | Exact; the analogue is not #307 |
| Referee 4, `checks.py` | c₂, κ(60°) and the upper bound κ\* < log₂1.3204 certified independently; analogue tests with q = 2 ∈ K and overlaps (0 failures); the extended ternary Golay code meets the 60° limit exactly; Proposition K's finite bound against 7 known kissing configurations (none exceeds it) | Certificates plus finite checks (Proposition K's values use floating point) |
| `certify_r4.py` (output `certify_r4.out`, in this folder) | κ(60°) < log₂1.321 and log₂1.3203 < 0.400878 < κ\* < 0.400945 < log₂1.3204 | Computer-assisted certificate in integers and exact fractions (not a formal proof, and not reviewed by a referee) |
| Referee 5, `referee_verify.py` | κ(60°) < log₂1.321 and log₂1.3203 < κ\* < 0.400945 < log₂1.3204 in interval arithmetic; Proposition K's polynomial in 4 cases; its finite bound against 12 known spherical codes (none exceeds it); Lemma C's and Proposition K's exponents against the Chabauty–Shannon–Wyner lower bound at 12 angles (no contradiction) | Interval check, not fully outward-rounded (see the editor's note in that report). The other checks use floating point: they would catch gross errors but do not prove the asymptotic bounds, and they say nothing about whether #307 has solutions |
