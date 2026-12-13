import CloseCert.Tactic
-- Claims: C98 (see CLAIMS.md and LEAN_COVERAGE.md)

/-!
# A prime solution at ratio 1/2

`half_solution`: P = {2, 5, 13, 37691, 627920955477149} and
Q = {3, 7, 11, 23, 43, 103, 101585879582567} are disjoint sets of primes with
(Σ_{p∈P} 1/p)(Σ_{q∈Q} 1/q) = 1/2 (`ratio-1-2/HALF-NOTE.md` §1).

The identity is checked by the kernel (`decide +kernel`, no native code) through
`CloseCert.isSolution_of_check`; every element is proved prime by PrimeCert's `prime_cert`
(Pocklington / cube-root Pocklington certificates, small primes by sieve).
-/

namespace CloseCert

theorem half_solution :
    IsSolution 1 2 {2, 5, 13, 37691, 627920955477149}
      {3, 7, 11, 23, 43, 103, 101585879582567} := by
  certify_solution
    [small {2; 3; 5; 7; 13}, pock3 (3769, 7, 1, 7, 2 ^ 3 * 3), pock3 (37691, 6, 1, 0, 2 * 5 * 3769), pock3 (5023, 3, 1, 0, 2 * 3 ^ 4), pock3 (30139, 2, 1, 0, 2 * 3 * 5023), pock3 (3375569, 3, 1, 0, 2 ^ 4 * 7 * 30139), pock3 (627920955477149, 2, 1, 3, 2 ^ 2 * 3375569)]
    [small {3; 5; 7; 11; 19; 23; 43; 73; 103}, pock3 (695793695771, 2, 1, 3, 2 * 5 * 19 * 73), pock3 (101585879582567, 5, 1, 0, 2 * 73 * 695793695771)]

end CloseCert
