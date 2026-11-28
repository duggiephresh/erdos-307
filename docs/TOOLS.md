# Tools built in this project

A registry of the methods and programs the agents built, what each has done and what it plausibly reaches. Sanitised
from the project's working registry (2026-11-28): process notes and private paths removed; locations point to public
repositories. None of these tools solves prime #307. Claim IDs refer to `CLAIMS.md`.

## 1. Residue-steered implicit descent (construction)
- **Does:** builds finite pairwise-coprime sets satisfying exact Egyptian/divisibility identities by steering one
  residue state. Terms are kept implicit (deviation lists); Lean `decide +kernel` certificates check the results.
- **Where:** [unit-fraction-solutions](https://github.com/duggiephresh/unit-fraction-solutions) (`lean/Erdos307/`,
  `search/`).
- **Solved:** coprime #307 (C1; PALOMAR-2026-11-26-000045); an odd Znám solution; an odd Giuga sequence; Giuga value 2;
  Brenton–Hill n₀ = 2; Borwein et al. Problems 7 and 8 (PALOMAR-2026-11-27-000035); coprime-to-6 Znám/Giuga.
- **Limits:** needs composite freedom. Fails when terms must be prime (C7, C8).
- **Builds on:** the remainder formalism of Brenton–Hill (1988), Brenton–Bruner (1994), Brenton–Joo (1995).

## 2. Two-zone prover with a Lean interval checker
- **Does:** an exact algebraic rewrite plus an analytic tail, with a fixed-point interval branch-and-bound proved sound
  in Lean and run in the kernel.
- **Where:** [aso-turan-lean](https://github.com/duggiephresh/aso-turan-lean) (`Solution.lean`).
- **Solved:** Xu–Das–Bera Conjecture 4.1 (PALOMAR-2026-11-28-000044). Its referee record is in
  `reviews/related-aso-turan/` (one of the three referees found a gap, later repaired).
- **Limits:** + − × ÷ √ only; compact domains.

## 3. Jacobi-reciprocity length argument
- **Does:** pairwise Jacobi symbols over odd coprime terms, plus the equation mod 8, give length congruences.
- **Where:** `lean/K1/` here; `lean/Erdos307/OddLength.lean` in unit-fraction-solutions;
  [palomar-odd-length](https://github.com/duggiephresh/palomar-odd-length).
- **Gives:** C37–C41. Generalises Hughes (PALOMAR-2026-11-26-000006) and Mavrotheris (2026) from primes to
  composites. It is one bit of information: it constrains residue counts and cannot give existence.

## 4. Near-miss local limit theorem and its sharpness analysis
- **Does:** a Gaussian LLT for random subset sums of 1/p down to δ₀ ≈ e^{−0.08 N^{1/3}}, the three-scales floor, and
  an analysis of why N^{1/3} is the limit of size-based arguments.
- **Where:** `analytic/` (C9–C13).
- **Might reach:** anticoncentration questions for Σ ε_p/p; Littlewood–Offord variants with prime weights.

## 5. Number-ring analysis of #307
- **Does:** the additive extension theorem over UFDs, polynomial rigidity, the mass bound m(d), a meet-in-the-middle
  exhaustive search over O_d, the blocking lemma and frame searches.
- **Where:** `number-rings/` (C15–C26).

## 6. Frame-1 counting (squarefree derivative)
- **Does:** counts n with n and n′ squarefree by peeling the largest prime (n′ is linear in it) and running Mirsky's
  sieve uniformly in the cofactor.
- **Where:** `derivative-density/` (C30–C36).
- **Why it matters for #307:** the first of the two conditions (n′ squarefree) is a positive-density event, so the
  difficulty sits entirely in the exact equation n″ = n.

## Wanted (what #307 would need)
- **An exact-coincidence detector:** a circle method or sieve for symmetric-polynomial equations in prime variables
  whose degree is about the number of variables.
- **Arithmetic-derivative dynamics:** an invariant classifying 2-cycles of n ↦ n′ (Ufnarovski–Åhlander's conjectures).
- **Frame-aware counting** that acts in the last T^{1/2} that k-wise independence cannot see (C12).
