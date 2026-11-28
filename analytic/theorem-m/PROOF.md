# Theorem M: few frequencies have a small Bohr sum (a power saving, by moments and CRT)

2026-11-28. Written by a subagent (K2). Every inequality was checked by hand. `tail_probe.py` is a numeric
sanity probe; its output is in `tail_probe_1e7.txt`. Neither is part of the proof.

**Verdict: PROVED, with one correction to the lead's argument.**
- With a *sharp* average over h ≤ T, the CRT boundary errors add up over the N^{2m} index tuples. That
  forces m ≈ L/(3 log Y) and gives η → 1/3, not 1/2.
- The lead's m = ⌊L/(2 log 2Y)⌋ − 1 and η → 1/2 come back once the sharp cutoff is replaced by a Gaussian
  majorant (§2). Its Poisson tail e^{−π(T/D)²} kills the accumulated error, and every needed constant is then
  explicit.
- The result is a uniform-in-k case of **Halász's level-set lemma**. §4 gives a second proof that is literally
  Halász's argument. It is new only in modest ways (§7).

## 0. Notation
- 𝒫 = primes in (Y, 2Y], N = #𝒫, with Y ≥ 10. ‖x‖ is the distance to the nearest integer, and e(x) = e^{2πix}.
- S(ν) = Σ_{p∈𝒫} ‖ν/p‖². T ≥ 1 and L = log T.
- E_p := (1/p)Σ_{a mod p} ‖a/p‖² = 1/12 − 1/(12p²). Proof: Σ_{|a|≤(p−1)/2} a² = p(p²−1)/12.
- X_p(h) := ‖h/p‖² − E_p and μ := Σ_p E_p = N/12 − Σ_p 1/(12p²).

## 1. Facts about a single prime
(F1) **Exact moments.** Under U uniform mod p, E X_p(U) = 0 and E X_p(U)² = (p²−1)(p²−4)/(180p⁴) < 1/180.
For the second, use Σ_{j≤n} j⁴ = n(n+1)(2n+1)(3n²+3n−1)/30 with n = (p−1)/2. This gives
E‖U/p‖⁴ = (p²−1)(3p²−7)/(240p⁴). Subtract E_p².

(F2) **Fourier ℓ¹ bound.** f(x) := ‖x‖² − 1/12 = Σ_{n≠0} (−1)ⁿ/(2π²n²)·e(nx), absolutely convergent. This is
‖x‖² = 1/12 + B₂({x+½}), with B₂ the Bernoulli polynomial. Sampling at x = a/p and taking the finite DFT
gives X_p(a) = Σ_{k mod p, k≢0} c_p(k)e(ka/p). Here c_p(k) = Σ_{n≡k (p)} (−1)ⁿ/(2π²n²) for k ≢ 0, and the
k ≡ 0 coefficient vanishes because the mean is exactly E_p. Hence

  Σ_{k≢0}|c_p(k)| ≤ Σ_{n≠0} 1/(2π²n²) = 1/6, and so |X_p| ≤ 1/6.

## 2. The weighted moment lemma (general form)

Fix w(x) = exp(−π(x−½)²) and set W := Σ_{h∈ℤ} w(h/T). Write E_w g := W^{−1}Σ_{h∈ℤ} w(h/T)g(h). Note that
**h ranges over all of ℤ**. The theorem is about integers in [1, T], and on that set w(h/T) ≥ e^{−π/4}.

(W1) Poisson summation gives Σ_h w(h/T)e(hθ) = T Σ_{n∈ℤ} ŵ(T(n−θ)), with |ŵ(ξ)| = e^{−πξ²}. Hence:
- T(1−3e^{−πT²}) ≤ W ≤ T(1+3e^{−πT²}), so T/W ≤ 2 for T ≥ 1;
- E_w e(hθ) = 1 if θ ∈ ℤ;
- if ‖θ‖ ≥ 1/D, then |E_w e(hθ)| ≤ (T/W)·2e^{−πT²‖θ‖²}(1 + Σ_{j≥1}e^{−πT²j²}) ≤ 6e^{−π(T/D)²}.

