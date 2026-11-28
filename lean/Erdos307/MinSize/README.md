# Erdos307.MinSize: all-odd minimum size

`lake build Erdos307.MinSize` builds this module with no `sorry`, no `native_decide` and no added axioms.
`#print axioms Erdos307.MinSize.allOdd_card_ge_1414` gives `[propext, Classical.choice, Quot.sound]`.
This is the Lean part of claim C56 in `CLAIMS.md`.

## Statement (`Main.lean`)

```lean
theorem allOdd_card_ge_1414 (P Q : Finset ℕ) (hP : ∀ p ∈ P, p.Prime) (hQ : ∀ q ∈ Q, q.Prime)
    (h2 : 2 ∉ P ∪ Q) (h : (∑ p ∈ P, (p : ℚ)⁻¹) * (∑ q ∈ Q, (q : ℚ)⁻¹) = 1) :
    1414 ≤ (P ∪ Q).card
```

Disjointness of P and Q is not a hypothesis. It is derived from the equation (`Erdos307.prime_solution`).

## Proof outline

Write U = P ∪ Q and N = ∏U.

- **Mass.** ∑_U 1/u = σ_P + σ_Q ≥ 2 (AM-GM, since σ_P σ_Q = 1). If |U| ≤ 1411, then ∑_U 1/u ≤ T₁₄₁₁ < 2,
  where T_k is the sum of the reciprocals of the k smallest odd primes.
- **Parity.** |P| and |Q| are odd, so |U| is even and 1413 is excluded.
- **Pool.** At level 1412, if some u ≥ 15593 then ∑_U ≤ T₁₄₁₁ + 1/15593 < 2, so U lies below 15593.
- **Forced primes.** Let p be an odd prime ≤ 9479 and suppose p ∉ U. By `sum_le_prefSum` with s = (odd prime ∧ ≠ p) and
  B = 11802, ∑_U ≤ T₁₄₁₃ − 1/p ≤ T₁₄₁₃ − 1/9479 < 2, a contradiction. So every odd prime ≤ 9479 is in U.
  This needs one monotone check, at p = 9479, instead of 1174 separate checks.
- **Legendre condition.** From the forcing identities A P = M Q and A Q = M P one gets
  ∑_{u∈U} N/u = (∏P)² + (∏Q)², hence (N/ℓ | ℓ) = 1 for every ℓ ∈ U. In Euler-criterion form this is
  `(N/ℓ)^((ℓ-1)/2) ≡ 1 (mod ℓ)`.
- **GF(2) system.** The Legendre conditions form one linear system over GF(2) in the indicator vector of U.
  A 326-row certificate (`Compute.lean`, `cert`) shows it inconsistent. A double count over the free primes 9479 < p < 15593
  (all with even coefficient) and the forced primes (odd coefficient sum) gives the contradiction at level 1412.

Levels ≤ 1411 fall to mass, 1412 to the certificate, 1413 to parity.

## Files

| File | Content |
|---|---|
| `Compute.lean` | Computable data: `isOP` (trial division by odd d ≤ 125), `opBelow B` (the odd primes below B), `recipNum`, `cert` (the 326 rows of `min-size/allodd_cert_1412.json`, verbatim), `nr p ℓ := p^(ℓ/2) % ℓ == ℓ-1`, `coef`. |
| `Basic.lean` | `isOP_iff` (exactly the odd primes below 127²); `sum_inv_eq_recipNum` (∑1/q = recipNum/prod, exactly); `sum_le_prefSum`, the generic mass reduction: if every element of U below B satisfies s, then ∑_U 1/u is at most the sum of reciprocals of the \|U\| smallest n < B with s n. |
| `Algebra.lean` | Built on `Erdos307.forcing`: `odd_card_of_rigid` (parity), `frame_identity` (∑_{u∈U} N/u = (∏P)² + (∏Q)²), `legendre_rigid` (`legendreSym ℓ (N/ℓ) = 1`), `even_nr_card` (the same in Euler-criterion form, as used by the certificate). |
| `Kernel.lean` | Five `decide +kernel` facts: `k_mass11` (the 1411 smallest odd primes are those < 11784, and T₁₄₁₁ + 1/15593 < 2); `k_mass13` (the 1413 smallest are those < 11802, and T₁₄₁₃ − 1/9479 < 2); `k_cert` (cert rows are odd primes < 9480 with no repeats); `k_free` (every free prime 9479 < p < 15593 has even coefficient); `k_forced` (the sum of the coefficients over the forced primes is odd). |
| `Main.lean` | `not_level_1412` (pool, forced primes, then the GF(2) sum by double counting) and the assembly. |

Legendre symbols are computed by Euler's criterion with kernel `Nat.pow` (GMP), reduced mod ℓ, so no verified
modular exponentiation is needed. The bridge to `ZMod ℓ` is `pow_half_eq`.

## Build time

Measured with `nice` (Lean `v4.36.0`, Mathlib cache present, Mathlib not rebuilt).

| Module | Time |
|---|---|
| `Kernel.lean` | about 90 to 130 s. The certificate checks dominate (`k_forced` about 98 s and `k_free` about 48 s of kernel time, overlapping). |
| `Compute.lean` | about 23 s |
| `Basic.lean`, `Algebra.lean`, `Main.lean` | about 5 s each when the Mathlib import is warm |

A build of the whole module takes about 2 to 4 minutes (2 min 8 s wall for `lake build Erdos307.MinSize` including Forcing).

## Not formalised

- The bound ∏P, ∏Q > 10^2523.9 (the size bound in C56). It is REFEREED in `CLAIMS.md`, not checked in Lean.
- Theorem B (C57), max(P ∪ Q) ≥ 503, by exhaustive search over subsets of the primes ≤ 500.
- The generation of the certificate itself (`min-size/allodd_level.py`); only its checking is in Lean.
