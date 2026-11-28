# Brief 3 verdict: the prime wall on #307 (Fable2, 2026-11-27)

> Included because `BRIEF7_shape_sieve.md` cites it. Working notes; not refereed. Paths refer to the working project.

**KILLED on all three ways. No solve, and no new citable conditional or barrier result: each of the three is
either dead or already written, with proof, in Bonfioli's paper (`refs/bonfioli/paper_erdos307.tex`, "PB").**
State digest with file:line references: `DIGEST_state.md` (Sonnet agent).

I derived the following independently before reading PB, then found every item there. That is corroboration, not
novelty.

## Way 1, global nonexistence: KILLED (heuristically false)
- A solution is a base (P0, Q0) plus two primes p, q fixed by a 2×2 linear system with determinant
  Δ = M0·N0·(1 − σ(P0)σ(Q0)) (PB Frame Rule l.2730). One candidate per base, integral with chance about 1/Δ.
- Summing over bases: the expected number of solutions with third-largest prime ≤ Y is about 2G·log Y, where G is the
  density at 0 of 1 − σ(P0)σ(Q0) under the weight 1/(M0·N0). The primality cost 1/(log p·log q) is absorbed by the
  integral over Δ; the growth comes from Σ (log L)/L over the largest base prime L. So the count DIVERGES, with a
  constant of order 10^-88 because the mass must exceed 2 (59 small primes forced). PB l.2186 has the same
  c·log X; PB l.2199–2207 explains why the constant is not pinned down.
- Consequence: a nonexistence proof would contradict the only available heuristic, and Antigravity's lifting no-go
  is what that heuristic predicts (no local obstruction can exist if solutions exist). #307 is in the class of
  divergent-but-sparse coincidence problems (Wieferich, Wall–Sun–Sun, odd Giuga): neither direction is in reach.
- Conditional NO exists already: Ufnarovski–Åhlander's conjecture (all cycles of the arithmetic derivative have
  period 1) implies NO (PB cor. l.334). It is not a plausible hypothesis given the divergent count.

## Way 2, existence by construction or conditional on Hypothesis H: KILLED (proved impossible)
- Compactness: along any infinite family with a fixed number of members, split constant members from those tending
  to infinity; the limit gives A_P·A_Q = 1 on the constants and the remainder is strictly positive. So there is no
  infinite family of fixed shape, polynomial or exponential. This is PB prop:nopoly and prop:nofamily (l.2980),
  and prop:levelfinite (l.539: finitely many solutions per level).
- Hence Bunyakovsky, Dickson, Schinzel's Hypothesis H and Bateman–Horn cannot yield existence: they need a family, and
  a family needs a solution already. PB states its own conditional (H) for a non-polynomial candidate family and
  notes no named conjecture implies it (l.2972–2978).
- Search is hopeless by the count above (10^-88 below any reachable height; first solution near exp(10^88)).
- Analytic existence (Croot–Bloom circle method, Tang's #306) needs smooth denominators or a full-rank
  configuration; #307 is rank one with prime denominators (already killed: SPRINT F3-306).

## Way 3, a barrier theorem: ALREADY DONE by PB
prop:levelbarrier (l.512), prop:levelfinite, prop:nofamily, prop:nearmiss (l.5057), the function-field remark
(l.3708: the obstruction lives at the archimedean place). Nothing I can add is stronger.

## The Problem 9 density ρ_crit ≈ 0.457
Not a new handle. For a prime-only descent the eligible density at scale n is at most 1/ln n, below 0.457 for
every n > 9, so the walk is subcritical everywhere; SPRINT R4-C already records this (about 7e-5 expected at
the seed). It restates the wall; it does not move it.

## The one thing left that is new, and why I do not recommend it
G can be computed deterministically (2-D convolution of the weight over (σ(P0), σ(Q0)), no Monte Carlo, no
stratification), which would replace PB's "unstable" estimate by a number. It refines a heuristic constant in
someone else's paper. It is not a solve and not a theorem, so it is below Doug's bar.
