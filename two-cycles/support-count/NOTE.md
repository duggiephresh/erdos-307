# Counting prime solutions of #307 by their largest prime: support counts and the separation of two solutions

Date 2026-11-30. Claim C81. Status: Theorem A, Lemmas S and S2 and Theorems R–R4 are REFEREED (five referees; §8 says who
checked what). Theorems R5, R6 and R7, with Proposition J, Lemma J⁺ and Lemmas Q1–Q4, have had **one independent check each**,
including an independent exact certificate (§8). Theorems R3 and R4 rest on Proposition K, which is proved in §5.1 from textbook
facts, so they do not depend on a cited coding bound. Proposition K is the known Kabatiansky–Levenshtein method, not a new bound.
In the same way, Theorems R5 and R6 rest on Proposition J (§5.6), the known constant-weight linear-programming bound, and Theorem
R7 rests on Lemmas Q1–Q4 (§5.8), the known classical–quantum channel method; both are proved here, and neither is a new coding
bound. The integer divisibility behind Lemma S2 is in Lean (§2.3). The set counted is conjecturally empty, so every bound below is
an upper bound for a set believed to be empty. None of them decides #307, and none changes the density N(x) of 2-cycles or its
shape.

## Summary

Let S(y) be the number of **ordered** solutions (P, Q) of #307 in primes with every prime ≤ y. Then:

| Bound | Result | Valid for | Uses |
|---|---|---|---|
| 3·#{S ⊆ V : θ(S) ≤ θ/3 + log X}, hence 1.8898…^{(1+o(1))π(y)} and 2^{π(y)}·exp(−(1/18 + o(1))·y/log y) | Theorem A (§1) | every y ≥ 5 (the first form) | determination, P6, size balance |
| 2^{(c*+o(1))π(y)} ≤ **1.479^{π(y)}** | Theorem R (§3) | all large y | Lemma S, Elias–Bassalygo and Plotkin |
| 2^{(c₂+o(1))π(y)} ≤ **1.358^{π(y)}** | Theorem R2 (§4) | all large y | Lemma S2, Elias–Bassalygo and Plotkin |
| 2^{(κ(60°)+o(1))π(y)} ≤ **1.321^{π(y)}** | Theorem R3 (§5.2) | all large y | Lemma S2 and Proposition K (§5.1), the Kabatiansky–Levenshtein (KL) method |
| 2^{(κ*+o(1))π(y)} ≤ **1.3204^{π(y)}** | Theorem R4 (§5.4) | all large y | Lemma S2, Proposition K and Lemma C (§5.3), a known type of cap step |
| 2^{(2g(1/9)+o(1))π(y)} ≤ **1.29648^{π(y)}** | Theorem R5 (§5.7) | all large y | Lemma S2 and Proposition J (§5.6), the constant-weight linear-programming bound |
| 2^{(0.367126+o(1))π(y)} ≤ **1.28978^{π(y)}** | Theorem R6 (§5.7) | all large y | Lemma S2, size balance, Proposition J and Lemma J⁺ (§5.6), after fixing some primes of P and of Q |
| 2^{(0.3518543+o(1))π(y)} ≤ **1.2762^{π(y)}** | Theorem R7 (§5.9) | all large y | Lemma S2, size balance and Lemmas Q1–Q4 (§5.8), a classical–quantum channel bound |

"All large y" means: for y ≥ y₀ with y₀ not computed. The constants are certified by computer with outward rounding (§3, §4,
§5.2, §5.4, §5.7, §5.9); the certificates for §5.4, §5.7 and §5.9 use only integers and exact fractions.

The new arithmetic input is **Lemma S2** (§2): for two different solutions (P, Q) ≠ (P′, Q′),

  (M(P∩P′)·M(Q∩Q′))² divides M(P′)M(Q) − M(P)M(Q′), which is not 0,

so solutions whose Q's overlap must have P's that differ a lot. The solutions then behave like a code, and standard coding bounds
apply. **Credits:** determination and P6 (§0) are Bonfioli's. The Elias–Bassalygo and Plotkin bounds are standard. Proposition K is
the standard linear-programming method behind the KL bound. The method of Theorem R3, slicing points so that any two in a slice
are nearly 60° apart and then applying KL, follows Helfgott–Venkatesh (J. Amer. Math. Soc. 19 (2006), Prop. 3.7). Lemma C is a
known type of inequality (Sardari–Zargar, Prop. 2.2, and earlier work they credit). Proposition J is the constant-weight form of
the McEliece–Rodemich–Rumsey–Welch linear-programming bound. The channel method of Theorem R7 follows Alrabiah–Guruswami and
Akhiiarov–Boyvalenkov–Cherkashin–Raigorodskii; the proofs here are self-contained. See §7.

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

## 5. Theorems R3–R7: from 1.321^{π(y)} to 1.2762^{π(y)}

§§5.1–5.4 treat solutions as points on a sphere (Theorems R3 and R4). §§5.5–5.9 treat them as binary constant-weight words
(Theorems R5 and R6) and as ternary words sent through a classical–quantum channel (Theorem R7).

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

### 5.5 The reduction to codes (used by Theorems R5, R6 and R7)

Let N = π(y), let L be the set of primes in (y/log y, y], l = |L| and ℓ_y = (log log y)/log y. As in Step 0 of Theorem R,
l = (1 + o(1))N and (1 − ℓ_y)·log y ≤ log p ≤ log y for p ∈ L. Write P_L = P ∩ L, and so on.

A **piece** is the set of solutions with a given P ∖ L, a given Q ∖ L and given sizes w_P = |P_L| and w_Q = |Q_L|. There are at
most 3^{π(y/log y)}·(N+1)² = 2^{o(N)} pieces. In a piece, (P_L, Q_L) determines (P, Q), P△P′ = P_L△P′_L and Q△Q′ = Q_L△Q′_L.

To a solution in a piece attach the **binary word** (1_{P_L}, 1_{Q_L}) ∈ {0, 1}^{2l} and the **ternary word** in {0, +, −}^L that
has + on P_L, − on Q_L and 0 elsewhere. The binary word has weight W = w_P + w_Q, and **W ≤ l** because P and Q are disjoint. The
Hamming distance of two binary words is

  d_H = |P_L△P′_L| + |Q_L△Q′_L|.

On ternary words this is the **cost** dist(x, x′) = Σ_i (1[g_+(x_i) ≠ g_+(x′_i)] + 1[g_−(x_i) ≠ g_−(x′_i)]), where g_+(x) = 1[x = +] and
g_−(x) = 1[x = −]: a coordinate costs 1 when one word has 0 and the other + or −, 2 when one has + and the other −, and 0 when they
agree.

**Lemma D.** There is Δ_y = O(N·ℓ_y) = o(N), the same for all pieces and all pairs, such that:
1. for two different solutions in one piece, |P_L△P′_L| > 2|Q_L∩Q′_L| − Δ_y and |Q_L△Q′_L| > 2|P_L∩P′_L| − Δ_y;
2. hence d_H > W − Δ_y for two different solutions in one piece;
3. |w_P − w_Q| ≤ Δ_y for every solution.

*Proof.* (1) Lemma S2 in logarithmic form is 2θ(Q∩Q′) < θ(P△P′) + log X. In a piece, θ(P△P′) ≤ |P_L△P′_L|·log y and
θ(Q∩Q′) ≥ |Q_L∩Q′_L|·(1 − ℓ_y)·log y. Divide by log y and use |Q_L∩Q′_L| ≤ N:
|P_L△P′_L| > 2|Q_L∩Q′_L| − 2Nℓ_y − (log X)/log y. The second inequality is the same for the solutions (Q, P) and (Q′, P′).
(2) |P_L△P′_L| = 2(w_P − |P_L∩P′_L|) and |Q_L△Q′_L| = 2(w_Q − |Q_L∩Q′_L|). Adding the first inequality of (1) to the second
identity gives d_H > 2w_Q − Δ_y; in the same way d_H > 2w_P − Δ_y. The larger of 2w_P and 2w_Q is at least W. (This step does not
use the size balance.)
(3) By (F3), |θ(P) − θ(Q)| ≤ log X, and the primes ≤ y/log y contribute O(y/log y) to each θ (Chebyshev), so
|θ(P_L) − θ(Q_L)| ≤ log X + O(y/log y). Since w_P(1 − ℓ_y)log y ≤ θ(P_L) ≤ w_P·log y, and likewise for Q,
(w_P − w_Q)·log y ≤ θ(P_L) − θ(Q_L) + 2Nℓ_y·log y for large y. Dividing by log y gives w_P − w_Q = O(Nℓ_y), and the same with P and
Q swapped. Let Δ_y be the largest of the error terms. ∎

### 5.6 Proposition J: the constant-weight linear-programming bound, with a proof