**Lemma 1 (moments ≈ independent model).** For each p ∈ 𝒫 let g_p : ℤ/pℤ → ℝ satisfy
g_p(a) = Σ_{k≢0} a_p(k)e(ka/p), Σ_k |a_p(k)| ≤ A, |g_p| ≤ B and (1/p)Σ_a g_p(a)² ≤ v. Put Z(h) = Σ_p g_p(h).
Assume m ≥ 1 and T ≥ (2Y)^{2m+1}. Then

  E_w Z^{2m} ≤ (√(2mNv) + mB)^{2m} + 6(NA)^{2m}·e^{−4πY²}.

*Proof.* Expand: Z^{2m} = Σ_{(p_1,…,p_{2m})} Σ_{(k_i)} Π a_{p_i}(k_i)·e(hθ), where θ = Σ_i k_i/p_i. Let Q be
the set of distinct primes in the tuple, put K_q = Σ_{i: p_i=q} k_i, and D = Π_{q∈Q} q ≤ (2Y)^{2m}. Then
θ = Σ_q K_q/q.

Because the q are distinct primes, θ ∈ ℤ ⟺ q | K_q for every q, by CRT: multiply by D and reduce mod q.
If θ ∉ ℤ, then ‖θ‖ ≥ 1/D.

*Main term (θ ∈ ℤ).* By (W1), these terms contribute exactly Σ_tuples E_ind[Π g_{p_i}(U_{p_i})], with
(U_q) independent and uniform. Indeed E_ind Π_q e(K_qU_q/q) = 1[all q | K_q].

For a tuple in which some q occurs exactly once, E_ind vanishes, since E g_q = 0 (the a_q(0) coefficient is
0). Otherwise |E_ind| ≤ Π_q E|g_q|^{a_q} ≤ Π_q v·B^{a_q−2}. Group tuples by the partition of {1..2m} into j
blocks, each of size ≥ 2 (so j ≤ m). There are at most N^j ways to assign primes to the blocks.

Partitions into j blocks of size ≥ 2 number at most C(2m,2j)·(2j−1)!!·j^{2m−2j}: choose two "core" elements
of each block, pair them, then place the rest. With (2j−1)!! ≤ (2m)^j and j ≤ m:

  main ≤ Σ_j C(2m,2j)(2mNv)^j(mB)^{2m−2j} ≤ (√(2mNv) + mB)^{2m}.

*Error (θ ∉ ℤ).* By (W1), with T/D ≥ 2Y, each (tuple, k) term is at most Π|a|·6e^{−4πY²}. Summing over
tuples and k gives at most 6(NA)^{2m}e^{−4πY²}. ∎

**Remark (why the sharp average fails).** With h uniform on [1, T] instead, each term carries an error of
size about 2·Π|a|·D/T. That error does not decay, so the total (NA)^{2m}(2Y)^{2m}/T forces
(2m)log(2YN) ≲ L, that is m ≈ L/(3 log Y). In the lead's sketch, "error O(D/T) per expectation" was never
multiplied by the N^{2m} tuples.

## 3. Theorem M

**Theorem M.** Let Y ≥ 10, T ≥ 1, L = log T, and let m ≥ 1 be an integer with

  (2m+1)·log(2Y) ≤ L  and  m ≤ 0.4N.

Then for every κ < 1/12 − 1/(12Y²):

  #{1 ≤ h ≤ T : S(h) < κN} ≤ 2e^{π/4}(1+3e^{−πT²})·T·(C_κ m/N)^m,  with  C_κ = 2/(45(1/12 − κ − 1/(12Y²))²).

For κ = 1/24 and Y ≥ 30: C ≤ 25.8 (at Y = 10 it is 26.7), so **#{h ≤ T : S(h) < N/24} ≤ 4.4·T·(26m/N)^m** for T ≥ 2. There are no further
lower-order terms.

*Proof.* Apply Lemma 1 with g_p = X_p. By (F1) and (F2), A = B = 1/6 and v = 1/180.

- *Main term.* 2mNv = mN/90, and m/6 ≤ √(mN/90) ⟺ m ≤ 0.4N. So the main term is
  ≤ (2√(mN/90))^{2m} = (2mN/45)^m.
- *Error term.* It is 6(N/6)^{2m}e^{−4πY²} ≤ (2mN/45)^m, because
  log 6 + m·log(45N/(72m)) ≤ 2 + N log N ≤ 4πY² (N ≤ Y).

