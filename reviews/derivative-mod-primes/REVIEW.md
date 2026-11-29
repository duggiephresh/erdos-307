# Review of Theorem 1 and Corollaries 1–2 (C76), 2026-11-28

Inputs: the OEIS entries (fetched 2026-11-28), the ElVec1o/erdos307 README and paper source, our own CLAIMS.md (C42) and `derivative-density/push/NOTES.md` §1, the arXiv API, StackExchange. Numerics: `numerics.py`, outputs `numerics_1e7.txt`, `numerics_1e8.txt` (this folder).

## Verdict summary

| Item | Verdict |
|---|---|
| Thm 1: S completely additive, f_j completely multiplicative on ℓ ∤ m | VERIFIED |
| Thm 1: Halász hypothesis (t = 0, t ≠ 0, uniformity in τ) | VERIFIED (the wording of the first draft was loose; the corrected argument is below) |
| Ramanujan-sum value of α_j | VERIFIED: α_j ∈ {0, −1/(ℓ−1)} |
| Selberg–Delange rates (ℓ = 2: exp(−c√log y); odd ℓ: (log y)^{−1−1/(ℓ−1)}) | VERIFIED (it is an upper bound, sharp when G_j(1) ≠ 0; the numerics fit it) |
| Cor 1 (2/9, 4/25, 1/8, 1/4) | VERIFIED |
| Cor 2: δ_ℓ(k) closed form, and density of ℓ ∣ n′ = 1/ℓ | VERIFIED |
| Numerics to 10^8 (plus OEIS partial sums to 10^10) | VERIFIED: consistent, with the predicted rate |

No FALSE items. There is one framing error. A360109 and A353557 carry **no** conjecture on OEIS. A353557's mean of 1/4 is classical.

## 1. Novelty

Exact OEIS text, fetched 2026-11-28:

- **A369658** (3∤n, 3∣n′): "Conjecture: the asymptotic mean of this sequence is (2/3)*(1/3) = 2/9. Compare to the comment at A369653, but consider also the four lowermost rows of the table given at A369252 …". The entry also gives partial sums to 10^10 (2199637607). Nothing in it proves the conjecture. **Open conjecture.**
- **A369968** (5∤n, 5∣n′): "Conjecture: the asymptotic mean of this sequence is (4/5)*(1/5) = 4/25 = 0.16. Compare to A369967 and the conjecture at A369658." No proof. **Open conjecture.**
- **A369967** (5∣n′): "Question: Is the asymptotic mean of this sequence 1/5? See also conjecture in A369968." No answer. **Open question.**
- **A360109** (4∤n, 4∣n′): **no conjecture, question or mean comment at all.** Calling 1/8 a conjectured mean of Karttunen's would be inaccurate for this entry.
- **A353557** (odd n with Ω(n) even): **no conjecture.** It equals [2∤n, 2∣n′], because for odd n, n′ ≡ Ω(n) (mod 2). Its mean of 1/4 says that λ(n) averages to 0 over odd n, a standard consequence of the PNT (Landau). **KNOWN.**
- **A359430** (3∣n′): no conjecture or question. The mean 1/3 is a new statement but not an open OEIS problem.
- Related entries that were also checked and are now settled by Cor 2: A358680 (2∣n′, 1/2), A353494 (4∣n′, 3/8), A370118 (9∣n′, 1/9). None has a conjecture. A369643 asks a separate question about whether the mean of n′/gcd(n,n′) ≡ 0 (mod 3) exists; the theorem here does not cover it.

Prior art in Bonfioli (ElVec1o/erdos307):
- The README mentions Halász only as an un-formalized input to `lem:charcancelunif` and `prop:condrate`. It has no statement about n′ mod primes.
- The paper's Lemma `charcancel` (tex l.~7066–7150) runs **the same machinery**: squarefree m coprime to r, h_t(p) = χ(p)e_r(t·p̄), a character expansion of g_t on (ℤ/r)^×, a principal coefficient of size < 1, and the zero-free region for the non-principal terms. But it applies this to a Jacobi-symbol twist (m′ − 2m | r), not to plain equidistribution.
- `prop:survivors` (l.~7037–7055) explicitly marks "Equidistribution of S_ℓ over ℤ/ℓ" as **[heuristic … not established here]**.
- So Bonfioli has the technique but neither proves nor states Theorem 1.

Our own public notes (duggiephresh/erdos-307, public):
- **C42** / NOTES §1 step 4 proves, via Halász at a fixed modulus, that (Σ_{p|k} p̄ mod ℓ²)_{ℓ≤L} is jointly equidistributed **for squarefree k** coprime to R, including the exceptional λ = −1 character at ℓ = 2 (handled by the PNT).
- Taking k = 1 and the squarefree n, that is Theorem 1. With the decomposition n = d·k of step 3, it gives the squarefree-restricted densities.
- It does not cover non-squarefree n (multiplicities e ≥ 2, and the a = ℓb terms of Cor 2), and it does not give the means over all n that Karttunen asks about.
- So our earlier work is **partial prior art (method plus the squarefree case)**.

