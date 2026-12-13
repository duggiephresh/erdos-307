/-
`certify_solution [ladderP] [ladderQ]` : closes a goal `IsSolution a b P Q` (P, Q Finset literals).
* the arithmetic `check a b P Q = true` is evaluated by the kernel (`decide +kernel`, no native code);
* primality of each element of P and of Q is proved by PrimeCert's `prime_cert` ladder
  (Pocklington / cube-root Pocklington certificates, kernel-checked; small primes ≤ 3000 by sieve).
-/
import CloseCert.Basic
import PrimeCert

namespace CloseCert


syntax (name := certifySolution) "certify_solution " "[" sepBy1(step_group, ", ") "]" " [" sepBy1(step_group, ", ") "]" : tactic

macro_rules
  | `(tactic| certify_solution [$p,*] [$q,*]) =>
    `(tactic| (refine CloseCert.isSolution_of_check (by decide +kernel) ?_ ?_
               · simp only [Finset.mem_insert, Finset.mem_singleton, forall_eq_or_imp, forall_eq]
                 prime_cert [$p,*]
               · simp only [Finset.mem_insert, Finset.mem_singleton, forall_eq_or_imp, forall_eq]
                 prime_cert [$q,*]))

end CloseCert