So E_w(S−μ)^{2m} ≤ 2(2mN/45)^m.

If S(h) < κN, then |S(h) − μ| > μ − κN ≥ N(1/12 − κ − 1/(12Y²)) =: Nβ. Hence

  #{1≤h≤T : S(h)<κN} ≤ e^{π/4}Σ_{h∈ℤ}w(h/T)(S(h)−μ)^{2m}/(Nβ)^{2m} = e^{π/4}W·E_w(S−μ)^{2m}/(Nβ)^{2m}
                    ≤ 2e^{π/4}(1+3e^{−πT²})T·(2m/(45β²N))^m. ∎

**Choice of m and the exponent η.** Take m = ⌊(L/log 2Y − 1)/2⌋, which is ≥ the lead's ⌊L/(2log 2Y)⌋ − 1.
Then

  #bad ≤ 4.4·T^{1−η},  η = η(L) := m·log(N/(26m))/L ≥ (1 − 3log(2Y)/L)·log(N/(26m))/(2 log 2Y).

- If L = N^{o(1)} (and L/log Y → ∞): log(N/26m)/log 2Y → 1, since log N = log Y − log log Y + O(1). So
  **η → 1/2.**
- If L ≤ N^{1−ε}·log 2Y: m ≤ N^{1−ε}/2, log(N/26m) ≥ ε log N − log 13, and **η ≥ ε/2 − o(1).**
- The bound is nontrivial exactly when m < N/26, that is L ≲ N·log(2Y)/13. That is beyond the conjectured
  range e^{cN} for small c.

**Real ν.** For x, y ∈ ℝ, |‖x‖² − ‖y‖²| ≤ |x − y|·(‖x‖+‖y‖) ≤ |x − y|. So if |ν − h| ≤ ½, then
|S(ν) − S(h)| ≤ Σ_p 1/(2p) ≤ N/(2Y). Each ν ∈ [0, T] is within ½ of some h ∈ {0, …, ⌈T⌉}, and S(0) = 0.
Hence

  meas{ν ∈ [0,T] : S(ν) < κN − N/(2Y)} ≤ 1 + #{1 ≤ h ≤ T+1 : S(h) < κN}.

For Y ≥ 300 and κ = 1/24 this gives meas{ν ≤ T : S(ν) < N/25} ≤ 1 + 4.4(T+1)(26m/N)^m. The real-variable
version of §4 needs no transfer at all.

**Sanity check: the genuinely bad set.** Every h ≤ Y/5 has S(h) ≤ N(h/Y)² < N/24. So #bad ≥ Y/5. The bound
is consistent with this, since T ≥ (2Y)^{2m+1} makes T·N^{−m}·… ≥ T^{1/2}·(2Y)^{1/2} > Y.

## 4. Second proof: Halász's argument, for real ν directly

Put f(t) = Σ_p e(t/p). Since cos(2πx) ≥ 1 − 2π²‖x‖², S(t) < κN implies Re f(t) ≥ N(1 − 2π²κ). For
κ = 1/24 this is ≥ 0.1775N.

With the continuous weight, ∫ w(t/T)e(tθ)dt = T·ŵ(−Tθ). Expand |f|^{2k} = Σ e(t(Σ_{i≤k}1/p_i − Σ_{i≤k}1/p′_i)).
Write θ = Σ_q m_q/q with |m_q| ≤ k < Y < q. Then θ = 0 ⟺ every m_q = 0, by CRT as above, and that happens
for at most k!·N^k tuples. Otherwise |θ| ≥ (2Y)^{−2k}.

For T ≥ (2Y)^{2k+1}:

  meas{t ∈ [0,T] : S(t) < N/24} ≤ e^{π/4}T[k!N^k + N^{2k}e^{−4πY²}]/(0.1775N)^{2k} ≤ 4.4·T·(32k/N)^k.

This is the same theorem, with constant 32 for real t. It is exactly Halász's level-set lemma (Halász 1977;
Tao–Vu, *Additive Combinatorics*, §7.4, cited from memory), made uniform in k = L/(2 log 2Y) by the
Gaussian weight. Only the dissociativity of {1/p} up to order k is used, and that is the CRT statement.

## 5. Optimality: why the method stops at T^{−1/2}