Literature search:
- The arXiv API ("arithmetic derivative[s]" in abstract, title and all fields) returned 12 papers: Pasten's abc derivatives, Leibniz-additive functions, Giuga, Dirichlet series, and others. None is on n′ mod ℓ or densities of divisibility.
- StackExchange (MO + MSE, five queries) returned nothing relevant.
- MathSciNet and zbMATH were not reached.

Per-sequence novelty verdicts:

| Sequence | OEIS status | Prior proof found? | Verdict |
|---|---|---|---|
| A369658 (2/9) | explicit conjecture | no; squarefree analogue in our C42; method in Bonfioli | **NOT FOUND** (method PARTLY KNOWN) |
| A369968 (4/25) | explicit conjecture | no | **NOT FOUND** (method PARTLY KNOWN) |
| A369967 (1/5) | explicit question | no | **NOT FOUND** |
| A360109 (1/8) | no conjecture | not needed | NOT FOUND, but there was no open problem |
| A353557 (1/4) | no conjecture | classical (PNT for λ on odd n) | **KNOWN** |
| A359430 (1/3) | no conjecture | no | NOT FOUND, but there was no open problem |
| δ_ℓ(k) closed form | — | no | **NOT FOUND** |

## 2. Proof

**Thm 1, additivity.**
- S(m) = m′/m = Σ e_p/p ∈ ℚ, and (ab)′/(ab) = a′/a + b′/b for all a, b ≥ 1, so S is completely additive on ℚ-values with no squarefree hypothesis.
- For ℓ ∤ m the denominator is prime to ℓ, so S(m) mod ℓ^k is well defined in ℤ_(ℓ)/ℓ^k. It is still completely additive, and the multiplicity e enters correctly as e·p̄.
- Hence f_j(m) = 1_{ℓ∤m}·e(jS(m)/ℓ^k) is completely multiplicative, with f_j(p) = g_j(p mod ℓ^k) where g_j(a) = e(j·ā/ℓ^k), and f_j(ℓ) = 0. **VERIFIED.**

**Thm 1, Halász.**
- Expand g_j = Σ_χ b_χ χ on (ℤ/ℓ^k)^×. Then b_{χ0} = α_j = c_{ℓ^k}(j)/φ(ℓ^k), using ā ↦ a, a bijection.
- With ℓ^i ∥ j and 0 ≤ i < k: c = 0 if i < k−1 and c = −ℓ^{k−1} if i = k−1. So **α_j ∈ {0, −1/(ℓ−1)}**, never positive. At ℓ = 2, α = −1 occurs exactly when 2^{k−1} ∥ j, and there f_j = λ·1_odd.
- Distance to χ₁(p)p^{iτ}, for |τ| ≤ log x:
  - The non-principal χ contribute O_{ℓ^k}(log log(|τ|+3)) by the classical zero-free region (this needs L(1+iτ,χ) ≠ 0).
  - The principal part contributes −Re(α_j·Σ p^{−1−iτ}).
  - Since α_j ≤ 0 is real and Re Σ_{p≤x} p^{−1−iτ} ≥ −O(log log log x), the distance is ≥ log log x − O(log log log x), uniformly in τ.
- The first-draft wording "uniform gap at t = 0; for t ≠ 0, L(1+it,χ) ≠ 0" is loose phrasing of this. The gap comes from |α_j| < 1, or from α_j real and negative when ℓ = 2, uniformly in τ by the trivial bound. Non-vanishing is what controls the non-principal characters at every τ.
- Uniformity in k is not claimed and not needed. **VERIFIED.**
- Note: at a fixed modulus, Selberg–Delange already implies the Halász step, which is therefore redundant.

**Rates.**
- F_j(s) = Σ f_j(m)m^{−s} = ζ(s)^{α_j}G_j(s), with G_j holomorphic and zero-free in the classical region at a fixed modulus.
- Selberg–Delange gives Σ_{m≤y} f_j(m) = y(log y)^{α_j−1}(G_j(1)/Γ(α_j) + O(1/log y)).
  - α_j = 0, or −1 at ℓ = 2: 1/Γ = 0, so the sum is O(y·exp(−c√log y)).
  - α_j = −1/(ℓ−1): the error is ≍ y(log y)^{−1−1/(ℓ−1)} = y(log y)^{−ℓ/(ℓ−1)}.