h is the binary entropy in bits. For 0 ≤ x ≤ 1 let g(x) = h((1 − √(1−x))/2); g is increasing and g(0) = 0. For 0 < α ≤ 1/2 and
0 < δ ≤ 1 (a relative weight and a relative Hamming distance) put

  ϱ(α, δ) = 4α(1−α) − δ(2−δ),  u(α, δ) = √ϱ(α, δ) − δ (when ϱ ≥ 0),
  Γ(α, δ) = g(u²) if ϱ ≥ 0 and u > 0, and Γ(α, δ) = 0 otherwise.

*Properties of Γ.* When ϱ ≥ 0, u is > 0, = 0 or < 0 according as δ/2 is <, = or > α(1−α); at ϱ = 0, u = −δ < 0. So Γ is
continuous. Where ϱ ≥ 0, u increases with α ≤ 1/2 and decreases with δ ≤ 1, and g is increasing, so **Γ is nondecreasing in α on
(0, 1/2] and nonincreasing in δ on (0, 1]**.

Let A(n, 2d, a) be the largest number of a-element subsets of {1, …, n} whose pairwise Hamming distances |x△y| are all at least 2d.

Fix integers 1 ≤ a ≤ n/2 and let Ω be the set of a-element subsets of {1, …, n}. For x, y ∈ Ω let t(x, y) = a − |x∩y| ∈ {0, …, a}
(half the Hamming distance), and let v_t = C(a, t)·C(n−a, t), the number of y at distance t from a fixed x. For functions on the
grid {0, …, a} put ⟨F, F′⟩ = |Ω|^{−1}·Σ_t v_t F(t)F′(t); this is an inner product on polynomials of degree ≤ a. Let
ω = n/(a(n−a)) and z(t) = 1 − ωt. For 0 ≤ j ≤ a−1 (and for ν_j also j = a) put

  μ_j = (n−j+1)(a−j)(n−a−j)/((n−2j+1)(n−2j)),  ν_j = j(a−j+1)(n−a−j+1)/((n−2j+2)(n−2j+1)),
  c_j = 1 − ω(μ_j + ν_j),  b_j = ω·√(μ_jν_{j+1}).

For 0 ≤ k ≤ a−1 let J_{k+1} be the (k+1)×(k+1) symmetric tridiagonal matrix with diagonal c_0, …, c_k and off-diagonal
b_0, …, b_{k−1}, and let λ be its largest eigenvalue.

**Proposition J.** (i) Let d ≥ 1 and s = 1 − ωd. If λ > s, every C ⊆ Ω whose pairwise Hamming distances are all ≥ 2d has

  |C| ≤ ((1−s)/(λ−s))·C(n, k).

This holds also when s < 0.

(ii) Let K be a compact subset of {(α, δ_J) : 0 < α ≤ 1/2, 0 < δ_J < α(1−α)}. As n → ∞, uniformly for (a/n, d/n) ∈ K,

  (1/n)·log₂A(n, 2d, a) ≤ Γ(a/n, 2d/n) + o_K(1).

This is the constant-weight form of the McEliece–Rodemich–Rumsey–Welch linear-programming bound (§7). **It is not a new bound**;
the proof is written out, as for Proposition K, so that nothing below depends on a statement from the literature.

**Textbook facts used.** The spectral theorem; the Schur product theorem; Perron–Frobenius for a symmetric tridiagonal matrix with
positive off-diagonal entries; for a three-term recurrence with positive off-diagonal coefficients, that the zeros of the (k+1)th
polynomial are the eigenvalues of J_{k+1} and the Christoffel–Darboux identity; Cauchy interlacing and the Rayleigh quotient; the
largest eigenvalue 2cos(π/(L+1)) of the path on L vertices, with its positive eigenvector; and C(n, k) ≤ 2^{n·h(k/n)}.

*Proof of (i).*

*(a) The polynomials.* Let φ_i(t) = t(t−1)⋯(t−i+1) and, for functions on the grid,

  (𝒟F)(t) = (a−t)(n−a−t)·(F(t+1) − F(t)) + t²·(F(t−1) − F(t)).

The coefficients vanish where a term would leave the grid, and v_t(a−t)(n−a−t) = v_{t+1}(t+1)², so 𝒟 is symmetric for ⟨·,·⟩. The
identities φ_i(t+1) − φ_i(t) = iφ_{i−1}(t), φ_i(t−1) − φ_i(t) = −iφ_{i−1}(t−1), tφ_{i−1}(t−1) = φ_i(t) and tφ_i = φ_{i+1} + iφ_i give

  𝒟φ_i = i(a−i+1)(n−a−i+1)·φ_{i−1} − i(n+1−i)·φ_i.

The numbers Λ_j = j(n+1−j) strictly increase for j ≤ a (Λ_{j+1} − Λ_j = n − 2j > 0 for j < a). So for each j ≤ a, 𝒟 has, up to
scale, exactly one eigenpolynomial of degree j, with eigenvalue −Λ_j. Let R_j be the one with R_j(0) = 1. Solving for its
coefficients gives R_j = Σ_i r_iφ_i with r_0 = 1 and r_{i+1} = −(j−i)(n+1−j−i)·r_i/((i+1)(a−i)(n−a−i)); these r_i are nonzero for
i ≤ j. The R_j are orthogonal, as eigenvectors of a symmetric operator with distinct eigenvalues, so they are the orthogonal
polynomials of the weight v, normalised by R_j(0) = 1. As functions of t they are **Hahn** polynomials.

*(b) The recurrence.* Let 0 ≤ j ≤ a−1. Then tR_j has degree j+1 ≤ a and is orthogonal to R_i for i < j−1, so it is a combination
of R_{j+1}, R_j and R_{j−1}. It vanishes at t = 0 and every R_i(0) = 1, so

  −tR_j = μR_{j+1} − (μ+ν)R_j + νR_{j−1}  (ν = 0 if j = 0)

for some μ and ν. The leading coefficient of R_j is (−1)^j·∏_{l<j}(n+1−j−l)/((a−l)(n−a−l)); comparing leading coefficients gives
μ = μ_j. At t = 1, R_j(1) = 1 − Λ_j/(a(n−a)), and the recurrence gives μ_j(n−2j) − ν(n−2j+2) = a(n−a) − Λ_j = (a−j)(n−a−j) − j,
hence ν = ν_j. For 0 ≤ j ≤ a−1 every denominator is positive (n − 2j ≥ 2), and μ_j > 0, ν_{j+1} > 0.

*(c) Projectors and ranks.* For 0 ≤ j ≤ a let W_j be the span of the functions x ↦ 1[T ⊆ x] on Ω with |T| = j. These spaces are
nested (for |T| = j−1, 1[T ⊆ x] is a multiple of Σ_{p∉T}1[T∪{p} ⊆ x]), and W_a contains every function on Ω. Let E_j be the
orthogonal projector onto W_j ⊖ W_{j−1} (W_{−1} = 0). Each W_j is invariant under the permutations of {1, …, n}, so
|Ω|·E_j(x, y) = Q_j(t(x, y)) for some function Q_j on the grid.
- *deg Q_j ≤ j.* Average a function of W_j that depends only on t(x₀, ·) over the permutations fixing x₀. Each 1[T ⊆ ·] averages to a
  combination of the functions C(a−t, i)·C(t, j−i), which are polynomials of degree ≤ j in t. The rows of E_j are of this kind.
- *E_j ≠ 0.* W_j contains Σ_{T⊆x₀, |T|=j}1[T ⊆ x] = C(a−t, j), which has degree exactly j ≤ a. It is not in W_{j−1}, whose functions
  of t have degree ≤ j−1, since a polynomial of degree ≤ a is determined by its a+1 grid values.
- *Norms.* E_iE_j = δ_{ij}E_j gives ⟨Q_i, Q_j⟩ = δ_{ij}Q_j(0), and Q_j(0) = trace E_j = rank E_j > 0. So the Q_j are nonzero,
  orthogonal and of degree ≤ j; hence Q_j = m_jR_j with **m_j := Q_j(0) = rank E_j**, and ⟨R_j, R_j⟩ = 1/m_j.
- *Ranks.* Pair the recurrence for −tR_j with R_{j+1}, and the one for −tR_{j+1} with R_j. Multiplication by t is symmetric, so
  μ_j⟨R_{j+1}, R_{j+1}⟩ = ν_{j+1}⟨R_j, R_j⟩ for j+1 ≤ a−1, that is, m_{j+1}/m_j = μ_j/ν_{j+1} = (n−j+1)(n−2j−1)/((j+1)(n−2j+1)).
  With m_0 = 1, induction gives m_j = C(n, j)(n−2j+1)/(n−j+1) = C(n, j) − C(n, j−1) for j ≤ a−1. These sum to C(n, a−1). The E_j add
  up to the identity, so the ranks sum to C(n, a), and m_a = C(n, a) − C(n, a−1) too. In particular m_{j+1}/m_j = μ_j/ν_{j+1} also
  for j = a−1, and **Σ_{j≤k} m_j = C(n, k)**.

*(d) Orthonormal form and positivity.* Put q_j = √m_j·R_j, viewed as a polynomial in z = z(t). From (b),
zR_j = ωμ_jR_{j+1} + c_jR_j + ων_jR_{j−1}, so for 0 ≤ j ≤ a−1

  z·q_j = b_jq_{j+1} + c_jq_j + b_{j−1}q_{j−1}  (no last term for j = 0),  b_j = ωμ_j√(m_j/m_{j+1}) = ω√(μ_jν_{j+1}) > 0,

