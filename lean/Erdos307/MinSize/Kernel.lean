import Erdos307.MinSize.Compute

/-!
# Theorem A: the kernel-checked numerical facts

All five facts are closed by `decide +kernel` (kernel evaluation with GMP-backed `Nat`
arithmetic). No `native_decide`, no axioms beyond the standard three.

* `k_mass11` : the 1411 smallest odd primes are those below 11784, and
  `T₁₄₁₁ + 1/15593 < 2` where `T₁₄₁₁ = ∑ 1/p` over them (exact integer comparison).
* `k_mass13` : the 1413 smallest odd primes are those below 11802, and `T₁₄₁₃ − 1/9479 < 2`.
* `k_cert` : every certificate row index `ℓ` is an odd prime `< 9480` (a forced prime);
  the list has no repeats.
* `k_free` : every odd prime `9479 < p < 15593` (a free variable) has even coefficient.
* `k_forced` : the forced primes (odd primes `< 9480`) have odd total coefficient.
-/

namespace Erdos307.MinSize

set_option maxRecDepth 100000

theorem k_mass11 : (opBelow 11784).length = 1411 ∧
    recipNum (opBelow 11784) * 15593 + (opBelow 11784).prod <
      2 * (opBelow 11784).prod * 15593 := by
  decide +kernel

theorem k_mass13 : (opBelow 11802).length = 1413 ∧
    recipNum (opBelow 11802) * 9479 < 2 * (opBelow 11802).prod * 9479 + (opBelow 11802).prod := by
  decide +kernel

theorem k_cert : cert.all (fun l => isOP l && l < 9480) = true ∧ cert.Nodup := by
  decide +kernel

theorem k_free : ((opBelow 15593).filter (fun p => 9479 < p)).all (fun p => coef p % 2 == 0) = true := by
  decide +kernel

theorem k_forced : ((opBelow 9480).map coef).sum % 2 = 1 := by
  decide +kernel

end Erdos307.MinSize