(a) **Intrinsic to Theorem M.** m·log(N/(Cm)) ≤ m·log N < m·log 2Y ≤ L/2. So η < 1/2 always.

The ½ has a precise source. The order-2m main term lives on tuples in which every prime appears at least
twice, so it has at most m distinct primes. The CRT modulus, however, involves all 2m primes. The saving is
N^{−m} ≈ (2Y)^{−m}, against a modulus budget (2Y)^{2m} ≤ T.

(b) **k-wise information alone cannot do better.** Theorem M uses only the following: the joint law of the
residues of h, restricted to ≤ 2m primes, is the independent one (exactly, after the Gaussian weighting, for
the relevant functions).

- *Rigorous elementary construction.* Take k-wise independent unbiased bits on {0,1}^N, with
  μ = aδ₀ + (1−a)ρ and ρ(x) = 2^{−N}(1 − cΣ_{1≤|U|≤k} χ_U(x)), where c = 1/Σ_{1≤j≤k}C(N,j) and
  a = 1/Σ_{0≤j≤k}C(N,j). Then ρ ≥ 0 and μ̂(U) = 0 for 1 ≤ |U| ≤ k. This puts mass ≈ (k/(eN))^k on the
  all-zero point (the analogue of S = 0).
- *Sharp version (standard, from memory).* Among laws with prescribed moments up to 2n, the maximal mass at
  a point x is the Christoffel function 1/Σ_{j≤n}P_j(x)². This is the Markov–Stieltjes/Krein extremal
  property, attained when the quadrature with node x is admissible. For the binomial reference at x = 0 it
  equals 1/Σ_{j≤n}C(N,j) ≈ (n/(eN))^n with k = 2n. That matches the Markov-from-2m-moments bound
  (Cm/N)^m up to the constant C. (Benjamini–Gurel-Gurevich–Peled treat the Boolean k-wise case; cited from
  memory, not checked.)

So with k ≤ L/log 2Y-wise information, no argument certifies a tail below about (k/N)^{k/2} ≈ T^{−1/2}.

(c) **Relation to the size barrier (Bohr §3).** The two barriers come from one fact, Π(K+1 primes of 𝒫) > T
with K = L/log 2Y, used in dual ways:
- the size barrier: one integer ≤ T can absorb only K primes;
- the CRT barrier: residues modulo at most K primes of h ≤ T are equidistributed.

But they are spent in different currencies.
- The pointwise (sup) barrier stops at L ≍ N^{1/3}. Bohr's abstract configuration has S ≍ N/L².
- The density barrier lets the bad set be T^{1/2}. It holds at every L ≤ cN log Y, and the abstract
  configuration does not contradict it, because one h is far fewer than T^{1/2}.

Neither implies the other. Excluding bad h entirely by counting would need T^{1−η} < 1, which is impossible
since η < ½. This is Bohr §4.1's "a sample of size T cannot be shown to avoid an event of probability
≪ 1/T": Theorem M certifies only ≥ T^{−1/2}.

## 6. Consequences

**6a. The LLT, honestly.** Take φ(ν) = Π cos(πν/p) and |φ| ≤ e^{−(π²/2)S}. For Y ≥ 300 Theorem M gives:

  |φ(ν)| ≤ e^{−(π²/50)N} ≤ e^{−0.197N} for all ν ∈ [0,T] outside a set of measure ≤ 1 + 4.4(T+1)T^{−η}.

- **Pointwise LLT range (δ₀): not improved in exponent.** By Bohr Prop. 2, each surviving bad integer costs
  ≍ e^{−11.1S(h)} in ∫|φ|. Step 5 of `analytic_llt` still needs pointwise Lemma 2 on the bad set. Its
  requirement Y/(831L² log Y) ≥ 2L becomes ≥ (2−η)L, so L* grows by the factor (2/(2−η))^{1/3}. At
  L ≍ N^{1/3}, η ≈ 1/3 and the factor is 1.06; the ceiling as η → ½ is (4/3)^{1/3} = 1.10. The exponent 1/3
  is unchanged.
- **No L² LLT at small scales.** Plancherel gives ∫|P(X∈x+I) − G(x+I)|²dx = ∫|1̂_I|²|φ−ψ|². The range
  ν ∈ [Y/2, 1/δ] contributes up to δ²·(1/δ)^{1−η}. That swamps the main term δ²/σ as soon as δ < σ^{1/(1−η)}.
