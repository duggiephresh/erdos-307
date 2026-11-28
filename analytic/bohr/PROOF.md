# The short-range Bohr bound behind the 1/p local limit theorem: no improvement past N^{1/3}, and why

2026-11-28. Written by a subagent. Every inequality was checked by hand. `minS_probe.py` is a numeric sanity
probe and is not part of any argument.

**Verdict: NO IMPROVEMENT (unconditional), plus one conditional improvement and a barrier analysis.**
- The literature (§1) has nothing better than exp(−N^{1/3−ε}) for this kind of question.
- Route (A), pointwise: every argument that uses only sizes stops at log T ≍ N^{1/3}. That covers the divisor
  trick, Gallagher's larger sieve, and Coppersmith/Howgrave-Graham lattices. §3 gives an explicit "abstract
  configuration" that meets every size constraint and still has S(h) ≍ N/L².
- Route (B), averaging: it is self-dual (§4, Prop. 1). Its L² form is *exactly* the small-ball problem for
  X − X′ at scale 1/T. It also cannot avoid pointwise control, because one bad integer frequency already costs
  measure ≍ 1 (Prop. 2). Its truncated (support ≤ m) forms certify only probabilities ≥ T^{−1/2}, so the
  exponent 1/3 survives and only constants change.
- **Conditional (Prop. 3):** suppose the number of "bad" integer frequencies h ≤ T is at most exp(c·N/L²).
  Then the local limit theorem (LLT) reaches log(1/δ₀) ≍ (N/log Y)^{1/2}, which would beat the exponent 1/3.
  This counting hypothesis is itself out of reach of the large sieve and the larger sieve (§4.3).
- **Conjecture (§5):** S(ν) ≥ c·N for all ν ∈ [Y/2, e^{cN}]. This would give δ₀ = e^{−c′N}, and Dirichlet
  shows it is sharp up to the constant.

## 0. Notation
These follow `../analytic_llt/PROOF.md`.
- 𝒫 = primes in (Y, 2Y], N = #𝒫 ~ Y/log Y.
- φ(ν) = ∏_{p∈𝒫} cos(πν/p).
- S(ν) := Σ_{p∈𝒫} ‖ν/p‖².
- T = e^L is the top frequency, and t denotes a window half-width relative to p.
- Lemma 1 there gives |φ(ν)| ≤ exp(−(π²/2)S(ν)).
- Step 5 there needs |φ| ≤ T^{−2} on [Y/2, T], which means S ≥ (4/π²)L. Lemma 2 there gives
  S(ν) ≥ Y/(4096 L² log Y) for every L ≤ Y/24 (the proof of Step 5 uses only 3L ≤ Y/8).
- The exponent 1/3 comes from the requirement N/L² ≳ L.

## 1. Literature (task 1)
Searched: "local limit theorem sum of reciprocals of primes", "signed harmonic sums small values",
"anticoncentration random harmonic series", "prime factors in (y,2y] of products of consecutive integers",
and Bohr/Littlewood–Offord terms. I also grepped `refs/bonfioli/paper_erdos307.tex` for local limit / small
ball / anticoncentration / Littlewood / Bohr / Halász. Its only hits are Hardy–Littlewood and Halász–Delange,
which are unrelated.
- Bettin–Molteni–Sanna (C. R. Math. 2018, arXiv:1806.05402): exp(−C log²N). Their numerics suggest the truth
  is exp(−N/2 + o(N)). The second claim comes from a search snippet; I did not read the text.
- Gambini–Tonon–Zaccagnini (arXiv:1911.11969), with the Benatar–Nishry addendum: exp(−N^{1/3−ε}).
- Klurman–Munsch–Sun (arXiv:2605.04694 v1, 6 May 2026; only version listed). The abstract states
  exp(−c₀N^{1/3}/(log N)^{1/3}). Their small-ball lemma is the same divisor mechanism.
- No improvement of the exponent 1/3 turned up for any of these sums, nor any unconditional anticoncentration
  result at a scale e^{−N^{α}} with α > 1/3.