using (c) at every j ≤ a−1, including j = a−1. The q_j are orthonormal, q_j = √m_j at z = 1 (t = 0), and their leading
coefficients in z are positive (each b_j > 0). For every C ⊆ Ω,

  Σ_{x,y∈C} q_j(z(t(x, y))) = |Ω|·m_j^{−1/2}·‖E_j1_C‖² ≥ 0.

*(e) Krein, on the grid.* An invariant kernel F(t(x, y)) equals |Ω|·Σ_r F_r m_r^{−1/2}E_r, where F = Σ_r F_rq_r **as functions on the
a+1 grid points**, and it is positive semidefinite exactly when every F_r ≥ 0. The kernels q_i(z(t(x, y))) are positive
semidefinite, so by the Schur product theorem so is their entrywise product. Hence, on the grid, every product q_iq_j is a
combination of the q_r with nonnegative coefficients. When i + j > a this holds on the grid only, not as an identity of
polynomials. Nothing below needs more: the double sums, the value at t = 0 and the mean use grid values only, and the one identity
used off the grid, Christoffel–Darboux at z = λ, involves degrees ≤ k+1 ≤ a.

*(f) The bound.* By (d), the zeros of q_{k+1} are the eigenvalues of J_{k+1}, and at each zero the vector (q_0, …, q_k) is an
eigenvector; so λ is the largest zero of q_{k+1}. The off-diagonal entries of J_{k+1} are positive, so by Perron–Frobenius its
eigenvector for λ has all entries of one sign; since q_0 = 1, **q_j(λ) > 0 for j ≤ k**. Let F(z) = Σ_{j≤k}q_j(λ)q_j(z). By
Christoffel–Darboux and q_{k+1}(λ) = 0, (z − λ)F(z) = b_kq_k(λ)q_{k+1}(z), so

  f(z) := (z − s)F(z)² = b_kq_k(λ)·q_{k+1}(z)F(z) + (λ − s)·F(z)².

By (e), f has nonnegative coefficients in the q_r on the grid, and its q_0-coefficient is f_0 = (λ − s)·Σ_{j≤k}q_j(λ)² > 0, because
q_{k+1} is orthogonal to F. Two different members of C have t ≥ d, so z ≤ s and f(z) ≤ 0. By (d) and then Cauchy–Schwarz,

  |C|²·f_0 ≤ Σ_{x,y∈C} f(z(t(x, y))) ≤ |C|·f(1) = |C|(1−s)F(1)² ≤ |C|(1−s)·Σ_{j≤k}q_j(λ)²·Σ_{j≤k}m_j.

Divide by |C|·f_0 and use Σ_{j≤k}m_j = C(n, k). The condition d ≤ a(n−a)/n (that is, s ≥ 0) was not used. ∎

*Proof of (ii).* Write α = a/n, x = α(1−α), δ_J = d/n and δ = 2δ_J, and for 0 < β < α put b = √(β(1−β)), M = (α−β)(1−α−β) =
x − b² and ζ(β) = (x − b²)/(1 + 2b).
- *Limits.* For j = βn + O_L(1), μ_j/n → (1−β)M/(1−2β)² and ν_j/n → βM/(1−2β)², uniformly on K. So c_j → 1 − M/(x(1−2β)²) and
  b_j → bM/(x(1−2β)²).
- *Eigenvalue.* Let k = ⌈βn⌉. By Cauchy interlacing, λ is at least the largest eigenvalue of the last L×L block of J_{k+1}. The
  Rayleigh quotient at the positive eigenvector of the path on L vertices (entries sin(πr/(L+1))) gives
  λ ≥ 1 − (M/(x(1−2β)²))·(1 − 2b·cos(π/(L+1))) − o_L(1). As L → ∞ the main term tends to 1 − ζ(β)/x, because
  (1−2β)² = (1−2b)(1+2b).
- *Where λ > s.* Here s = 1 − δ_J/x, so the limit exceeds s exactly when ζ(β) < δ_J. This is (b + δ_J)² > x − δ_J(1−δ_J), that is,
  2b > u, where u = 2(√(x − δ_J(1−δ_J)) − δ_J) = u(α, δ). On K, 0 < u < 2√x ≤ 1, so the condition is β > B := (1 − √(1−u²))/2,
  and h(B) = g(u²) = Γ(α, δ). At β = α, ζ = 0 < δ_J, so B < α.
- *Uniformity.* B and α − B are continuous on K and min_K(α − B) > 0. Take 0 < ε < ½·min_K(α − B) and β = B + ε, so that β ≥ ε,
  α − β ≥ ε and 1 − 2β ≥ 2ε on K. The margin (δ_J − ζ(B + ε))/x is continuous and positive on K, so it is at least some η_ε > 0.
  Choose L so that the loss M·2b(1 − cos(π/(L+1)))/(x(1−2β)²) is ≤ η_ε/3 on K. Then take n so large that L ≤ k ≤ a−1 and the other
  errors total ≤ η_ε/3. So λ − s ≥ η_ε/3, and 1 − s = δ_J/x < 1, so (1−s)/(λ−s) ≤ 3/η_ε. With C(n, k) ≤ 2^{n·h(k/n)} (k/n < 1/2),
  part (i) gives (1/n)·log₂A(n, 2d, a) ≤ h(B + ε) + o(1) uniformly on K. Let ε ↓ 0; h is uniformly continuous. ∎

**Lemma J⁺ (the edge).** Fix 0 < η < 1/2. As n → ∞, uniformly over integers n, a, d with η ≤ a/n ≤ 1/2 and η ≤ d/n ≤ 1/2,

  (1/n)·log₂A(n, 2d, a) ≤ Γ(a/n, 2d/n) + o_η(1).

Proposition J(ii) alone does not give this. Theorems R5 and R6 use points with d/n near, at or beyond α(1−α) (for example
d/n ≈ α/2 with α near 1/2, where α(1−α) − α/2 = α(1/2 − α) → 0), and no compact K as in (ii) contains them.

*Proof.* Let α = a/n, x = α(1−α) ≥ η/2 and δ_J = d/n. Fix 0 < τ < η/8, put δ* = min(δ_J, x − τ) and d′ = ⌊δ*n⌋ ≤ d. A family with
distances ≥ 2d also has distances ≥ 2d′, so A(n, 2d, a) ≤ A(n, 2d′, a). Since δ* ≥ 3η/8, for large n the point (α, d′/n) lies in
the compact set {η ≤ α ≤ 1/2, η/4 ≤ δ_J ≤ α(1−α) − τ}, so Proposition J(ii) bounds the exponent by Γ(α, 2d′/n) + o_{τ,η}(1), which
is Γ(α, 2δ*) + o_{τ,η}(1) by uniform continuity, as 0 ≤ δ* − d′/n < 1/n.
- If δ_J ≤ x − τ, then δ* = δ_J.
- Otherwise put e = x − τ. Then u(α, 2e)/2 = √(x − e + e²) − e = √(τ + e²) − e ≤ √τ, so Γ(α, 2δ*) ≤ g(4τ) ≤ Γ(α, 2δ_J) + g(4τ)
  (4τ < 1/4, so g(4τ) is defined).

In both cases the exponent is at most Γ(α, 2δ_J) + g(4τ) + o_{τ,η}(1). Let n → ∞, then τ ↓ 0, and use g(4τ) → 0. ∎

### 5.7 Theorems R5 and R6: 1.29648^{π(y)} and 1.28978^{π(y)}

**Theorem R5.** As y → ∞, S(y) ≤ 2^{(2g(1/9)+o(1))π(y)}, where 2g(1/9) = 2h(1/2 − √2/3) lies in
[0.37459719713754490073, 0.37459719713754490074]. So S(y) ≤ 1.2964776^{π(y)} < 1.29648^{π(y)} for all large y.

Theorem R5 is the plain constant-weight bound: the binary words of one piece form a constant-weight code, and Proposition J bounds
it. It is the first step towards Theorem R6.

*Proof.* Take a piece (§5.5), with words of length n = 2l and weight W, and let α = W/n ≤ 1/2.
- If α ≤ 1/100, the piece has at most C(n, W) ≤ 2^{n·h(1/100)} ≤ 2^{2h(1/100)·N} solutions, and 2h(1/100) ≤ 0.161586271792.
- If α > 1/100, put d = ⌈(W − Δ_y)/2⌉. Distances between words of equal weight are even, so Lemma D(2) gives d_H ≥ 2d. Also
  2d/n = α − o(1) uniformly, so for large y, 1/250 ≤ d/n ≤ 1/2, and Lemma J⁺ applies with η = 1/250. As Γ is uniformly continuous on
  {1/250 ≤ α ≤ 1/2, 1/125 ≤ δ ≤ 1}, the piece has at most 2^{n(Γ(α, α) + o(1))} solutions.