- **What it does give: a power-type anticoncentration (small-ball) bound beyond N^{1/3}.**

  **Corollary C.** For Y ≥ 300, T ≥ (2Y)³ and m = m(T) as above, by Bohr Prop. 1 together with
  ∫_0^{Y/2}|φ|² ≤ Y/√(πN):

    P(|X−X′| ≤ 1/(2T)) ≤ (π²/2)[Y/(√(πN)T) + 2/T + e^{−0.39N} + 4.4(1+2/T)(26m/N)^m] ≪ T^{−η} + e^{−0.39N},

  and so Q(X; ε) := sup_x P(|X−x| ≤ ε) ≤ P(|X−X′| ≤ ε)^{1/2} ≪ ε^{η/2} + e^{−0.19N}.

  Compare Theorem A of `analytic_llt`: Q(X; ε) ≤ Q(X; δ₀) ≈ δ₀/σ. Corollary C is stronger once
  log(1/ε) ≳ 0.17·N^{1/3}/η. It stays nontrivial up to log(1/ε) ≈ N^{1−ε′}·log Y, where it gives ε^{ε′/4}.
  It is still far from the Gaussian prediction ε/σ, and from the atom floor 2^{−N}.

**6b. Windows of consecutive integers.**

**Corollary W.** Let Y ≥ 10, 1/Y ≤ t ≤ 1/20, J+1 = ⌊1/(2t)⌋, T ≥ (2Y)^{2m+1} and m ≤ 4N/(3J). Then

  #{1 ≤ h ≤ T : at least N/2 primes p ∈ 𝒫 divide some n ∈ [h−tY, h+tY]} ≤ 4.4·T·(534m/(NJ))^m ≤ 4.4·T·(1320·t·m/N)^m

(the last form uses J ≥ 0.9(J+1) ≥ 0.81/(2t) when J+1 ≥ 10).

*Proof.* If p | n with |n − h| ≤ tY, then ‖h/p‖ ≤ tY/p < t ≤ 1/(2(J+1)).

The Fejér kernel F_J(x) = (J+1)^{−1}(sin π(J+1)x / sin πx)² lies in [0, J+1]. For ‖x‖ ≤ 1/(2(J+1)) it is
≥ 4(J+1)/π², since sin πy ≥ 2y on [0, ½].

Let g_p(a) = F_J(a/p) − 1 = Σ_{0<|j|≤J}(1−|j|/(J+1))e(ja/p). Since 2J < p, the frequencies are distinct and
nonzero mod p. Lemma 1 applies with:
- A = Σ|coeff| = J;
- B = J;
- v = 2Σ_{i≤J}i²/(J+1)² = J(2J+1)/(3(J+1)) ≤ 2J/3, by Parseval.

For a bad h, Z(h) ≥ (N/2)·4(J+1)/π² − N ≥ 0.1(J+1)N, using J+1 ≥ 10.

For m ≤ 4N/(3J), the main term is ≤ (2√(4mNJ/3))^{2m} = (16mNJ/3)^m, and the error term is smaller (as in
§3). Markov with threshold (0.1JN)^{2m}:
- P_w ≤ 2(16mNJ/3)^m/(0.01J²N²)^m = 2(534m/(NJ))^m;
- count ≤ e^{π/4}(1.01)·T·2(534m/(NJ))^m. ∎

