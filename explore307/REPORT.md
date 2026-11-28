# #307 exploration (2026-11-27), summary saved by main session (the agent's full text is in the session transcript)

> Summary saved by the main session of an agent run; the agent's full text is not included. Treat numbers as reported.
> Paths refer to the working project.

- Exact filter: A(P) = M(Q) and A(Q) = M(P) exactly, so Q is determined by P (det.py determine_Q). Already in our notes (IDEAS.md §9 frame equations); the engine reproduces Cambie's two element-1 examples and the signed 1/17 solution.
- Part 1 (244 structured prime sets: ~35 families, Giuga/PPN/Sylvester/Carmichael): no hit. Best defect 0.28. No family beats random on omega(A), squarefreeness or usable primes. One mechanism: a single residue class mod r puts r into A when r|k (irrelevant to the real condition).
- Part 2 (near-misses, exhaustive pools m≤20, 202 trials): matches the Poisson/V3 model (KS D=0.044 vs crit 0.096). Larger primes are slightly WORSE than random (subset-sum clustering). No better-than-random structure. NOT done: model comparison of D1 (6.5e-9 @144) and G3 (4.9e-10 @60).
- Part 3 (loosenings): unsigned prime-only λ≥1/2 empty in range; hits only for λ≲1/3. Three sets, prime powers, signs and one composite give no λ=1 (composite hits reduce to 1/2+1/3+1/6). The only cheap λ=1 escape is an element of weight ≥1 (Cambie). Verdict: the obstruction is MASS first (σ_P+σ_Q≥2 forces ≥59 primes), then the exact equality A=M_Q, B=M_P of two huge integers; not congruences.
Code/data: lib.py, part1.py, part2*.py, det.py, part3*.py and outputs in this folder.