- At δ = α, ϱ = 2α − 3α² and u = √(2α − 3α²) − α ≥ 0 for α ≤ 1/2. Since (α + 1/3)² − (2α − 3α²) = (2α − 1/3)² ≥ 0, **u ≤ 1/3, with
  equality only at α = 1/6**. So Γ(α, α) ≤ g(1/9).

So each piece has at most 2^{n(g(1/9)+o(1))} ≤ 2^{N(2g(1/9)+o(1))} solutions. There are 2^{o(N)} pieces, and
2h(1/100) < 2g(1/9). ∎

*Constant.* `certify_c2.py` encloses 2g(1/9) as above and certifies log₂1.29647 < 2g(1/9) < log₂1.2964776 (see below).

**The idea of Theorem R6.** Proposition J uses the distance of the binary words but not the disjointness of P and Q. Fix m primes
J₀ ⊆ P_L and m primes K₀ ⊆ Q_L shared by many solutions of a piece. On the remaining primes the words are shorter and lighter, while
the distance does not drop. The price is the averaging cost H₃(γ, γ, 1−2γ) − 2a·h(γ/a) per large prime, where γ = m/l and H₃ is the
entropy in bits of a distribution on three points. (J₀ and K₀ are not the J and K of §2.)

For 0 < a ≤ 1/2 and 0 ≤ γ < a/2 let

  E(a, γ) = H₃(γ, γ, 1−2γ) − 2a·h(γ/a) + 2(1−2γ)·Γ((a−γ)/(1−2γ), a/(1−2γ)).

For γ = 0 the first two terms vanish and E(a, 0) = 2Γ(a, a), the bound of Theorem R5.

**Lemma R6 (one cell).** Fix 1/100 ≤ a₀ < a₁ ≤ 1/2 and a rational γ with 0 ≤ γ < a₀/2. Uniformly over the pieces whose words have
a := W/(2l) ∈ [a₀, a₁], a piece has at most 2^{l(E(a, γ) + o(1))} solutions, and for a ∈ [a₀, a₁]

  E(a, γ) ≤ E⁺(a₀, a₁, γ) := H₃(γ, γ, 1−2γ) − 2a₀·h(γ/a₀) + 2(1−2γ)·Γ((a₁−γ)/(1−2γ), a₀/(1−2γ)).

*Proof.* Let m = ⌊γl⌋. Every o(1) below is uniform over the pieces in the cell.
- *Fits.* By Lemma D(3), w_P and w_Q are (a + o(1))·l. Since γ < a₀/2 ≤ a/2, m ≤ min(w_P, w_Q) for large y; since γ < 1/4, 2m < l.
  If γ = 0, then m = 0 and the next two steps change nothing.
- *Averaging.* Count the triples (solution, J₀, K₀) with J₀ ⊆ P_L, K₀ ⊆ Q_L and |J₀| = |K₀| = m; J₀ and K₀ are disjoint because P_L
  and Q_L are. Let C_{J₀,K₀} be the set of solutions of the piece C with J₀ ⊆ P_L and K₀ ⊆ Q_L. Then
  |C|·C(w_P, m)·C(w_Q, m) ≤ (l!/(m!²(l−2m)!))·max|C_{J₀,K₀}|. The multinomial is ≤ 2^{l·H₃(m/l, m/l, 1−2m/l)} and
  C(w, m) ≥ 2^{w·h(m/w)}/(w+1), so
  (1/l)·log₂|C| ≤ (1/l)·log₂max|C_{J₀,K₀}| + H₃(γ, γ, 1−2γ) − 2a·h(γ/a) + o(1).
- *Deleting the fixed primes loses no distance.* Delete both coordinates of every prime of J₀ ∪ K₀ from the binary words of
  C_{J₀,K₀}. There every deleted bit is constant (a prime of J₀ is in P and not in Q, a prime of K₀ is in Q and not in P), so the
  restriction is injective and **all distances are unchanged**. The new words have length n′ = 2(l − 2m), weight
  W′ = W − 2m ≤ l − 2m = n′/2, and distances > W − Δ_y.
- *Parameters.* W′/n′ = (a−γ)/(1−2γ) + o(1), and d = ⌈(W − Δ_y)/2⌉ has 2d/n′ = a/(1−2γ) − o(1). Since γ < a/2, both W′/n′ and d/n′
  are at least a/2 − o(1) ≥ 1/250 for large y. Since 1 − 2γ > 1/2 ≥ a, the limit a/(2(1−2γ)) of d/n′ is less than 1/2, by a
  margin fixed by the cell. So Lemma J⁺ with η = 1/250 applies, and by uniform continuity
  of Γ, (1/n′)·log₂|C_{J₀,K₀}| ≤ Γ((a−γ)/(1−2γ), a/(1−2γ)) + o(1). Multiply by n′/l = 2(1−2γ) + o(1).

  Together, (1/l)·log₂|C| ≤ E(a, γ) + o(1).
- *Monotone on the cell.* In natural units, with ξ(x) = −x ln x, the first two terms of E are ξ(1−2γ) + 2ξ(a) − 2ξ(a−γ) (the ξ(γ)
  terms cancel). Their derivative in a is 2 ln((a−γ)/a) ≤ 0, so they are largest at a = a₀. For fixed γ, (a−γ)/(1−2γ) and a/(1−2γ)
  increase with a, while Γ is nondecreasing in its first argument and nonincreasing in its second, so the last term is at most its
  value at ((a₁−γ)/(1−2γ), a₀/(1−2γ)). These two corners are inside the domain of Γ (a₁ ≤ 1/2 gives (a₁−γ)/(1−2γ) ≤ 1/2). ∎

**Theorem R6.** As y → ∞, S(y) ≤ 2^{(0.367125003292+o(1))π(y)}. So S(y) ≤ 1.28978^{π(y)} for all large y.

*Proof.* Pieces with W/(2l) < 1/100 have at most 2^{2h(1/100)·N} solutions, as in Theorem R5. `certify_c2.py` covers [1/100, 1/2]
by finitely many closed cells [a₀, a₁], each with a rational γ ∈ [0, a₀/2), and certifies E⁺(a₀, a₁, γ) ≤ 0.367125003292 on every
cell. There are finitely many cells, so Lemma R6 gives at most 2^{l(0.367125003292 + o(1))} solutions per piece, with one o(1) for
all of them. Since l ≤ N and there are 2^{o(N)} pieces, the bound follows; 0.367125003292 < log₂1.28978. ∎

A coarser cover from the same script gives the slightly weaker S(y) ≤ 1.2898^{π(y)} with fewer cells.

**The certificate `certify_c2.py`** (output `certify_c2.out`, cells `cells_128980.json` and `cells_128978.json`, all in this
folder). Every certified quantity is an integer multiple of 2^{−140} or an exact fraction, and every inexact step is an explicit
floor or ceiling. It works in natural logarithms, so it never divides by ln 2; ln x is reduced to [3/4, 3/2] by exact halving or
doubling and computed as 2·atanh((x−1)/(x+1)) with 40 series terms, each rounded down for a lower bound and up for an upper bound,
plus an explicit bound on the tail. ln 2 = 2 ln(4/3) + ln(9/8). Square roots are integer square roots, rounded down or up as
needed. For each cell it bounds E⁺ from above: the first two terms at a₀; for Γ, an upper bound for u gives an upper bound for B =
(1 − √(1−u²))/2 ≤ 1/2, and h increases on [0, 1/2]. Floating point is used only to suggest γ; a bad suggestion can only make a cell
fail. After building a cover, the script reloads it, checks that the cells start exactly at 1/100, end exactly at 1/2 and adjoin
exactly, and recomputes every bound.
- Small weights: 2h(1/100) ≤ 0.161586271792.
- Theorem R5: 2g(1/9) ∈ [0.37459719713754490073, 0.37459719713754490074], and log₂1.29647 < 2g(1/9) < log₂1.2964776.
- Target 1.2898: 1,896 adjoining cells (160 with γ = 0), maximum ≤ 0.367147355309 < 0.367147374657 ≤ log₂1.2898.
- Target 1.28978: 3,070 adjoining cells (160 with γ = 0), maximum ≤ 0.367125003292 < 0.367125003651 ≤ log₂1.28978. The worst cell is
  a ∈ [0.17193945, 0.17194141] with γ = 337/10000.
- In each cover, 2 cells reach or pass the edge δ/2 = α(1−α) where Proposition J(ii) stops applying, so Lemma J⁺ is needed there. No
  cell uses the value Γ = 0.

**Remarks.** With γ = 0 on every cell, Theorem R6 would reduce to Theorem R5; the gain comes from the disjointness of P and Q. The
optimum of the method, near a ≈ 0.17 and γ ≈ 0.034, is about 0.367115 in floating point; this value is not certified.

### 5.8 Classical–quantum channel tools: Lemmas Q1–Q4