Heuristic scale: a typical window has ≈ 1.4tN such primes, so "≥ N/2" is rare when t is small. Corollary W
says the exceptions number ≤ T^{1−η′}, with η′ = m·log(NJ/534m)/L. That is ≈ ½ + log(1/t)/(2 log 2Y) − o(1)
when L = N^{o(1)}, so it is better than T^{1/2} when t → 0. (Note that S(h) small does *not* follow from "≥ N/2
primes": the other half can contribute up to N/8 > N/24. That is why the Fejér test function is used instead
of S. The lead's one-line derivation via S is wrong as stated.)

## 7. Prior work
- **`pipeline/analytic_bohr/PROOF.md` §4.1 already sketches this method.** It says: "moments of S − N/12 of
  order 2m match the independent model when m ≲ L/(2 log 2YK); Markov gives (Cm/N)^m =
  T^{−(1−α)/4(1+o(1))}", and that this is always ≥ T^{−1/2}.
  - That sketch had no proof, a Fourier-truncation loss log(2YK), and the exponent (1−α)/4.
  - Theorem M makes it rigorous with explicit constants and corrects the exponent to (1−α)/2: with
    m ≈ L/(2 log 2Y) and log(N/Cm) ≈ (1−α)log N, the exponent is (1−α)/2.
- **Halász (1977)**, "Estimates for the concentration function of combinatorial number theory and
  probability", Period. Math. Hungar. 8. Its level-set lemma, as in Tao–Vu §7, is the same argument (§4).
  - The classical statements have constants depending on k.
  - Uniformity in k ≍ L/log Y is what one needs here, and the Gaussian weight gives it. This is folklore-level.
  - Halász's inequality applied to a_p = 1/p (only trivial solutions up to order k when (2Y)^{2k} < 1/ε) already
    gives Q(X; ε) ≲_k N^{−k−1/2}·…, which is Corollary C up to the k-dependence of the constants.
  - Bibliographic details are cited from memory and were not checked this session.
- **GTZ (arXiv:1911.11969) and KMS (arXiv:2605.04694).** A subagent read the HTML; the ends of both papers
  came only as model-extracted summaries.
  - Both bound the characteristic function pointwise (sup) by the divisor count, then integrate.
  - Neither uses a measure or level-set bound, Halász, high moments of Σe(t/p), or CRT/k-wise independence.
  - Neither proves a power-type upper small-ball bound; KMS's Lemma 2.1 is a *lower* bound, linear in η.
- **Montgomery–Vaughan / the large sieve** give the second moment (m = 1) only.
- **What is new (modest):**
  1. The explicit, uniform-in-m statement with the Gaussian-weight device, including the observation that
     the sharp-cutoff version loses η → 1/3.
  2. The corrected exponent relative to Bohr §4.1.
  3. Corollary C: power-type anticoncentration for the 1/p subset sum at scales e^{−N^{1/3}} > ε > e^{−N^{1−ε}}.
     This is not in GTZ or KMS, but it is a direct instance of Halász's method, so it is probably folklore.
  4. Corollary W.

## 8. Numerics (`tail_probe.py`, T = 10⁷; output in `tail_probe_1e7.txt`)
- **Y = 200 (N = 32), threshold N/24 = 1.33.**
  - Bad counts at T = 10³, 10⁴, …, 10⁷: 108, 108, 108, 260, 2896.
  - The first 108 are the genuine low-frequency h < Y.
  - The independent model predicts T·3.6·10^{−4} ≈ 3580 at 10⁷.
  - Empirical moments E(S−μ)^{2m} against the model, m = 1…4: 0.1778/0.1778, 0.0939/0.0940, 0.0847/0.0827,
    0.128/0.103. So moment matching already holds well below the T ≥ (2Y)^{2m+1} the proof requires.
- **Y = 1000 (N = 135).**
  - 417 bad h, all with h < 10⁴ (low frequency); none in (10⁴, 10⁷].
  - Min S over h ≥ 2Y is 7.70 = 0.057N.
  - Higher empirical moments exceed the model because of those ~400 low-frequency h, each with S ≈ 0. That
    is exactly the genuinely bad set, which the theorem's bound must, and does, absorb.
- **The theorem is vacuous at these sizes.** m = 1 needs T ≥ (2Y)³ (6.4·10⁷ and 8·10⁹), and
  4.4(26m/N)^m ≥ 0.65. The numerics support the model, not the constants.

## Referee corrections (main session, ../../reviews/theorem-m/REVIEW.md, 2026-11-28): VERIFIED, nothing false; fold these in before any public use
1. "η ≥ ε/2" also needs L/log Y → ∞ (at m = 1 the floor gives η ≈ 1/5).
2. The φ corollary reads 4.5·T^{1−η} and needs Y ≥ 300 (not 4.4 with Y ≥ 30).
3. Corollary C uses P(|X − X′| ≤ 2ε)^{1/2}.
4. The "elementary" optimality construction in §5(b) only gives T^{−1}; the T^{−1/2} optimality rests on Markov–Krein (not load-bearing).
Novelty per referee: modest / folklore; new are the explicit constants, the sharp-cutoff 1/3 observation, and Corollaries C and W.