- Adjacent but not applicable: van Doorn–Tang (arXiv:2606.19863, Erdős #451) study products of consecutive
  integers that *avoid* (k, 2k]. We need windows that *hit* many primes, which is the opposite direction.
- Caveat: searches were snippet-level. A paper published in the last few weeks could have been missed.

## 2. What exactly has to be beaten
Step 5 needs a lower bound S(ν) ≥ C·L on [Y/2, T]. For the L¹ version, it needs that bound off a set that is
small in a weighted sense. If S(h) < CL, then the set G = {p : ‖h/p‖ < t} with t = (2CL/N)^{1/2} satisfies
|G| ≥ N/2. Every p ∈ G divides one of the 2R+1 integers h − r with |r| ≤ R := 2tY. Comparing sizes:

  |G|·log Y ≤ log ∏_{|r|≤R} |h − r| ≤ (2R+1)(L + log 2), which gives N log Y/2 ≲ 4tY·L ≈ 4tN log Y·L,

that is, **tL ≳ 1/8**. With t ≍ (L/N)^{1/2} this becomes L³ ≳ N. Every route below hits this same
inequality, "tL ≳ 1".

## 3. Route (A), the pointwise bound: the capacity barrier

**3.1 Optimality of the divisor trick among size arguments.** Call the following the *size data* of a
hypothetical h ≤ T:
- (i) each bad p divides an integer n_p = h − r_p with |r_p| = ‖h/p‖·p;
- (ii) distinct primes;
- (iii) |n_p| ≤ 2T.

*Abstract configuration.* Put K = ⌊L/log 2Y⌋ and ρ = ⌈N/(2K)⌉. Assign K primes to each r with |r| ≤ ρ, so
that each "n_r" is a product of K primes of 𝒫. Then |n_r| ≤ (2Y)^K ≤ T, so (i)–(iii) all hold. For this
configuration

  S ≤ Σ_{|r|≤ρ} K·(r/Y)² ≈ 2Kρ³/(3Y²) ≈ N³/(12K²Y²) ≈ N/(12L²)   (using Y ≈ N log Y).

So no argument that uses only (i)–(iii) can prove S ≳ L once L³ ≫ N. Lemma 2's N/(4096L²) is sharp for that
class up to the constant.

*The extremal object (the obstruction).* Realizing this configuration needs a run of ≈ N log Y/L consecutive
integers near e^L. At L ≈ N^{1/3} that is ≈ Y^{2/3}(log Y)^{1/3} integers, each a product of ≈ L/log Y primes
from (Y, 2Y]. Heuristically no such h exists: the number of prime-to-residue assignments times T/∏𝒫 is
exp(L − (1 + o(1))N log(L/log²Y)) → 0. But proving that no h exists is a simultaneous-approximation
("CRT with small errors") statement, and no unconditional tool goes beyond sizes. The abc conjecture does not
help either: 𝒫-composed integers are squarefree, so rad(n) ≈ n.

**3.2 Larger sieve (Gallagher).** Let the bad h lie in ν(p) ≈ 2tp classes mod p for p ∈ G. The bound
|B| ≤ (Σ log p − L)/(Σ log p/ν(p) − L) is nontrivial only when Σ_{p∈G} log p/(2tp) ≈ 0.35/t exceeds L. That is
the same condition, tL ≲ 1.

**3.3 Coppersmith / Howgrave-Graham / May.** Take f(x) = ∏_{|r|≤R}(x − r), of degree d = 2R+1 ≈ 4tY, and
M = ∏𝒫, so log M ≈ Y. A bad h satisfies gcd(f(h), M) ≥ M^β with β ≈ 1/2. One lattice works for every
divisor b at once, so the method yields a nonzero polynomial vanishing at every bad h with |h| ≤ M^{β²/d}.
That means at most deg-many bad h. But log M^{β²/d} ≈ 1/(16t), so the reach is tL ≲ 1/16. This is *worse*
than the trivial bound by the factor β, because the trivial bound d·L ≳ β log M is already the size bound.

**3.4 Layering does not help.** The divisor bound can be applied at every level η, not just one. Then
N ≤ CL/η² + 4ηNL, and this forces η ≍ N^{−1/3} and again L ≲ N^{1/3}. The extremal layer profile is
exactly the abstract configuration of 3.1.

## 4. Route (B), averages over ν

**Proposition 1 (the L² route is self-dual).** For T > 0,

  ∫ (1 − |ν|/T)₊ |φ(ν)|² dν = E[F_T(X − X′)],  F_T(x) = T·(sin πTx/(πTx))²,

with X′ an independent copy of X. Hence ∫_{−T}^{T}|φ|² ≥ (4/π²)·T·P(|X − X′| ≤ 1/(2T)) ≥ (4/π²)·T·2^{−N}.

*Proof.* |φ(ν)|² = |E e(νX)|² = E e(ν(X − X′)), and the triangle (1 − |ν|/T)₊ has Fourier transform F_T.
Apply Fubini. For |x| ≤ 1/(2T), sin(πu)/(πu) ≥ 2/π with u = Tx, so F_T(x) ≥ 4T/π². Finally
P(X = X′) = 2^{−N}. ∎

So any mean-square bound for φ over |ν| ≤ T *is* a small-ball (anticoncentration) bound for X − X′ at scale
1/T. That is the original problem for the symmetric ±1/p, 0 sum. The same holds for Halász/Esseen (which need
∫|φ|) and for Rudelson–Vershynin. For the latter, dist(θa, ℤ^N)² = S(ν) with a = (1/p)/‖(1/p)‖₂, so their
LCD hypothesis "dist ≥ α up to level D" is literally "S ≥ α² on [·, T]". Cauchy–Schwarz then also loses √T.

**Proposition 2 (one bad integer costs measure ≍ 1).** Let h ∈ ℤ with ‖h/p‖ ≤ 1/8 for all p ∈ 𝒫 and Y ≥ 8.
Then for |θ| ≤ 1/2, |φ(h+θ)| ≥ exp(−11.1·S(h) − 1). Hence ∫_{h−1/2}^{h+1/2}|φ| ≥ e^{−11.1 S(h) − 1}.

*Proof.* We have ‖(h+θ)/p‖ ≤ 1/8 + 1/(2Y) ≤ 1/4. The function −log cos y / y² increases on (0, π/2), and at
y = π/4 it equals 0.3466/0.6169 ≤ 0.562. So |cos πx| ≥ exp(−0.562π²‖x‖²) for ‖x‖ ≤ 1/4. Next,
‖(h+θ)/p‖² ≤ 2‖h/p‖² + 2/(4p²). Summing, the exponent is at most 0.562π²(2S(h) + N/(2Y²)) ≤ 11.1·S(h) + 1,
using N ≤ Y. ∎

Consequence: averaging over ν can never remove the need to control S on *each* bad integer frequency.
J₃ ≥ Σ_{bad h} e^{−11.1S(h)−1}. Measure-theoretic tools only help in counting the bad h.

**4.1 Truncated-support averages (the Egyptian-fraction link, task B(ii)).**
- For a nonzero k with p ∤ k_p for some p in its support, ‖Σ k_p/p‖ ≥ 1/∏_{p∈supp k} p ≥ (2Y)^{−|supp k|}.
  This is a true but weak "Egyptian-fraction" separation, and it is equidistributing only for frequencies of
  support s ≤ L/log 2Y.
- S(ν) itself has support-1 Fourier expansion. So moments of S − N/12 of order 2m match the independent model
  when (2Y·K_trunc)^{2m} ≤ T·(small), that is, m ≲ L/(2 log(2YK)).
- Markov then gives P_ν(S < N/24) ≲ (Cm/N)^m = T^{−(1−α)/4·(1+o(1))} for L = N^α. That is always ≥ T^{−1/2}.
- By Prop. 2, the bad integers that this leaves must still each satisfy e^{−cS(h)} ≤ T^{−1/2}, that is,
  N/L² ≳ L/2. The exponent 1/3 survives and only the constant changes.
- The Laplace transform E_ν e^{−λS}, or φ itself, needs *full-support* relations Σk_p/p ≈ 0 mod 1. Counting
  those near-relations, with k_p ranging over |k_p| ≤ 1/t, is the small-ball problem for the dual random sum
  Σ k_p/p at scale 1/T. That is the same LLT again, so it is circular.
- More generally, a sample of size T cannot be shown to avoid an event of probability ≪ 1/T without pointwise
  input.

**4.2 Large sieve.** Suppose the bad set B ⊂ [1, T] has ≥ half its mass in 2tp classes for typical p ≤ 2Y.
The large sieve gives Z²·(N/2)(1/(8t) − 1) ≤ (T + 4Y²)·Z, so |B| ≲ tT/N. That is a polynomial saving only,
while Prop. 3 needs exp(N^{1−2α}).

**Proposition 3 (conditional improvement).** Put L = log T ≤ Y/24 and define
B_T = {h ∈ ℤ ∩ [Y/2, T] : S(h) < (12/π²)L}. Assume

  (H_count)  #B_T ≤ exp(Y/(3400·L²·log Y)).

Then sup-free Step 5 gives ∫_{Y/2}^{T}|φ| ≤ T^{−2} + exp(−Y/(3300 L² log Y) + o(1)). This is ≤ Y^{−2}
whenever L² ≤ Y/(6600 log²Y). So Theorem A of `analytic_llt` holds down to
δ₀ = 2N·exp(−(Y/(6600 log²Y))^{1/2}) = exp(−c(N/log Y)^{1/2}), with the same 14/N error after the constant
bookkeeping of its Step 6.

*Proof.* For ν = h + θ with |θ| ≤ 1/2, we have ‖ν/p‖² ≥ ½‖h/p‖² − 1/(4p²). So S(ν) ≥ S(h)/2 − N/(16Y²).
- For h ∉ B_T: |φ(ν)| ≤ exp(−(π²/4)S(h) + o(1)) ≤ e^{−3L+o(1)}. Summing over ≤ T unit intervals gives
  T^{−2+o(1)}.
- For h ∈ B_T, use Lemma 2 of `analytic_llt` at ν: S(ν) ≥ Y/(4096L² log Y). So
  |φ| ≤ exp(−(π²/2)·Y/(4096 L² log Y)) ≤ exp(−Y/(830 L² log Y)). Multiplying by #B_T gives at most
  exp(−(1/830 − 1/3400)·Y/(L² log Y)) ≤ exp(−Y/(1100 L² log Y)), which is stronger than the stated
  1/3300. ∎

Status of (H_count): heuristically B_T = ∅ for L ≤ cN. It is *not* implied by any tool above. The larger
sieve gives it only when tL ≲ 1, where B_T is already empty, and the large sieve gives only tT/N. So
(H_count) is the precise averaged form of the barrier.

**4.3 Corollary for #307 if (H_count) held.** Corollary B of `analytic_llt` would hold with
δ₀ = exp(−c(N/log Y)^{1/2}). In log-depth that is still a factor ≈ Y^{1/2}(log Y)^{3/2} short of the exact
scale e^{−Y/4}. Under the §5 conjecture, δ₀ = e^{−c′N} would still sit above the atom floor 2^{−N} and far
above e^{−Y/4}. So §5 of `analytic_llt` is unchanged: #307 exactness is an integrality event, not a density
event.

## 5. Conjecture (the true scale)

**Conjecture (short-range Bohr bound).** There are absolute c, c′ > 0 such that for all large Y and all real
ν ∈ [Y/2, e^{cN}]: Σ_{Y<p≤2Y} ‖ν/p‖² ≥ c′N.

- Consequence: Theorem A holds with δ₀ = e^{−c″N}.
- Sharpness: Dirichlet gives h ≤ Q^N with S(h) ≤ N/Q². So the bound fails once log ν ≥ (N/2)·log(1/c′).
  The exponent N is optimal for any sup-norm method, and c ≤ ½·log(1/c′) is forced.
- Evidence: the random model gives #{h ≤ T : S(h) < c′N} ≈ T·(2πe·c′)^{N/2}. That tends to 0 for
  log T ≤ cN when c′ is small.
- Equivalent extremal form: no window of ≍ tY consecutive integers near e^L, with tL ≫ 1 and L ≤ cN, has
  half of 𝒫 among the prime factors of its product.

## 6. Numerics (sanity only)
`minS_probe.py 1000 1e7` (Y = 1000, N = 135) computes the exact min of S(h) over 500 ≤ h ≤ 10⁷. The result is
5.33, attained at h = 1374. That h is a low-frequency artifact (h/p ≈ 1 for p ≈ h). Beyond it, the
minimum stayed above it all the way to 10⁷. The random-model 1/T-quantile is 7.4–8.7 and the divisor floor is
~10⁻⁴. N is far too small to separate N^{1/3} from N. An LLL probe at N ≤ 18 was uninformative and was
deleted.

## Files
- `PROOF.md`: this file.
- `minS_probe.py`: run with `python3 minS_probe.py Y Tmax` (Python 3 with numpy).