Theorem R7 bounds the ternary words of §5.5 by a channel argument. Each letter 0, +, − is sent to a quantum state, a word to the
tensor product of the states of its letters, and a code whose words are far apart in the cost of §5.5 can then be decoded from these
states with probability bounded away from 0; this limits its size. The approach follows Alrabiah–Guruswami and
Akhiiarov–Boyvalenkov–Cherkashin–Raigorodskii (§7). The proofs below use only finite-dimensional linear algebra and the inequalities
of Chebyshev and Markov, and do not rely on statements from those papers.

*Notation for §§5.8–5.9.* A state is a positive semidefinite (PSD) matrix of trace 1 on ℂ^d; A ≤ B means that B − A is PSD. In these
two sections σ denotes a state (not a reciprocal sum), and H(ρ) = −Tr ρ log₂ρ is the von Neumann entropy, so H(diag(p, 1−p)) = h(p).
An **ensemble** is a finite family {(π_c, ρ_c)} of priors π_c > 0 summing to 1 and states ρ_c, with average σ = Σ_cπ_cρ_c. Its
**pretty good measurement** (PGM) has the elements M_c = σ^{−1/2}π_cρ_cσ^{−1/2}, with the inverse square root taken on the support
of σ, completed by I − Π, where Π projects onto the support of σ. Since π_cρ_c ≤ σ, the kernel of σ lies in that of every ρ_c, and
the completing element is never the outcome. The PGM error is p_e = 1 − Σ_cπ_cTr(ρ_cM_c). With

  f(A, B) = Tr(A·B^{−1/2}·A·B^{−1/2})  (0 ≤ A ≤ B),

the success probability is 1 − p_e = Σ_c f(π_cρ_c, σ).

**Lemma Q1 (coarse-graining).** Let φ be a map on the labels, and let E_φ = {(q_w, τ_w)} with q_w = Σ_{φ(c)=w}π_c > 0 and
τ_w = q_w^{−1}Σ_{φ(c)=w}π_cρ_c. If ĉ is the PGM outcome when the label is c, then Pr[φ(ĉ) ≠ φ(c)] = p_e(E_φ).

*Proof.* E_φ has the same average σ, so its PGM elements are N_w = σ^{−1/2}(Σ_{φ(c)=w}π_cρ_c)σ^{−1/2} = Σ_{φ(c)=w}M_c. Hence
Pr[φ(ĉ) = φ(c)] = Σ_cπ_cΣ_{φ(c′)=φ(c)}Tr(ρ_cM_{c′}) = Σ_w q_wTr(τ_wN_w) = 1 − p_e(E_φ). ∎

**Lemma Q2 (data processing).** Let Φ be either (a) a partial trace Tr_B on ℂ^{d_A} ⊗ ℂ^{d_B}, or (b) flag removal,
Φ(⊕_{j≤m}A_j) = Σ_jA_j on block-diagonal matrices. Then p_e({(π_c, Φ(ρ_c))}) ≥ p_e({(π_c, ρ_c)}).

*Proof.* With A_c = π_cρ_c and σ = Σ_cA_c, it suffices to show f(Φ(A), Φ(σ)) ≤ f(A, σ) whenever 0 ≤ A ≤ σ.

*Step 1 (reduction to σ > 0).* If 0 ≤ A ≤ B, then in an eigenbasis of B the entry A_{ij} is 0 whenever λ_i = 0 or λ_j = 0, so
f(A, B + εI) = Σ_{λ_i,λ_j>0}|A_{ij}|²/√((λ_i+ε)(λ_j+ε)) → f(A, B) as ε ↓ 0. In both cases Φ is positive and Φ(I) = c·I with c > 0, so
Φ(σ + εI) = Φ(σ) + cεI and 0 ≤ Φ(A) ≤ Φ(σ). So it suffices to prove the inequality when σ is positive definite.

*Step 2 (a concave map).* For B > 0 let 𝓜(B) = B^{1/2} ⊗ (B^T)^{1/2}. The matrices R = B ⊗ I and T = I ⊗ B^T commute and are positive
definite, and the block matrix [[R, 𝓜(B)], [𝓜(B), T]] = (R^{1/2}, T^{1/2})^*(R^{1/2}, T^{1/2}) is PSD. Conversely, let Z be Hermitian
with [[R, Z], [Z, T]] ≥ 0. By the Schur complement, ZT^{−1}Z ≤ R. With V = R^{−1/2}T^{1/2} > 0 and Y = R^{−1/2}ZR^{−1/2} this reads
YV^{−2}Y ≤ I, so ‖V^{−1}Y‖ ≤ 1. The matrix V^{−1/2}YV^{−1/2} is Hermitian and similar to V^{−1}Y, so its norm is its spectral radius,
at most 1. Hence Y ≤ V and Z ≤ R^{1/2}VR^{1/2} = R^{1/2}T^{1/2} = 𝓜(B). So 𝓜(B) is the largest Hermitian Z with
[[R, Z], [Z, T]] ≥ 0. Averaging these block matrices for B_1, …, B_k with weights α_i gives Σ_iα_i𝓜(B_i) ≤ 𝓜(Σ_iα_iB_i).

*Step 3 (joint convexity).* With row-stacking vectorisation, vec(XAY) = (X ⊗ Y^T)·vec(A), so for Hermitian A and B > 0,
f(A, B) = vec(A)^*𝓜(B)^{−1}vec(A). By the Schur complement, [[𝓜(B_i), vec(A_i)], [vec(A_i)^*, f(A_i, B_i)]] ≥ 0. Average these with
weights α_i and replace Σα_i𝓜(B_i) by the larger 𝓜(Σα_iB_i); the result is still PSD, so
f(Σα_iA_i, Σα_iB_i) ≤ Σα_if(A_i, B_i). Since f(tA, tB) = t·f(A, B) for t > 0, also f(Σ_jA_j, Σ_jB_j) ≤ Σ_jf(A_j, B_j).

*Step 4.* (b) f is additive over direct sums, so f(⊕A_j, ⊕B_j) = Σf(A_j, B_j) ≥ f(ΣA_j, ΣB_j). (a) On ℂ^{d_B} let S|k⟩ = |k+1⟩ and
Z|k⟩ = e^{2πik/d_B}|k⟩ (indices mod d_B), and U_{p,q} = S^pZ^q. A direct check gives d_B^{−2}Σ_{p,q}U_{p,q}YU_{p,q}^* = (Tr Y/d_B)·I for
every Y, so the average of (I ⊗ U_{p,q})·M·(I ⊗ U_{p,q})^* is Tr_B(M) ⊗ I/d_B. Now f(A′ ⊗ I/d_B, B′ ⊗ I/d_B) = f(A′, B′), f does not
change when both arguments are conjugated by the same unitary, and f is jointly convex. So f(Tr_BA, Tr_BB) ≤ f(A, B). ∎

**Lemma Q3 (converse for constant-composition codes).** Let W : x ↦ ρ_x send the letters of a finite alphabet 𝒜 to states on ℂ^d,
let r be a distribution on 𝒜 and 0 < ε < 1. Let C_n ⊆ 𝒜^n (n → ∞ along a sequence) be codes whose words all have composition
r^{(n)}, with r^{(n)} → r. Suppose there are POVMs {M_c}_{c∈C_n} on (ℂ^d)^{⊗n} with (1/|C_n|)·Σ_cTr(M_cρ_c) ≥ ε, where
ρ_c = ρ_{c_1} ⊗ ⋯ ⊗ ρ_{c_n}. Then

  limsup (1/n)·log₂|C_n| ≤ χ(r, W) := H(ρ_r) − Σ_x r_xH(ρ_x),  where ρ_r = Σ_x r_xρ_x.

*Proof.* Fix η ∈ (0, 1) and τ > 0.
1. *Typical projector of the average.* Let ρ̃ = (1−η)ρ_r + ηI/d = Σ_jλ̃_j|e_j⟩⟨e_j|, in an eigenbasis of ρ_r; so λ̃_j ≥ η/d. Let
   μ_n = Tr(ρ_{r^{(n)}}·(−log₂ρ̃)), and let Π_n project onto the span of the product vectors e_{j_1} ⊗ ⋯ ⊗ e_{j_n} with
   (1/n)Σ_i(−log₂λ̃_{j_i}) ≤ μ_n + τ. Each of these has ∏_iλ̃_{j_i} ≥ 2^{−n(μ_n+τ)}, and all such products sum to 1, so
   Tr Π_n ≤ 2^{n(μ_n+τ)}. Measuring ρ_c in the product basis gives independent J_1, …, J_n with Pr[J_i = j] = ⟨e_j|ρ_{c_i}|e_j⟩. The
   variables −log₂λ̃_{J_i} lie in [0, log₂(d/η)], and the mean of their average is μ_n, because c has composition r^{(n)}. By Chebyshev,
   Tr((I − Π_n)ρ_c) ≤ (log₂(d/η))²/(nτ²) =: γ_n² for every c.
