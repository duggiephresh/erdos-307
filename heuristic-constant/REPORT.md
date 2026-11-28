# V3: the heuristic constant for Erdős #307 with primes, computed deterministically (2026-11-28)

> **Note added for publication (2026-11-28).** Heuristic, in a stated model. Not re-run by a second agent. Where
> this report compares with Bonfioli's calibration, read it only as: our computed constant differs from his published
> calibration, and we are checking this with him. Paths in this report refer to the working project.
Saved by Fable2 from the agent's hand-back. NOT re-run by Fable2.

VERDICT: ADVANCE (small, heuristic). log10 f(1) = −88.4176 ± 0.0001 (numerical error only), by two independent
methods agreeing to 3e-5, with an exact brute-force toy check. This is a [HEURISTIC] constant in a stated model,
not a theorem; both directions of #307 stay open.

## Model
- ν: normalized product measure; each prime goes to P, to Q, or to neither with weights w : w : 1.
  "set" model w = 1/p (the 1/(M0·N0) weight of sprint/fable2-wall/VERDICT.md; same as Gemini G2's 2/(p+2)).
  "B" model w = 1/(p−1) (Bonfioli prop:f1).
- f(1) = density of r = s·s' at 1 under ν; all primes included (exactly to 1e7, analytic remainder).
- Count: ordered pairs (P, Q), the two LARGEST primes are the closers (no over-count), L = largest base prime ≤ Y.
- E(Y) = Σ_{L≤Y} (2/L) Σ_{bases<L} (1/(M0N0))·[W_opp + W_sameP + W_sameQ], W_opp = 1/(ε·ln p·ln q) with
  p = (s'+R)/ε, q = (s+1/R)/ε, R = N0/M0 (Frame Rule, Jacobian Δ = M0N0ε, needs min(p,q) > L); same-side frames
  via the quadratic x² − Rεx + s'R.
- Asymptotics: E(Y) ≈ 2κ·f·C_Z·ln Y (ordered), C_Z = e^{2γ}·Π(1+2/p)(1−1/p)² = 0.909626,
  κ = E[F(A−B)] with A, B iid of density e^{−γ}ρ_Dickman, F(x) = ln(1+|x|)/|x| + 1{|x|≥2}·ln(|x|−1)/|x|;
  κ = 0.7706 (opposite) + 0.0064 (same side) = 0.777.
- Correction to VERDICT.md: "E ≈ 2G·ln Y" holds with G read as f·C_Z (and κ = 1 in that cruder model).

## Results
- log10 f_set(1) = −88.41760 ± 0.0001. Fourier method (exact characteristic-function product, tilted, Gaussian
  smoothing σ = 2e-3 … 1.25e-4): −88.42580, −88.41967, −88.41812, −88.41773, −88.41763 → −88.41760. Grid method
  (2-D convolution, step 1e-3 … 1.25e-4): −88.43776, −88.42311, −88.41895, −88.41792 → −88.41757. Independent of
  the exact-prime cutoff (5e3, 2e4, 1e5) to 1e-6.
- log10 f_B(1) = −87.7382 (Bonfioli's normalization); ratio set/B = 0.209.
- P(σ+σ' ≥ 2) in model B = 2.594e-90 (Bonfioli: 4.09 → 3.01 → 2.74e-90, converging towards it). Our computed
  density f_B(1) differs from his published calibration; we are checking this with him.
- Saddle: tilt a = 1320.19; tilted density at (σ, δ) = (2, 0) is 21.15 (Gaussian approx 22.95).
- Growth: E(Y) = 5.40e-89·ln Y ordered, 2.70e-89 unordered.
- First expected solution (unordered): ln Y* = 3.70e88, third-largest prime Y* ≈ 10^(10^88.21).
  In Bonfioli's size form: X* = 10^(6.4e87) = 10^(10^87.81) (his P-based figure: 10^(4.3e89); his stratified
  estimates, which he himself describes as unstable, were 10^(10^38) and > 10^(10^55)).
- The repo's "1e-88" is confirmed: f = 3.82e-89 (set), 1.83e-88 (B).

## Toy check [VERIFIED by the agent]
Exact 3^k enumeration (primes ≤ 13 at r0 = 0.30, 0.45, both models; primes ≤ 31 at r0 = 0.60, 177,147 atoms):
Fourier equals brute force to 1e-10 relative (log10 f = −0.70316072, −2.55750073, −7.60145508); grid within 1.6e-3.
Same code path as the main run. Dickman ρ(2), ρ(3) correct to 1e-7.

## Not claimed
Equidistribution at scales ε ≪ 1/L, the 1/Δ integrality and 1/(ln p·ln q) primality probabilities are model inputs.
κ uses the L → ∞ law. Same-side frames enter only through κ.

## Files (this folder)
core.py, density.py, run_main.py, results.log, toy.py, toy.log, constants.py, constants.log. Run with
/usr/bin/python3 (numpy), without -I.
Prior art checked: Bonfioli l.2161–2212, prop:f1 and rem:calibrated (l.5634–5741), Frame Rule l.2730; DIGEST §7.
Not reached: Bonfioli's barrier_probability.rs; literature on amicable-pair-type constants.