- Sign and exponent: α − 1 = −1/(ℓ−1) − 1, matching the statement. The relative error decays faster than 1/log y. **VERIFIED.**
- Empirical check for ℓ = 3: (mean − 2/9)·(log N)^{3/2} = −0.314, −0.288, −0.270, −0.263, −0.257, −0.253, −0.250 for N = 10^4 … 10^10 (OEIS partial sums). This is flat, while ·log N drifts from −0.103 to −0.052.
- Empirical check for ℓ = 5: (mean − 4/25)·(log N)^{5/4} = −0.210 (10^7) and −0.207 (10^8).

**Cor 1.**
- For ℓ ∤ n, n′ = n·S(n), so ℓ ∣ n′ ⇔ S(n) ≡ 0 (mod ℓ). The densities are (1−1/ℓ)/ℓ, giving 2/9, 4/25 and 1/4 (ℓ = 2).
- 4 ∤ n splits into two cases:
  - n odd: 4 ∣ n′ ⇔ S ≡ 0 (mod 4), density ½·¼.
  - n = 2m with m odd: n′ = m(1 + 2S(m)) is odd, density 0.
- Total 1/8. **VERIFIED.**

**Cor 2.**
- Write n = ℓ^a m with ℓ ∤ m. Then (ℓ^a m)′ = aℓ^{a−1}m + ℓ^a m′ = ℓ^{a−1}m(a + ℓS(m)).
  - a = 0: v = v(S(m)).
  - ℓ ∤ a: v = a − 1.
  - a = ℓb: n′ = ℓ^a m(b + S(m)) (correct), so **v = a + v(b + S(m))** (correct). b + S(m) is equidistributed at every level ℓ^j by Thm 1, since it is a shift.
- With P(v_ℓ(n) = a) = (1−1/ℓ)ℓ^{−a} and conditional uniformity from Thm 1 applied to m ≤ y/ℓ^a, the contributions to v = k are:
  - a = 0: (ℓ−1)²/ℓ^{k+2}.
  - a = k+1, when ℓ ∤ (k+1): (ℓ−1)/ℓ^{k+2}.
  - each a = ℓb ≤ k: (ℓ−1)²/ℓ^{k+2}, and there are ⌊k/ℓ⌋ such a.
- Only a ≤ k+1 can give v = k, so finitely many levels are needed and no tail argument is required. The sum is the stated formula. The total over k is 1 (checked exactly), and δ_ℓ(0) = (ℓ−1)/ℓ, so the density of ℓ ∣ n′ is 1/ℓ. **VERIFIED.**

## 3. Numerics (independent sieve; n′ checked against sympy on 2000+ random n)

At N = 10^8:

| Mean | Empirical | Predicted |
|---|---|---|
| A369658 | 0.218968 | 0.222222 |
| A369968 | 0.154577 | 0.16 |
| A360109 | 0.124972 | 0.125 |
| A353557 | 0.249943 | 0.25 |
| A359430 | 0.330079 | 1/3 |
| A369967 | 0.194577 | 0.2 |
| 4 ∣ n′ | 0.374972 | 3/8 |
| 9 ∣ n′ | 0.110029 | 1/9 |

- The A369658 values at 10^6, 10^7 and 10^8 reproduce Karttunen's OEIS partial sums exactly (216973, 2181521, 21896827).
- δ_ℓ(k) for k = 0…8, empirical/predicted ratio:
  - ℓ = 2: within 0.9995–1.0008.
  - ℓ = 3: within 0.985–1.006.
  - ℓ = 5: within 0.97–1.007 for k ≤ 6, where counts are large.
- Every deviation shrinks between 10^7 and 10^8 at the predicted (log N)^{−ℓ/(ℓ−1)} order. The odd-ℓ deficits are ~1–3%, consistent with the slow rate.
- Direct Thm-1 test: the maximum relative deviation of S mod ℓ^k from uniform at 10^8 is 0.0146 (ℓ=3, k=1,2), 0.034 (5,1) and 0.0004 (2,3), against (log N)^{−ℓ/(ℓ−1)} = 0.0126, 0.026 and 0.0029.

## Which are complete solves of open OEIS conjectures

- **A369658 (2/9): complete solve.**
- **A369968 (4/25): complete solve.**
- **A369967 (1/5, posed as a question): complete answer.**
- A360109 and A359430: the means are proved, but OEIS posed no conjecture for them.
- A353557: classical. Do not present it as a new solve.
- The write-up must not call 1/8 (A360109) or 1/4 (A353557) a conjectured mean of Karttunen's.

Caveats:
- The proofs are routine applications of Halász and Selberg–Delange at a fixed modulus. An expert would call them standard. The squarefree level-ℓ² case is already in our public C42, and Bonfioli uses the same mechanism.
- MathSciNet and zbMATH were not searched, so a prior proof in the printed literature cannot be fully excluded.
