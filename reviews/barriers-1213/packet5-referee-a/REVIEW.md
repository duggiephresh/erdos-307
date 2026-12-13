# Packet 5 referee report (referee A), 2026-12-13

Reviews claims C129 of section N (packet 5 items 5a-5d and the explicit example (cubic residue-curve construction); statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../barriers/NOTE-5.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Scope: the packet text notation + Packet 5 only. Sources read: the construction note, the construction script, its output file, the coupling note. No other referee report read. All computation used erdos-307/.venv/bin/python under `nice -n 15`, one process at a time. Scratch scripts are in the scratch folder (`p5/ex.py`, `small.py`, `curve.py`, `elim.py`, `ls.py`, `construction_copy.py`). They are not part of the repo.

Summary

| item | verdict |
|---|---|
| 5a congruences force q \| G′ | ACCEPT |
| 5b curve point count | ACCEPT WITH FIXES (error term, singular locus, small q) |
| 5c central theorem | ACCEPT WITH FIXES (proof sound; statement needs tightening and definitions) |
| 5d elimination + chain telescoping | ACCEPT (minor fixes) |
| Explicit example | ACCEPT WITH FIX (orientation must be stated; it is not an instance of the theorem) |

I found no mathematical error that breaks a claimed proof. The most serious problem is in how the result is stated, not in the proof. "Produced in expected polynomial time" means poly(log X) with log X ≥ N = ∏Q. That is polynomial in the output length but super-exponential in the size parameter n of the family. Also, "G ≥ D^{1/20}" means the asymmetric G′ = gcd(M′B+N², A′N+M′²) on the enlarged side. The packet does not define this G.

---

## 5a. Residue conditions force q | M′B+N² and q | A′N+M′²

VERDICT: ACCEPT.

Certified statement. Let q be a prime with q ∤ MNB, and let p₁,p₂,p₃ be distinct primes not in P∪Q and different from q. Put a,b,c ≡ 1/p₁,1/p₂,1/p₃ (mod q) and P′ = P∪{pᵢ}. Then:

(a+b+c ≡ N/B − A/M and abc ≡ −MB/N² mod q) ⟺ q | M′B+N² and q | A′N+M′².

In that case q | G′ | D′.

Check by hand:
- M′ = M·p₁p₂p₃ ≡ M/(abc) ≡ −N²/B, so M′B+N² ≡ 0.
- A′/M′ = A/M + Σ1/pᵢ ≡ N/B, so A′N+M′² = M′(N²/B + M′) ≡ 0.
- The identity A′(M′B+N²) − N(A′N+M′²) = −M′D′ holds, and I checked it exactly.
- gcd(M′B+N², M′) = gcd(N², M′) = 1, so G′ | D′. Only coprimality with M′ is needed. The draft's "each top with M′N" is more than required.
- Converse, which the draft does not state but is true: q | first top gives abc ≡ C. Then q | second top gives the sum condition, because M′ is a unit mod q.

Computation:
- Random small cores (2–7 primes below 175), q prime in [11,200) with q ∤ MNB, and lifts among primes in [400, 30000).
- 2,008 residue-matched triples (2,000 built with the quadratic-formula sampler, 8 hit at random): q | G′ in all of them, 0 failures.
- Among random non-matching triples, q | G′ never occurred.
- Converse test: in 13 random cases with q | G′, all satisfied both residue conditions.
- The identity A′t₁ − N t₂ = −M′D′ and G′ | D′ were asserted on every one of these states.

## 5b. Residue triples form a curve with q + O(√q) points

VERDICT: ACCEPT WITH FIXES.

Certified statement. Let q > 3 be prime, S ∈ F_q, C ∈ F_q^*, and let T = #{(a,b,c) ∈ (F_q^*)³ : a+b+c=S, abc=C}. Put f(x) = (Sx−1)² − 4Cx³. Then:
- T = #{(x,y) ∈ F_q² : y² = f(x)} − 2.
- disc f = −16C(27C − S³).
- Smooth case (27C ≠ S³): |T − (q−2)| ≤ 2√q, so T ≥ q − 2√q − 2. This is positive for every q ≥ 11.
- Singular case (27C = S³): q−3 ≤ T ≤ q−1.

Checks and fixes:
1. The change of variables is correct. For fixed a ≠ 0, b,c are the roots of t² − (S−a)t + C/a. The discriminant times x² with x = 1/a is f(x), and χ(x²) = 1. So T = Σ_{x≠0}(1+χ(f(x))) = #affine(y²=f) − #{points with x=0}. Since f(0) = 1, x = 0 contributes 2 points. The draft's "Remove x=0" is this −2. It should be written as an exact identity.
2. Singular locus. The draft says only "for a repeated root". It should say that the repeated root occurs exactly when 27C ≡ S³. This is the point a = b = c = S/3. I computed the discriminant with sympy: disc f = −16C(27C−S³). A triple root is impossible for q > 3: matching coefficients forces 3Cr³ = 1 and 4Cr³ = 1. Stripping the square leaves y'² = linear, which has q points, and the change happens only on the fiber x = r. The O(1) claim is correct.
3. Small q. "Success probability bounded below" needs q large. Counterexample at q = 7, S = 0, C = 3: f = 1 − 12x³ is a non-residue for every x ≠ 0, so T = 0 and the sampler loops forever. My first test script hung exactly here. This is harmless for q ≥ R → ∞. The statement should still say q ≥ 11, or say "for large q".
4. Atom bound (correct). Fixing any one coordinate leaves a quadratic in another coordinate, so there are ≤ 2 completions. With success probability ≥ 1/2 − O(q^{−1/2}), each coordinate value has probability O(1/q).

Computation:
- Exhaustive count of T for all primes 5 ≤ q < 200, 8 (S,C) pairs each, one pair forced singular.
- The identity T = #affine − 2 held in every case.
- Smooth cases: max |T−q|/√q = 2.646. This is the q = 7, T = 0 case, which fits the 2√q+2 bound.
- Singular cases (51): T − q ∈ {−3, −2, −1}.

## 5c. Central theorem (matched-box theorem plus the growing family)

VERDICT: ACCEPT WITH FIXES. Every step of the proof checks. The packet statement is imprecise in three places.

Certified statement (matched box). Hypotheses:
- a disjoint core with D > 0 and gcd(M,B) = 1;
- z = MB/D;
- X ≥ 6z, all existing primes < X, MN ≤ X^16;
- for the coprimality conclusion also: N ≤ log X, and |P| even if N is even.

Under these, a randomized algorithm with expected poly(log X) bit operations, for all X ≥ X₀ (absolute X₀), outputs:
- distinct primes p₁,p₂,p₃ ∈ [X,2X);
- a prime q ∈ [X/(log X)^8, 2X/(log X)^8] with q | G′ = gcd(M′B+N², A′N+M′²);
- DX³/2 ≤ D′ ≤ 8DX³;
- gcd(D′, M′N) = 1;
- G′ ≥ q ≥ D′^{1/20}.

Certified statement (family). For each n ≥ 3 there is a core with |P|, |Q| ≥ n, N odd, and s_Q ∈ (1−1/n, 1). Appending three primes from the theorem gives s_P′ = s_P + O(1/X) with s_P′s_Q ∈ (1−1/n, 1), so s_P′ + s_Q → 2. Then log D′ ~ 3 log X and log G′ ≥ (1−o(1)) log X, so G′ ≥ D′^{1/3−o(1)}, which is stronger than 1/20. Cost is expected poly(log X) with log X ≥ N.

Step-by-step check:
1. D′ = D·p₁p₂p₃(1 − zΣ1/pᵢ). Correct: M′ = M·P₃ and A′ = A·P₃ + M·V. I verified it exactly on the example. With pᵢ ≥ X ≥ 6z, zΣ1/pᵢ ≤ 1/2, which gives the two-sided bound and D′ > 0. The premium of 16 and the saving of log q − log 16 = log X − 8 log log X − O(1) follow.
2. Sampler. Verified in 5a/5b. Square roots by exponent (q+1)/4 for q ≡ 3 (mod 4) are correct. Picking q uniform by rejection takes O(log R) expected draws. At most 16 log X / log R + O(1) = O(1) primes of size ≥ R divide MN. B < N·|Q| ≤ N² < X, so "exclude factors of B" is vacuous for pᵢ ≥ X, though harmless.
3. Coprimality. I checked each prime separately.
   - p | M: D′ ≡ −A·P₃·B, a unit because gcd(A,M) = gcd(M,B) = 1.
   - Added pᵢ: D′ ≡ −MB·(product of the other two), a unit.
   - l | N: D′ ≡ −A′B with B a unit, so we need A/M + Σuᵢ ≢ 0 (mod l).
   - Odd l: u₁ = u₂ = 1 and u₃ ∉ {0, −(A/M+2)}. This is feasible for l ≥ 3.
   - l = 2: M is odd and A ≡ |P| (mod 2), so A/M + 3 ≡ |P|+1, which is nonzero iff |P| is even. The parity hypothesis is exactly right.
4. Distribution step (large sieve). Correct. Here is the precise form the write-up should state. Let F(t) = Σ e(pt) over the L primes p ∈ [X,2X) in the fixed class mod N. For prime q, Σ_r |L(q,r) − L/q|² = q^{−1} Σ_{h≠0} |F(h/q)|². The fractions h/q with q ∈ [R,2R] prime are spaced ≥ 1/(4R²). Gallagher's lemma on disjoint intervals of length δ = 1/(4R²) gives Σ|F(h/q)|² ≤ (δ^{−1} + 4πX)·L, using ∫|FF′| ≤ ‖F‖₂‖F′‖₂ with ‖F′‖₂ ≤ 4πX·L^{1/2}. Hence Σ_q Σ_r |L(q,r) − L/q|² ≤ (4R² + 4πX)L/R. The displayed ≪ is right.
   - A bad pair has deviation > L/(2q) ≥ L/(4R), so #bad ≤ 16(4R²+4πX)R/L.
   - The joint probability of a pair is ≤ O(log R/R)·O(1/R).
   - So P(bad) ≪ (X+R²) log R/(RL). With R = X/(log X)^8 and L ≫ X/(φ(N) log X) ≥ X/log² X, this is ≪ (log X)^{−5}.
   - The union bound over the 3 coordinates needs no independence, as claimed.
   - Good classes contain ≥ L/(4R) ≫ log⁶ X primes among ≤ X/(Nq) + 1 ≤ (log X)^8 candidates. Prime density ≥ c/log² X, so log⁴ X trials fail with probability exp(−c log² X). Repetition is negligible.
5. Siegel–Walfisz. The modulus is N ≤ log X, so all that is needed is L ≥ (1/2)·X/(φ(N) log X) uniformly for N ≤ log X. For such small moduli this follows effectively (Page/Landau: a possible exceptional zero costs at most exp(−c log X/(√N log² N)) = o(1)). So X₀ can be made effective. Calling it "Siegel–Walfisz" is not wrong, but the dependence of X₀ should be stated.
6. G′ ≥ D′^{1/20}. This uses D < MN ≤ X^16, so D′ ≤ 8X^19, and q ≥ X/(log X)^8. Correct for large X. The draft should say explicitly that D ≤ MN.
7. Family. The greedy constructions converge: reciprocals → 0 and the series diverges, so the skip-overshoot greedy approaches its target. N is odd, so no parity constraint. gcd(M,B) = 1 because factors of B are excluded from P. All hypotheses hold once X is a large power of 2 with log X ≥ N.

Required fixes to the packet statement:
- (F1) Define G. Write "G′ = gcd(M′B+N², A′N+M′²) on the side receiving the added primes". This G is asymmetric in P and Q, and the packet text does not define it.
- (F2) Define "mass → 2" as s_P′ + s_Q → 2 with s_P′s_Q → 1 from below. The draft never uses the word "mass".
- (F3) "Expected polynomial time" should read "expected poly(log X) bit operations, log X ≥ N = ∏Q". This is polynomial in the output length only. As a function of n, or of the core's bit length, it is at least exponential (N ≥ e^{(1+o(1)) n log n}).
- (F4) The sentence "The construction pays less than q even charging this factor and expected bit cost" mixes a denominator ratio with running time. It is not a mathematical statement. Drop it, or label it HEURISTIC.
- (F5) The theorem's 1/20 exponent comes from the hypothesis MN ≤ X^16. In the family itself the exponent is 1/3 − o(1). State whichever is meant.

Computation:
- Toy large-sieve sanity check on all primes in [X,2X):
  - X = 10^5, R = 100: Σ dev² / ((X+R²)L/R) = 0.0063.
  - X = 10^6, R = 300: 0.0046.
  - X = 10^6, R = 1000: 0.0298.
  - Zero bad pairs (count < L/(2q)) among 3,146 / 20,974 / 200,788 pairs.
- This only shows the inequality is far from tight at toy scale. It is not evidence for the asymptotic claim, which rests on the proof above.

## 5d. Elimination q | R²+eN² and chain telescoping (coupling reply)

VERDICT: ACCEPT, with minor fixes.

Certified statements. Put U = MB, x,y,w primes, P₃ = xyw, V = xy+xw+yw, E = DP₃ − UV = D′, d = Dx−U, e = dy−Ux, R = Uxy.

(i) E = ew − R and E/D = (x−z)(y−Ux/d)(w−R/e) identically, provided d,e ≠ 0. If E > 0 then d, e > 0 and all three factors are positive. This holds for any ordering. The draft's "x<y<w" is not needed for positivity.

(ii) For a prime q ∤ RUN: q | G′ ⟺ q | K = R² + eN² and w ≡ R/e (mod q).
- Derivation: matching both labels ⟺ ew ≡ R and Rw ≡ −N². Multiplying the second by e gives R² ≡ −eN².
- Conversely, q | K forces q ∤ e, and then w ≡ R/e kills both tops via the identity in 5a.

(iii) The window algorithm is correct as an interval test: 0 < E < DHq ⟺ R/e < w < (R+DHq)/e. Fix: the algorithm must also enforce that w is prime, w ∉ P∪Q∪{x,y}, and, if ordering is wanted, w > y. These are not stated.

(iv) Chain step. Let g | G. Then gcd(g, MN) = 1 automatically:
- gcd(G,N) | MB, which is coprime to N;
- gcd(G,M) | AN, which is coprime to M.

Then the next triple preserves g ⟺ P₃ ≡ 1 and V ≡ 0 (mod g), i.e. s ≡ 0. Proof: the first top becomes N²(1−P₃) mod g. Given P₃ ≡ 1, the second top becomes MN·s mod g.

(v) Telescoping. The identity Σ_k [log(G_{k+1}/G_k) − log(D_{k+1}/D_k)] = log(G_fin/G_init) − log(D_fin/D_init) is a tautology. "Equality at every step cannot compound" is trivially true. It carries no arithmetic content and should not be presented as a theorem beyond that.

Computation:
- 4,000 random small cores with random prime triples in [150, 3000):
  - E = ew − R and the factorization E/D = abc were checked exactly in Fractions in all 4,000 cases (all happened to have E > 0, with d, e > 0 asserted).
  - For every prime 3 ≤ q < 400 with q ∤ RUN, q | G′ ⟺ (q | K and ew ≡ R): 286,398 agreements, 0 disagreements.
- Chain rule: 2,130 (state, g | G, random triple) tests with G > 1, 0 disagreements. 47 of them preserved g.

Not checked: the "Conservation theorem in an explicit model", the HEURISTIC sections, and the couple.py / unequal.py / adaptive.py tables. They are outside 5d as worded in the packet, and I did not rerun those scripts.

## Explicit example

VERDICT: ACCEPT WITH FIX (verified exactly).

Fix: state the orientation. The packet says "the seed from … rank 1, plus primes …". In the TSV's own orientation (P = column `P`, 25 primes), gcd(M,B) = 190. the construction script therefore swaps sides. The three primes are appended to the other side: the 34-prime complement of `P` among primes ≤ 317, with dropped/added as listed. Without this the example cannot be reproduced.

Verified exactly (sympy, independent reimplementation, integers and Fractions):
- After orientation: gcd(M,B) = 1. D = 1331218698600543694317519306695611280855829487890687080789057109416755073719537477712977640 > 0, with gcd(D,MN) = 190.
- X = 6⌈z⌉ = 739085911928595964870530, and X ≥ 6z.
- q = 62652862215789926719: prime (sympy BPSW), 66 bits, q ≡ 3 mod 4, q ∤ MNB.
- The three primes are prime (sympy), 80 bits each, and all lie in [X, 2X).
- Sum and product residue conditions hold mod q.
- G′ = gcd(M′B+N², A′N+M′²) = 62652862215789926719 exactly (= q).
- G′ | D′, D′ > 0, and D′ equals the closed form D·P₃ − MB·V.
- DX³/2 ≤ D′ ≤ 8DX³.
- gcd(D′, M′N) = 1 (live).
- log q / log D′ = 0.122266, so G′^20 ≥ D′.
- log(D′/D) = 165.308 nats, log q = 45.584 nats, so the gross balance against the seed is −119.7 nats.
- Scope: the example is not an instance of the theorem's coprimality hypotheses. N has 48 decimal digits, far above log X ≈ 55. It validates 5a and the sampler only. Liveness held after the fact.
- Table reproduction: I reran a copy of the construction script with the gp call replaced by sympy.isprime. Output lines 1–9 are byte-identical to its output file, and all 1,600 q and lift primes pass sympy.isprime. I did not call PARI. The packet's "PARI isprime accepted all 1,600" is therefore not independently confirmed by me, but an independent BPSW test agrees.

## Not verified

- PARI certification (replaced by sympy BPSW, which is a probable-prime test, not a certificate).
- The effective form of X₀ in 5c (argued above, not written out in full).
- The coupling-reply experiments and model-conservation theorem (out of the 5d scope).