2. *Typical projector of each codeword.* Let ρ_x = Σ_kμ_{x,k}|w_{x,k}⟩⟨w_{x,k}| be spectral decompositions, and μ_min > 0 the least
   positive μ_{x,k}. Let ν_n = Σ_x r^{(n)}_xH(ρ_x). For c ∈ C_n let Π_c project onto the span of the vectors
   w_{c_1,k_1} ⊗ ⋯ ⊗ w_{c_n,k_n} with all μ_{c_i,k_i} > 0 and (1/n)Σ_i(−log₂μ_{c_i,k_i}) ≥ ν_n − τ. Then Π_c commutes with ρ_c, and
   σ̃_c := Π_cρ_cΠ_c satisfies σ̃_c ≤ ρ_c and σ̃_c ≤ 2^{−n(ν_n−τ)}·I. With independent K_i, Pr[K_i = k] = μ_{c_i,k}, the variables
   −log₂μ_{c_i,K_i} lie in [0, log₂(1/μ_min)] and their average has mean ν_n, so by Chebyshev
   Tr((I − Π_c)ρ_c) ≤ (log₂(1/μ_min))²/(nτ²) =: β_n.
3. *One codeword.* As Π_c commutes with ρ_c, ρ_c = σ̃_c + (I − Π_c)ρ_c(I − Π_c), so Tr(M_cρ_c) ≤ Tr(M_cσ̃_c) + β_n. The triangle
   inequality for the Hilbert–Schmidt norm, applied to √M_c√σ̃_c = √M_cΠ_n√σ̃_c + √M_c(I − Π_n)√σ̃_c, together with
   Tr((I − Π_n)σ̃_c) ≤ Tr((I − Π_n)ρ_c) ≤ γ_n², gives √Tr(M_cσ̃_c) ≤ √Tr(Π_nM_cΠ_nσ̃_c) + γ_n. Square (the first term is ≤ 1) and use
   σ̃_c ≤ 2^{−n(ν_n−τ)}·I:

   Tr(M_cρ_c) ≤ 2^{−n(ν_n−τ)}·Tr(Π_nM_cΠ_n) + β_n + 2γ_n + γ_n².
4. *Sum.* Since Σ_cM_c ≤ I, ε|C_n| ≤ 2^{n(μ_n−ν_n+2τ)} + (β_n + 2γ_n + γ_n²)|C_n|, so |C_n| ≤ (2/ε)·2^{n(μ_n−ν_n+2τ)} for large n. As
   n → ∞, ν_n → Σ_x r_xH(ρ_x) and μ_n → Tr(ρ_r(−log₂ρ̃)) ≤ H(ρ_r) + log₂(1/(1−η)), because λ̃_j ≥ (1−η)λ_j. Let η, τ ↓ 0. ∎

For a ternary composition r = (r_0, r_+, r_−) and a channel W on {0, +, −}, let p_e^+(r) be the PGM error of the two-state ensemble

  E_+(r) = {(r_+, ρ_+), (r_0 + r_−, (r_0ρ_0 + r_−ρ_−)/(r_0 + r_−))}

(0 if a prior is 0), and p_e^−(r) the same with + and − exchanged. By Lemma Q1, E_+(r) is the coarse-graining of {(r_x, ρ_x)} by g_+.

**Lemma Q4 (the cost-2 distance step).** Let W send 0, +, − to states on ℂ^d, with ρ_− = Uρ_+U^* and ρ_0 = Uρ_0U^* for a unitary U.
Let 0 < a* ≤ 1/2 and r* = (1−2a*, a*, a*). Assume
- (i) every ρ_x has rank 1 (a pure channel), **or** σ_{r*} = Σ_x r*_xρ_x is positive definite (the channel may be mixed); and
- (ii) p_e^+(r*) < a*.

Let C_n ⊆ {0, +, −}^n be codes whose words all have composition r^{(n)}, with r^{(n)} → r* and dist(x, x′) ≥ (2a* − o(1))n for
distinct x, x′ ∈ C_n. Then limsup (1/n)·log₂|C_n| ≤ χ(r*, W).

*Proof.* Let c be uniform on C_n and ĉ the PGM outcome for the ensemble {(1/|C_n|, ρ_c)}. Let r^{(i)} be the law of c_i; then
(1/n)Σ_ir^{(i)} = r^{(n)}, since every word has composition r^{(n)}.
1. *One coordinate.* By Lemma Q1 for the map c ↦ g_+(c_i), Pr[g_+(ĉ_i) ≠ g_+(c_i)] is the PGM error of the two-state ensemble of the
   averages of ρ_c over the words with c_i = + and with c_i ≠ +. Take the partial trace over every factor but the ith (Lemma Q2(a),
   after a permutation of the factors, which does not change PGM errors). The states become ρ_+ and
   (r^{(i)}_0ρ_0 + r^{(i)}_−ρ_−)/(r^{(i)}_0 + r^{(i)}_−), with priors r^{(i)}_+ and 1 − r^{(i)}_+. So
   Pr[g_+(ĉ_i) ≠ g_+(c_i)] ≤ p_e^+(r^{(i)}), and in the same way Pr[g_−(ĉ_i) ≠ g_−(c_i)] ≤ p_e^−(r^{(i)}).
2. *Concavity.* Let r = Σ_jα_jr^{(j)}. The flagged ensemble
   {(r_+, ⊕_j(α_jr^{(j)}_+/r_+)ρ_+), (r_0 + r_−, ⊕_jα_j(r^{(j)}_0ρ_0 + r^{(j)}_−ρ_−)/(r_0 + r_−))} has PGM error Σ_jα_jp_e^+(r^{(j)}),
   because f is additive over blocks and homogeneous, and flag removal turns it into E_+(r). By Lemma Q2(b),
   Σ_jα_jp_e^+(r^{(j)}) ≤ p_e^+(r). The same holds for p_e^−. (The merged state of E_+(r) depends on r; the flags handle this.)
3. *Expected cost.* Summing 1 over i and using 2, E dist(c, ĉ) ≤ n·(p_e^+(r^{(n)}) + p_e^−(r^{(n)})).
4. *Continuity at r\*.* If σ_{r*} > 0: σ_r = Σ_xr_xρ_x is linear in r, so it is positive definite near r*, σ_r^{−1/2} is continuous
   there, and p_e^+(r) = 1 − f(r_+ρ_+, σ_r) − f(r_0ρ_0 + r_−ρ_−, σ_r) is continuous at r* in every direction, including directions
   that break the symmetry of r*. If W is pure, ρ_x = |ψ_x⟩⟨ψ_x|, let Ψ have the columns √r_x·ψ_x and let G(r) = Ψ^*Ψ (the Gram
   matrix of the ψ_x, scaled by √r_x√r_{x′}). Since σ_r = ΨΨ^*, the singular value decomposition of Ψ gives Ψ^*σ_r^{−1/2}Ψ = G(r)^{1/2}.
   So the PGM of {(r_x, ρ_x)} returns x′ from x with probability |G(r)^{1/2}_{xx′}|²/r_x, and by Lemma Q1

   p_e^+(r) = 2·(|G(r)^{1/2}_{+0}|² + |G(r)^{1/2}_{+−}|²).

   G(r) is continuous in r and the PSD square root is continuous, so p_e^± is continuous on the whole simplex, even where σ_r is
   singular. In both cases p_e^+(r^{(n)}) + p_e^−(r^{(n)}) → p_e^+(r*) + p_e^−(r*) = 2p_e^+(r*); the last step uses the symmetry U,
   which gives p_e^−(r_0, r_+, r_−) = p_e^+(r_0, r_−, r_+).
5. *Markov.* If ĉ ≠ c, then dist(c, ĉ) ≥ (2a* − o(1))n, so Pr[ĉ ≠ c] ≤ E dist(c, ĉ)/((2a* − o(1))n) → p_e^+(r*)/a* < 1. So for large n
   the PGM succeeds with probability at least ε = (1 − p_e^+(r*)/a*)/2 > 0, and Lemma Q3 gives the bound. ∎

### 5.9 Theorem R7: 1.2762^{π(y)}

**Theorem R7.** limsup_{y→∞} (1/π(y))·log₂S(y) ≤ 0.3518542249 < log₂1.2762. So S(y) ≤ 1.2762^{π(y)} for all large y.

Theorem R7 uses neither Proposition J nor Proposition K, and does not depend on Theorems R5 and R6.

*Proof.* Take the pieces and the ternary words of §5.5. In a piece C all words have the composition
r_C = (1 − 2a_C, w_P/l, w_Q/l), where a_C = W/(2l). By Lemma D, distinct words have dist = d_H > W − Δ_y = (2a_C − o(1))·l, and
|w_P − w_Q| ≤ Δ_y. For each y let C_y be a largest piece, so S(y) ≤ 2^{o(N)}·|C_y|. Take a sequence y_k → ∞ along which
(1/N)·log₂|C_y| tends to its limsup and a_{C_y} → a* ∈ [0, 1/2]. Then the compositions tend to r* = (1−2a*, a*, a*) (by Lemma D(3)),
and l/N → 1. It remains to bound the limit for each possible a*. The interval [0, 1/2] is covered by finitely many closed cells,
each with its own argument; a* lies in at least one of them.
1. *Small a\*: [0, 1/100].* |C_y| ≤ C(l, w_P)·C(l, w_Q) ≤ 2^{l(h(w_P/l) + h(w_Q/l))}, so the limit is at most 2h(a*) ≤ 2h(1/100) ≤
   0.1615862718.
