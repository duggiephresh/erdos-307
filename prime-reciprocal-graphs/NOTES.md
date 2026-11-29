# Prime reciprocal graphs

Date 2026-11-29. Claim C78. Status: the inequality is LEAN (`lean/Erdos307/PrimeReciprocalGraph.lean`); the witnesses are EXACT
(`check_witnesses.py`, output `check_witnesses.out`). Nothing here decides #307.

## Definition

A **prime reciprocal graph** is a finite simple graph G whose vertices are distinct primes, with

  Σ_{pq ∈ E(G)} 1/(pq) = 1.

Equivalently, a set of distinct products pq of two distinct primes with reciprocal sum 1, read as a graph on the primes. Such sets
are known: A. W. Johnson's 48 semiprimes and Barbeau's 101-term set (Eureka 3, 1977) are examples (see `PRIOR_ART.md` and C29;
Johnson's set contains the triangle 11·17, 11·19, 17·19). Erdős #307 asks for a prime reciprocal graph that is a **complete
bipartite** graph P × Q: then the edge sum is (Σ_P 1/p)(Σ_Q 1/q). In the language below it is the case of biclique-partition
number 1.

## The inequality (Lean-checked)

**Theorem.** Let G be a simple graph on a finite set V with a proper χ-colouring, and f : V → [0, ∞). Put
E = Σ_{uv ∈ E(G)} f(u)f(v) and S = Σ_v f(v). Then 2χE ≤ (χ − 1)S². In particular, if E = 1 then S² ≥ 2χ/(χ − 1).

*Proof.* Every edge joins two colour classes, so 2E ≤ Σ_{c(u) ≠ c(v)} f(u)f(v) = S² − Σ_i F_i², where F_i is the f-mass of class
i; and χ Σ_i F_i² ≥ (Σ_i F_i)² = S² by Cauchy–Schwarz. □

Lean: `Erdos307.PrimeReciprocalGraph.chromatic_mass_le`, `turan_chromatic_mass`, `turan_chromatic_mass'`, and the corollary
`prime_reciprocal_sum_ge_two`: for a bipartite graph on a finite set U of primes with Σ_{pq ∈ E} 1/(pq) = 1, Σ_{p∈U} 1/p ≥ 2. Axioms:
`propext`, `Classical.choice`, `Quot.sound` only (see `LEAN_COVERAGE.md`).

This is a weighted form of Turán's theorem. The stronger statement with the clique number in place of χ is the Motzkin–Straus
theorem (Canad. J. Math. 17 (1965), 533–540); the colouring form proved here is elementary.

**Meaning for #307.** For a bipartite prime reciprocal graph the vertex mass is at least 2: the same mass barrier as for #307,
where Σ_{P∪Q} 1/p ≥ 2 follows from the AM–GM inequality (C3). For χ = 3 the bound is Σ 1/p ≥ √3 = 1.7320….

## Witnesses (exact)

`check_witnesses.py` re-checks each file from its vertex and edge lists alone: primality, distinct edges, the edge sum 1 in exact
rational arithmetic, a breadth-first 2-colouring or an explicit odd cycle, any listed colour classes, the vertex sum against the
bound above, and the rank over ℚ of the adjacency matrix.

| file | primes (max) | edges | colouring | Σ 1/p | biadjacency rank | complete bipartite subgraphs needed |
|---|---|---|---|---|---|---|
| `witnesses/chi3_22.json` | 22 (79) | 106 | χ = 3 exactly (proper 3-colouring; triangle 2, 3, 5) | 1.7692 ≥ √3 | – | – |
| `witnesses/bipartite_89.json` | 89 (461) | 1,807 | bipartite, sides 44 and 45 | 2.0842 | 44 | exactly 44 |
| `witnesses/bipartite_rank10_107.json` | 107 (991) | 608 | bipartite, sides 10 and 97 | 2.1086 | 10 | exactly 10 |
| `witnesses/bipartite_rank9_166.json` | 166 (5527) | 842 | bipartite, sides 9 and 157 | 2.1306 | 9 | exactly 9 |

The last column is the biclique-partition number: the edges of a bipartite graph with biadjacency matrix B cannot be split into
fewer than rank(B) complete bipartite subgraphs (each contributes a rank-one 0/1 block to B), and the stars at the vertices of the
smaller side give a partition of that size. For the last three witnesses the two numbers agree.

So bipartite prime reciprocal graphs exist, although bipartiteness forces the same vertex mass ≥ 2 as #307; #307 itself asks for
biclique-partition number 1. No lower bound on the biclique-partition number of a bipartite prime reciprocal graph is claimed here.

## What is new, and what is not

- Known: semiprime sets with reciprocal sum 1 (Johnson; Barbeau), and the weighted Turán / Motzkin–Straus inequality.
- New here, modestly: the Lean proof of the colouring form, and the explicit 3-chromatic and bipartite witnesses with their
  biclique-partition numbers. We did not search the literature for bipartite semiprime sets with reciprocal sum 1 beyond the sources
  in `PRIOR_ART.md`.
- Relation to tilings: by the orientation lemma C28, a semiprime set whose graph on its large primes contains an odd cycle tiles no
  rectangle of area 1. Bipartite witnesses are not excluded by that lemma; nothing is claimed here about tilings.

## All-odd semiprimes (C79)

Problem 76 of The Prime Puzzles & Problems Connection (posed by E. Vantieghem) asks for odd semiprimes whose
reciprocals sum to 1. Vantieghem gave solutions with distinct odd squarefree semiprimes: 2775 terms (14 Nov 2020),
2767 terms (18 Dec 2020) and 2587 terms (7 Jan 2021); his search used semiprimes with greatest prime factor 401–409.

In graph language these are prime reciprocal graphs on odd primes. Three witnesses (`witnesses/odd_*.json`, each a set of
distinct products p·q of two distinct odd primes with reciprocal sum exactly 1; checked by `check_odd.py`, output `check_odd.out`):

| file | terms | primes | largest prime |
|---|---|---|---|
| `odd_compact.json` | 827 | 117 | 827 |
| `odd_max283.json` | 1679 | 60 | 283 |
| `odd_rank10.json` | 1323 | 223 | 3083 |

So 827 terms suffice (against 2587 in the posted solutions), and a solution exists with every prime at most 283.

**Elementary floor.** If every prime is at most X, the sum is at most the sum over all pairs of odd primes ≤ X. For X = 251
(53 primes) that total is 0.99976781 < 1, so every all-odd solution uses a prime ≥ 257 (exact rational check in `check_odd.py`).
The minimal largest prime therefore lies in [257, 283]. Sharper lower bounds found by computer search are not claimed here.
