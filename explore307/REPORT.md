# Exploration of structured prime sets and near-misses for #307 (2026-11-27)

Status: numerical exploration (not a claim); numbers are as computed by the code in this folder. Only a summary of
the run is kept.

- **Exact filter.** A(P) = M(Q) and A(Q) = M(P) exactly, so Q is determined by P (`det.py`, `determine_Q`). The
  engine reproduces Cambie's two element-1 examples and the signed 1/17 solution.
- **Part 1: structured sets** (244 prime sets, about 35 families, including Giuga, PPN, Sylvester and Carmichael
  type): no hit. Best defect 0.28. No family beats random on ω(A), squarefreeness or usable primes. One mechanism: a
  single residue class mod r puts r into A when r | k (irrelevant to the real condition).
- **Part 2: near-misses** (exhaustive pools m ≤ 20, 202 trials): matches the Poisson model of the heuristic constant
  (KS D = 0.044 against critical value 0.096). Larger primes are slightly worse than random (subset-sum clustering).
  No better-than-random structure. Not done: a model comparison of two particular near-misses (6.5e-9 at 144 and
  4.9e-10 at 60).
- **Part 3: loosenings.** Unsigned prime-only λ ≥ 1/2 is empty in range; hits only for λ ≲ 1/3. Three sets, prime
  powers, signs and one composite give no λ = 1 (composite hits reduce to 1/2 + 1/3 + 1/6). The only cheap λ = 1
  escape is an element of weight ≥ 1 (Cambie).
- **Conclusion.** The obstruction is mass first (σ_P + σ_Q ≥ 2 forces at least 59 primes), then the exact equality
  A = M_Q, B = M_P of two huge integers; it is not congruences.

Code and data: `lib.py`, `part1.py`, `part2*.py`, `det.py`, `part3*.py` and outputs in this folder.