2. *Main range: [1/100, 48/100], 756 cells.* Each cell [a₀, a₁] carries an explicit **Model B** channel with rational parameters:

   ρ_0 = diag(1 − e_{01} − e_{02}, e_{01}, e_{02}),  ρ_+ = (1 − e_1)·vv^T/|v|² + e_1·ww^T/|w|²,  ρ_− = Uρ_+U,  U = diag(1, 1, −1),

   with rational e_{01}, e_{02}, e_1 ≥ 0, e_{01} + e_{02} ≤ 1, e_1 ≤ 1, and v, w ∈ ℤ³ ∖ {0}. Then ρ_0 = Uρ_0U. Write
   σ(a) = (1−2a)ρ_0 + a(ρ_+ + ρ_−), the average state at r(a) = (1−2a, a, a), and χ(a) = χ(r(a), W) = H(σ(a)) − (1−2a)H(ρ_0) −
   2a·H(ρ_+). With A_1 = aρ_+ and A_2 = σ(a) − A_1, f(A_2, σ) = Tr σ − 2Tr A_1 + f(A_1, σ) (the support of A_1 lies in that of σ), so

   p_e^+(r(a)) = 2·(a − f(aρ_+, σ(a))),  and p_e^+(r(a)) < a exactly when f(aρ_+, σ(a)) > a/2.

   `certify_c4.py` shows, for every a in every cell: σ(a) > 0, f(aρ_+, σ(a)) > a/2, and χ(a) ≤ 0.3518542249. At a = a*, Lemma Q4
   (with σ_{r*} > 0) applies to the codes C_{y_k}, of length l, compositions tending to r* and costs ≥ (2a* − o(1))l. So the limit
   is at most χ(a*) ≤ 0.3518542249.
3. *Right tail: [48/100, 1/2], one cell.* Use the pure channel ψ_0 = (1, 0, 0), ψ_± = (0, √((1+z)/2), ±√((1−z)/2)) with z = 99/100.
   It is symmetric under U, ⟨ψ_+|ψ_−⟩ = z and σ(a) = diag(1−2a, a(1+z), a(1−z)). The scaled Gram matrix is
   G(r(a)) = (1−2a) ⊕ a·[[1, z], [z, 1]], and the off-diagonal entry of [[1, z], [z, 1]]^{1/2} is (√(1+z) − √(1−z))/2. By Lemma
   Q4(4), p_e^+(r(a)) = 2a·((√(1+z) − √(1−z))/2)² = a·(1 − √(1−z²)) < a for every a ∈ (0, 1/2], including a = 1/2, where σ is
   singular. The channel is pure, so χ(a) = H(σ(a)). On the cell 1−2a ≤ 0.04, a(1+z) ≥ 0.9552 and a(1−z) ≤ 0.005; since −x log₂x
   increases on [0, 1/e] and decreases on [1/e, 1], χ(a) ≤ η(0.04) + η(0.9552) + η(0.005) ≤ 0.2871363753, where η(x) = −x log₂x.
   Lemma Q4 bounds the limit by 0.2871363753.

In every case the limit is at most 0.3518542249. ∎

**The certificate `certify_c4.py`** (with `c4_exact_tools.py` and `c4_linalg.py`; output `certify_c4.out`, accepted cells and their
exact parameters in `cert_c4_ref_cells.txt`, all in this folder). The checks are in exact rational arithmetic. The three ingredients:

- *(A) σ(a) > 0.* σ(a₀) and σ(a₁) are checked positive definite by exact leading principal minors. σ(a) is linear in a, so it is
  positive definite on the whole cell.
- *(B) An upper bound for χ, linear in a.* For an exact rational orthogonal matrix Q with columns q_k (a Cayley transform
  (I − K)(I + K)^{−1} of a rational skew-symmetric K, with QᵀQ = I checked exactly) and rational t_k > 0 with Σt_k = 1,

    H(σ) ≤ Σ_k ⟨q_k|σ|q_k⟩·(−log₂t_k).

  *Proof.* d_k = ⟨q_k|σ|q_k⟩ = Σ_jP_{kj}λ_j with P_{kj} = |⟨q_k|e_j⟩|² doubly stochastic, so, by concavity of η, Σ_kη(d_k) ≥ Σ_jη(λ_j) =
  H(σ); and Σ_kd_k(−log₂t_k) − Σ_kη(d_k) = Σ_kd_k·log₂(d_k/t_k) ≥ 0 (Gibbs). ∎ Lower bounds for the subtracted terms: H(ρ_0) is
  computed from the diagonal; for ρ_+ the script checks det ρ_+ = 0 and Tr ρ_+ = 1 exactly, so its nonzero eigenvalues are the roots
  of x² − x + m, where m is the sum of the principal 2×2 minors; it encloses the larger root with integer square roots and, as h is
  concave, takes the smaller of the values of h at the two ends of the enclosure. The resulting bound χ_hi(a) is linear in a, so it
  is checked at a₀ and a₁ only.
- *(C) A lower bound for f, without square roots.* For B > 0, Hermitian Y and G > 0 with G² ≥ B,

    f(A, B) ≥ 2·Tr(YA) − Tr(YGYG).

  *Proof.* With 𝓜 as in Lemma Q2, f(A, B) = vec(A)^*𝓜(B)^{−1}vec(A) ≥ 2·Re(vec(Y)^*vec(A)) − vec(Y)^*𝓜(B)vec(Y) (expand
  (𝓜^{−1/2}vec(A) − 𝓜^{1/2}vec(Y))^*(…) ≥ 0), and vec(Y)^*𝓜(B)vec(Y) = Tr(Y·B^{1/2}·Y·B^{1/2}). Next G ≥ B^{1/2}: if
  (B^{1/2} − G)u = μu with μ > 0 and u ≠ 0, then ⟨u, (G² − B)u⟩ = −μ⟨u, (G + B^{1/2})u⟩ < 0, which is impossible. Finally, for
  G ≥ H ≥ 0, G ⊗ Gᵀ − H ⊗ Hᵀ = (G − H) ⊗ Gᵀ + H ⊗ (G − H)ᵀ ≥ 0, so Tr(YHYH) ≤ Tr(YGYG). ∎ The script cuts each cell into at most 300
  equal sub-intervals [b₀, b₁] with the same channel. On each it takes rational G and Y_1, checks G > 0, G² − σ(b₀) > 0 and
  G² − σ(b₁) > 0 by exact minors (so G² ≥ σ(a) on the sub-interval, by linearity), and checks c_1 := 2Tr(Y_1ρ_+) − Tr(Y_1GY_1G) > 0
  and b₀·c_1 > 1/2. With Y = aY_1 this gives f(aρ_+, σ(a)) ≥ a²c_1 > a/2. This part uses no rounding at all.

Every logarithm is bounded through an exact reduction x = 2^m·x′ with 1 ≤ x′ < 2 and ln x′ = 2·atanh((x′−1)/(x′+1)), ln 2 =
2·atanh(1/3), with 70 series terms, each rounded down (for a lower bound) or up (for an upper bound) onto the grid 2^{−200}, plus an
explicit bound on the tail. Square roots are integer square roots. So every rounding is an explicit floor or ceiling. Floating point
(including the eigenvalue routine in `c4_linalg.py` and a Nelder–Mead search) only suggests the rational parameters; a bad
suggestion can only make a cell fail. The parameters it picks can depend on floating-point details of the platform; any run that
ends with the CERTIFIED line is a certificate. Finally the script sorts all cells and checks that they adjoin exactly, from 0 to
1/2.

Output: 758 cells (1 + 756 + 1). On [1/100, 48/100], every cell has σ > 0, b₀·c_1 > 1/2 on every sub-interval, and χ_hi below the
target. The worst cell is [99/640, 4951/32000], with χ_hi ≤ 0.3518542249, against log₂1.2762 ≥ 0.351854439132 (margin about
2.1·10⁻⁷); the smallest b₀·c_1 − 1/2 is about 8.8·10⁻⁷.

**Remarks.**
- **Close to the limit of this channel family.** A floating-point search over Model B channels gives χ ≈ 0.3518028 at a ≈ 0.155,
  that is a base of about 1.27616, so 1.2762 is close to the best this family can give. Floating-point searches over some larger
  families (4×4 states, rank-3 states, added flags) did not do better. This is numerical only and concerns this method only.
- With pure states (no mixing) the same argument gives about 1.2808; Theorem R7 supersedes that bound.
- Lemma Q3 is proved for mixed channels; the right tail uses it with a pure channel, where H(ρ_x) = 0.

## 6. What these results do and do not do

- **C55.** For all large y, Theorem A (and so each of R, R2, …, R7) implies C55's bound on the number of solutions,
  2^{π(y)}·exp(−y^{e^{−2}−o(1)}), since y^{e^{−2}−o(1)} = o(y/log y); C55 counts unordered solutions and these count ordered ones,
  which only helps. They do **not** imply C55's intermediate bound on #{Q ⊆ V : σ(Q) < 1}, and they give no bound by the
  third-largest prime of a solution. C55 remains true as stated, and the remark that C55's method cannot pass the exponent 1/e
  still applies to that method.
