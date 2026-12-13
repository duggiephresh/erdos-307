# Toolkit for searching Erdős #307

Small, self-testing programs for anyone who wants to search for, or rule out, finite sets P, Q of primes with
(Σ_P 1/p)(Σ_Q 1/q) = 1. Python 3.8+ standard library (gmpy2 used if installed); PARI/GP for `q2_floor.gp`. The
mathematics is in `../anatomy/NOTE-4.md`; the status of every statement is in `../CLAIMS.md`.

| File | What it does | Self-test |
|---|---|---|
| `arith307.py` | shared arithmetic: M, A, N, B, T, T′, D of a split; primality (proved below 3.3·10²⁴, BPSW above, flagged) | `python3 -I arith307.py` |
| `closing.py` | one-step closing of a parent (P, Q) at ratio 1 (forced closers) or a/b (all divisors of abT²) | `python3 -I closing.py --selftest` |
| `gate.py` | square gate of an unsplit support; split and shift j; ratio gate; recovery of the split from (support, D) | `python3 -I gate.py --selftest` |
| `filters.py` | cheap necessary conditions on a support or a split, cheapest first | `python3 -I filters.py --selftest` |
| `minimal59.py` | all 49,961 supports of 59 primes with Σ 1/p ≥ 2, and the gates on each | `python3 -I minimal59.py --selftest` |
| `q2_floor.gp` | the prime-reciprocal crossing behind the \|Q\| = 2 floor | `gp -q q2_floor.gp` |

Recorded runs: `selftest.out` (all self-tests), `minimal59.out`, `q2_floor.out`.

## Where not to look

A prime solution (P, Q) must satisfy all of the following (row of `CLAIMS.md` in brackets):

- **Mass:** Σ_{P∪Q} 1/p > 2, so \|P ∪ Q\| ≥ 59 by AM–GM; in fact \|P ∪ Q\| ≥ 60 (C3, Bonfioli, Lean).
- **No 2:** if 2 ∉ P ∪ Q then \|P ∪ Q\| ≥ 1414 (C56). **Largest prime** ≥ 577 (C57).
- **Parity:** if 2 ∈ P then \|Q\| is even (C82); if 2 ∉ P ∪ Q then \|P\| and \|Q\| are odd (C40).
- **Small Q side, 2 ∈ P:** \|Q\| = 2 needs \|P ∪ Q\| ≥ 114,916,200 (C115). \|Q\| = 4 needs \|P ∪ Q\| ≥ 145 and
  max Q > 10³⁶⁰, and Q starts 3, 5, 7 while \|P\| ≤ 207 (C116; computer-assisted, unrefereed, and resting on an earlier
  floor of 144).
- **59 primes:** none of the 49,961 candidate supports passes the gates (C117).
- **Chains of gates:** two non-degenerate gate supports never differ by one prime p ≡ 1 (mod 4), nor by p = 2, 563, 683,
  743, 827, 1607 (C109, C110); so towers built by adding one prime at a time to a gate support are very constrained.

## How to test a candidate

1. **Support only (no split).** `filters.check_support(S)` runs mass, size, the mod-8 gate (T′ ≡ 5 mod 8 if 2 ∈ S, else
   ≡ 2 mod 8), the count #{p ≡ 1 mod 4} ≡ 2 (mod 4) when 2 ∈ S, the Legendre gate ((T/p)/p) = 1 for odd p ∈ S, and
   finally the square gate (one isqrt each for T′ ± 2T). The square gate decides all 2^{\|S\|−1} splits at once:
   `gate.gate(S)` returns the only possible split and its shift j; the support is a solution iff j = 0.
2. **A split (P, Q).** `filters.check_split(P, Q)` adds parity, the small-side floors and the Q-side test (P must be
   the prime set of M = N′ and then M′ = N). For a parent one step away, `closing.forced_closers(P, Q)` computes the
   only possible closing primes p = (N² + MB)/D, q = (M² + AN)/D.
3. **A gap.** If you have a support and a gap D, `gate.recover(S, D)` returns the split that has that gap (AN and BM
   are the roots of z² − T′z + T(T − D)).
4. **Primality.** Anything above 3.3·10²⁴ is reported as a BPSW probable prime. Prove it (PARI/GP `isprime`, ECPP)
   before announcing anything.

## Known solutions at other ratios

The same problem with right-hand side r ≠ 1 has prime solutions: `../ratio-1-2/solutions.csv` lists 101 of them at
68 ratios (columns n, r, P, Q), including the 12-prime solution at r = 1/2 (C98, Lean). They are useful test data:
`closing.ratio_closers(P, Q, a, b)` recovers 100 of the 101 from the parent obtained by deleting the largest prime of each
side (the other exceeds the default cap of 2·10⁶ divisors of abT²),
and `gate.ratio_gate(S, a, b)` holds on all 101. They say nothing about r = 1.
