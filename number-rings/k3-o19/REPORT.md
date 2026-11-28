# Why no #307 solution is known over O_{−19} (2026-11-28)

Status: numerics EXACT where stated; the diagnosis is a heuristic expectation. Code and outputs are in this folder.

**Result.** No obstruction. The absence is a small-number effect. The windows searched contain about 1 expected
solution orbit for d = −19; an earlier estimate of about 15 was about 15 times too high. No −19 solution was
found.

## Proved
1. Frame rule: Δ = A0B0 − M0N0; closers p = −(M0B0 + uN0²)/Δ, q = −(A0N0 + uM0²)/Δ, one candidate pair per sign u.
2. **Blocking lemma:** if a base prime π ∈ P0 divides Δ then π | B0 and the numerator ≡ uN0² ≢ 0 (mod π), so the closer
   is not integral (same for Q0). Only bases with gcd(Δ, M0N0) = 1 can close. This removes 25–75% of the naive Σ 1/N(Δ).
3. Every integral closer is coprime to every base prime; its chance of being prime is boosted by Π N/(N − 1) over
   the base: (3/2)² per closer with a norm-3 prime in the base (d = −11), only 4/3 or 5/4 for d = −19.
4. No local obstruction at any modulus (take P = {π}, Q = {π′} with π′ ≡ π⁻¹; Hecke).
5. No archimedean or phase obstruction beyond the mass bound.

## Funnels at B = 170 (EC = expected hits with blocking and the coprimality boost)
d = −19: s = 2: 1406 bases, 15 integral, 0 prime pairs, EC .41; s = 3: 1.0e5, 6, 0, .25; s = 4: 4.1e6, 12, 0, .73;
s = 5: 1.2e8, 15, 0, .84. d = −11: s = 2: 9 integral, 4 prime pairs, EC .85; s = 3: 5, 0, 1.23; s = 4: 9, 0, 1.46;
s = 5: 42, 24, 1.72. d = −7 (s = 2–5): 29 integral, 12, EC 8.97. d = −2: 54, 10, EC 7.25.
Other −19 runs, all 0 hits: s = 6 at B = 170 (2.7e9 bases), s = 6, 7 at B = 120. Conjugation-symmetric family
(Q = conj P), B = 400, 4–12 primes: EC 6.7 for −19 with 0 hits; 13.7 for −11 with 2 orbits.
Integrality on unblocked bases matches 1/N(Δ) (−19, s = 5, B = 100: 13.6 expected, 15 observed).

## Where −19 and −11 diverge
Not at Δ (after blocking Σ 1/N(Δ) is the same, 21.5 vs 20.8 at s = 5). At the prime stage, caused by the missing
small primes: boost 1.25× for −19 against 1.9× (−11) and about 4× (−7, −2); and no tiny symmetric solutions
(mass forbids fewer than 5 primes). Same limits: EC 2.2 (−19) vs 5.3, 9.0, 7.3.

## Corrected expectation
Other fields: 6 orbits against EC 25.2 (the heuristic over-predicts about 4×, evenly). All −19 windows here: EC 4.6,
so about 1.1 orbits expected, 33% chance of none. A better-than-80% chance needs solutions of about 9–12 primes:
1e11–1e12 frame evaluations (a day or more single-threaded with this code; meet-in-the-middle would be the tool).
The heuristic sum diverges, so solutions over O_{−19} should exist; none is known.
Also found: one more d = −2 orbit, P = {θ, 3 + 4θ, −57 − 5θ}, Q = {1 − θ, −1 − θ, 1 − 3θ, 29 − 12θ} (θ = √−2).
Files: frame.c, frame2.c, sym.c, verify_hits.py, runf.sh, NOTES_derivation.txt, f_*.txt, sym_*.txt.