- **No decision, no density.** Nothing here decides whether a solution exists, and nothing changes N(x) or its shape. Theorems
  R5, R6 and R7, like the others, bound S(y) only: an upper bound for a set that is conjecturally empty.
- **No explicit starting point** for Theorems R–R7, or for the asymptotic forms of Theorem A. The first form of Theorem A is
  explicit for every y ≥ 5. The bounds in the first parts of Propositions K and J are explicit, but no y₀ is computed from them.
- **What is used.** Theorem A uses (F1), (F2) and (F3). Theorems R and R2 use (F1), Lemma S or S2 and (F3), not (F2). Theorems R3
  and R4 use (F1), Lemma S2, (F3) and Proposition K, not (F2); R4 also uses Lemma C. Theorem R5 uses (F1), Lemma S2, Proposition J
  and Lemma J⁺, and neither (F2) nor (F3). Theorem R6 uses the same and (F3). Theorem R7 uses (F1), Lemma S2, (F3) and Lemmas Q1–Q4,
  and neither (F2) nor Proposition J or K. The asymptotic results also use standard facts: the prime number theorem (or Chebyshev),
  Mertens and entropy or type counting, as stated in each section; the textbook facts of §5.1 for Proposition K and of §5.6 for
  Proposition J; and, for Lemmas Q1–Q4, the spectral theorem, Schur complements and the inequalities of Chebyshev and Markov. No
  cited coding bound is used without proof.
- **Limits of the methods (numerical, and about these methods only).** Theorem R5's exponent 2g(1/9) is exactly what the plain
  constant-weight bound gives. The method of Theorem R6 gives about 0.367115 in floating point (not certified). Theorem R7's 1.2762
  is close to the limit of its channel family, whose best floating-point value found is about 1.27616 (§5.9). None of these is a
  lower bound for S(y).
- **A floor for pairwise arguments.** Every bound here uses solutions only in pairs, through Lemma S2 (also for the pair (P, Q),
  (Q′, P′)), disjointness and size balance. Consider the relaxed problem that keeps only these: families of pairs (P, Q) of disjoint
  subsets of an N-set with |P| = |Q| = aN, such that any two members have |P∩P′| + |Q∩Q′| ≤ aN and |P∩Q′| + |Q∩P′| ≤ aN. A
  Gilbert–Varshamov (greedy) count for it, computed in floating point, gives families of size about 1.13488^N (at a ≈ 0.13). So no
  method that uses only these pairwise conditions can prove a bound below about 1.13488^{π(y)}. This is a floating-point value for
  the relaxed problem, **not a lower bound for S(y)**.
- **Not in Lean:** every counting theorem, Propositions K and J, Lemmas C, D, J⁺ and Q1–Q4, the size bounds with X and the numerical
  constants. Of the results in §§1–5, only the integer form in §2.3 is in Lean, with the weaker size bound given there.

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
- **The constant-weight LP bound (Proposition J).** Proposition J is the constant-weight form of the McEliece–Rodemich–Rumsey–Welch
  linear-programming bound (their paper was **not read**). A modern statement is A. Chailloux and T. Debris-Alazard,
  arXiv:2405.07666 (2024), Theorem 7, which was read; its exponent agrees with Γ above (with δ = 2δ_J). Proposition J and Lemma J⁺
  are proved in §5.6 and do not depend on that statement. The polynomials in the proof are Hahn polynomials.
- **The channel method (Lemmas Q1–Q4, Theorem R7).** The approach follows O. Alrabiah and V. Guruswami, "Binary code rate bounds
  via classical-quantum channels", arXiv:2608.09347 (Aug 2026), who bound binary codes through classical–quantum channels and the
  pretty good measurement, and A. Akhiiarov, P. Boyvalenkov, D. Cherkashin and A. Raigorodskii, "Quantum channel bounds for
  constant-composition codes", arXiv:2611.10827 (Nov 2026), who extend it to q-ary constant-composition codes. The proofs in §5.8
  are self-contained and do not rely on the statements of either paper, but the approach, including coarse-graining, data
  processing and the constant-composition converse, follows them. The second paper was read in part (not its numerical section or appendices); the first is known here from a summary
  and from its citation in the second (**not read**).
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
- **Novelty of Theorems R5–R7.** A use of Johnson-scheme linear-programming bounds or of classical–quantum channel bounds to count
  solutions of #307, or of unit-fraction or S-unit equations, was **not found in the sources searched** (the papers named in this
  section and the literature searches recorded in the working notes, which can miss real precedents). No novelty claim is made
  beyond this, and none for Proposition J, Lemma J⁺ or Lemmas Q1–Q4, which write out known methods.

## 8. Refereeing and checks

The reports of Referees 1–5 are in `../../reviews/support-count/`, with the referees' scripts and outputs. Theorems R5–R7 were
checked later, once each; see the end of this section.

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
| `certify_c2.py` (output `certify_c2.out`, cells `cells_128980.json`, `cells_128978.json`, in this folder) | 2h(1/100) ≤ 0.161586271792; 2g(1/9) enclosed to 20 places and log₂1.29647 < 2g(1/9) < log₂1.2964776; covers of [1/100, 1/2] with 1,896 cells (maximum ≤ 0.367147355309 < log₂1.2898) and 3,070 cells (maximum ≤ 0.367125003292 < log₂1.28978), reloaded and rechecked, with exact coverage | Computer-assisted certificate in integers and exact fractions, every rounding an explicit floor or ceiling (not a formal proof). Written by the check of Theorems R5 and R6; not reviewed by anyone else. Re-run from this folder: output and cell files identical to the original run |
| `certify_c4.py` with `c4_exact_tools.py`, `c4_linalg.py` (output `certify_c4.out`, cells `cert_c4_ref_cells.txt`, in this folder) | 758 exactly adjoining cells covering [0, 1/2]: 2h(1/100) ≤ 0.1615862718 on [0, 1/100]; H(σ) ≤ 0.2871363753 and p_e^+ < a on [48/100, 1/2]; on 756 Model B cells, σ > 0, p_e^+ < a and χ ≤ 0.3518542249 < log₂1.2762 (margin about 2.1·10⁻⁷) | Computer-assisted certificate in exact fractions, every rounding an explicit floor or ceiling; floating point only proposes parameters (not a formal proof). Written by the check of Theorem R7; not reviewed by anyone else. Re-run from this folder: same output and an identical cell file |

**Theorems R5, R6 and R7 (one independent check each).** These results have had **one independent check each**, including an
independent exact certificate, where some earlier results had two or more. The written reports of these checks are not in
`../../reviews/`.
- *Proposition J, Lemma J⁺ and Theorems R5 and R6.* One independent check re-derived Lemma S2 and the size balance, verified the
  reduction to codes, and verified Proposition J and Theorems R5 and R6 **with repairs**, all applied in §§5.5–5.7: a proof of the
  three-term recurrence for every n and a (it had first been checked only in a few cases); the name of the polynomials (Hahn, not
  dual Hahn); Lemma J⁺, because Proposition J(ii) on compact sets does not reach the points near α = 1/2 that Theorems R5 and R6
  use; reading the Krein expansion on the grid when the degree exceeds a; the uniformity argument in Proposition J(ii); and a proof
  of the ranks m_j that needs no outside rank theorem. Two simplifications from the same check are used: Perron–Frobenius for the
  signs of q_j(λ), and deleting the constant coordinates in Theorem R6, which keeps every distance unchanged. The check also ran
  exact finite tests of Proposition J (the recurrence, ranks and Krein coefficients for all 49 pairs with n ≤ 14; exhaustive optimal
  codes for n ≤ 9; 889 further codes): no counterexample. Those test scripts are not included here. It found steps in an earlier
  decimal check that were not rounded outwards; that check is not used, and `certify_c2.py` replaces it.
- *Lemmas Q1–Q4 and Theorem R7.* A separate independent check verified Lemmas Q1, Q2 and Q3, Lemma Q4, the reduction to ternary
  words, the Model B formulas, the formula for p_e^+ and the right tail including a = 1/2, and found no gap. It asked for two
  editorial changes, both applied: Lemma Q4 is stated for mixed channels with σ_{r*} > 0 as well as for pure channels, and an older,
  weaker version of the theorem is not stated. It also re-evaluated every accepted cell in floating point (no violation), and ran
  93 small-code tests of the chain in Lemma Q4 (n ≤ 4): no violation. Those test scripts are not included here.
- *Not checked:* y₀ (no starting point is computed); the floating-point optimum 0.367115 of Theorem R6's method; the limit value
  1.27616 of the channel family beyond floating-point search; the pairwise value 1.13488 of §6; the bibliographic details and
  statements of the papers cited in §7; novelty. Exhaustive code searches stop at n = 9. Neither certificate script has been
  reviewed by anyone other than its author.
