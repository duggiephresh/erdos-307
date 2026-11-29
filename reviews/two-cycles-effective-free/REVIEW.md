# Referee report on Theorem E″ (`two-cycles/EFFECTIVE_FREE.md`), 2026-11-28

Scope: the proof of Theorem E″, its code (`lemS3.py`, `effective3.py`), outputs (`run*.out`), instance files (`inst_K_*.json`) and the test `test_lemS3.*`. The published note claims only the fallback rows (Brun–Titchmarsh in the form of `EFFECTIVE.md`); the primary rows below, which use Yamada's preprint, are not claimed. Of the files named here, the published folder `two-cycles/effective_free/` contains the code, the fallback runs and instance files, and the test.
Independent code (written from the mathematics; it imports nothing from `effective3.py`, `lemS3.py` or the C63 referee's
scripts, and it reads only the window lists from the JSON files):
- `lemS_exact.py`: Lemma S in **exact fixed-point integer arithmetic**. Every value is an integer Z standing for Z/2^256,
  every multiplication and division is rounded up by an exact integer ceil, and transcendental constants come from
  mpmath interval upper endpoints. No IEEE floating point enters any bound.
- `indep_eval3.py`: exact coverage of every dyadic pair, Lemma B′ (exact integer prefix sums plus mpmath intervals),
  M1/M2/Sm via `lemS_exact`, and the final sum in interval arithmetic.
- `test_exact.py` → `test_exact.out`: the exact Lemma S against exhaustive weighted counts up to 3·10^7.
- Outputs: `indep_60.out`, `indep_100.out`, `indep_200.out`.

## Verdict

**VERIFIED for the rows I recomputed: 10^60, 10^100 and 10^200, plus both fallback rows. No error found. Every number
I recompute is at or below the driver's.** I did not recompute 10^80, 10^150, 10^300 or 10^500. Those rows rest on the same
code, which I audited and found sound, but I give them no independent number.

| x | driver claim | referee, exact/interval (upper end) | certified by referee (rounded up) | pairs (exact) | uncovered |
|---|---|---|---|---|---|
| 10^60 | 57.25 | 57.2097 | **N ≤ 10^57.21** | 28,525 | 0 |
| 10^100 (Yamada BT) | 95.32 | 95.2610 | **N ≤ 10^95.27** | 83,700 | 0 |
| 10^100 (fallback, EFFECTIVE.md's BT) | 95.58 | 95.5194 | **N ≤ 10^95.52** | 83,738 | 0 |
| 10^200 (Yamada BT) | 191.60 | 191.4283 | **N ≤ 10^191.43** | 361,176 | 0 |
| 10^200 (fallback, EFFECTIVE.md's BT) | 191.85 | 191.6797 | **N ≤ 10^191.68** | 359,388 | 0 |

My values are lower for one reason: I use the exact smoothness bound y = 2^{i+1} for every index. the driver's driver uses a
coarse y-grid (y = 2^s, s up to i+3 at 10^100 and up to i+7 at 10^200: step (J−tmin)//90), which is valid but looser. Where both use the same y (the smooth parts
Sm_b and Sm_a), the two independent implementations agree to 4 decimals: at 10^100, Sm_b 93.9486 and Sm_a 90.5759 in
both; at 10^60, 54.9427 and 53.6720 in both; at 10^200, 188.9319 and 188.5700 in both. The coverage counts agree exactly with the driver's `run*.out`. At 10^100 that is
39,915 pairs by free windows and 43,785 by Prop 3.1.

## 1. The new ingredients in PROOF.md

**(F_a) free window: VERIFIED.**
- b is not prime, so m ≥ 2 and b ≥ 2p > 2^{i+1}. Also a > b and a ≥ r > 2^j.
- So D_1 ≤ max(2^{i+1}, 2^j) gives D_1 < a.
- Lemma F(i) of FREE_WINDOWS.md with n = a and T = 2^{j+1} ≥ P^+(a), T ≥ 2, gives a divisor of a in (D_1, TD_1] ⊆ (D_1, D_2].
- The Count-1 instance at i counts every cycle with p in block i whose a has a divisor in the window, whatever j is
  (EFFECTIVE.md Lemma C, refereed). The proof never uses why the divisor exists.

**(F_b) free window: VERIFIED.** This is the relaxed condition.
- b > 2^{i+1} as above.
- a = bσ(b) ≤ Xb and a > 2^j, so b > 2^j/X.
- So either E_1 ≤ 2^{i+1} or XE_1 ≤ 2^j gives E_1 < b.
- Lemma F with n = b and T = 2^{i+1} ≥ p finishes the argument.
- The code tests exactly this (`Xn*E1 <= Xd*2**j`). So did my independent check.

**(P31): VERIFIED.**
- This is WINDOW.md Prop 3.1, whose hypotheses are D_1 < a (proved as for F_a), T_a, T_b > 1, k_a ≥ #{q | a : q > T_a}, and
  X ≥ σ(b). No condition on E_1 is needed.
- k_a = max{k : T_a^k < Xx} is valid, because the product of the large primes exceeds T_a^k and is ≤ a ≤ Xx.
- The exact test (X k_a D_1E_2 + k_b E_1D_2)D_1E_1 ≤ D_2E_2 is (3.1) multiplied out.

**Summing instances rather than taking a union over pairs: VERIFIED.** Each instance is charged once. Every cycle with
p > 2^{t_0} and r > 2^{t_0'} lies in a unique pair, and the coverage condition puts it in at least one instance.

**Lemma S3 as an UPPER bound: VERIFIED.**
- I re-derived F(t)·v_{k−1} ≤ Σ_{1≤j<k} hG_j + Σ_p e^{λ/p} log p F(e^{v_k}/p) from S.1 (cells [v_{j−1}, v_j] bounded by G_j,
  the last partial cell absorbed by (log t − v_{k−1})F(t)).
- The pieces carried over from EFFECTIVE.md are correct: the knapsack over p ≤ 1000, binning with mh ≤ log p, the large-prime
  partial summation with θ(t) < 1.01624t and θ(10^7) from below, the cell integral, and the normalisation H_k = G_k e^{−kh}.
- My exact implementation of the same lemma passes 24/24 exhaustive tests up to 3·10^7 (`test_exact.out`). These
  include λ = 30, the large-prime branch, and a y = 2^24 < t cut, which exercises the branch logic. Bound/exact is
  1.01 to 1.06. the driver's own 225/225 test is consistent with this.
- The Chernoff thresholds are right: σ(m) > 1 − 2^{−i}, σ(k) ≥ 1/s_{q+1} − 2^{−j}, σ(b) > 1, σ(a) ≥ 1/s_{q+1}.

**Lemma B′ (Yamada): VERIFIED.**
- With x = y = P and k = d² ≤ P/e⁴ < P, Yamada's Thm 2 bounds the primes in (P, 2P] ≡ c (mod d²).
- φ(d²) = dφ(d).
- A class with gcd(c, d) > 1 holds no prime in (P, 2P].
- The tail P/max(d*, D_1) + #{squarefree d} holds.
- *Nit (wording only):* "the left side is ≤ P" is false for the sum over d. What holds, and what Lemma C uses, is that
  the number of distinct primes p hit is ≤ P. The code's `min(S, P)` is legitimate for that union.

## 2. Independent evaluation

- **Re-sum from the JSON instances: VERIFIED.**
  - The bound depends only on the integer windows in the JSON files.
  - I rebuilt X exactly as a Fraction: X(10^100) = 1.979655…, I = 332, J = 333.
  - All of M1, M2, Sm_b, Sm_a and S′ were recomputed from scratch and summed in mpmath interval arithmetic. Results in
    the table above.
- **Coverage: VERIFIED.**
  - Every pair (i, j) ∈ [t_0, I] × [t_0′, J] was checked with Python integers and exact rationals.
  - k_a and k_b come from exact integer power comparisons.
  - Every window is an integer pair with 1 ≤ D_1 < D_2.
  - 10^100: 83,700 pairs, of which F_a 27,178, F_b 12,737 and P31 43,785; 0 uncovered.
  - 10^200: 361,176 pairs, of which Fa 94,654, Fb 69,193, P31 197,329; 0 uncovered.
  - The fallback instance files also have 0 uncovered.
- **The float search only chooses windows: VERIFIED.**
  - In `effective3.py`, `certify()` receives the float-chosen windows. It recomputes coverage exactly and asserts it,
    then sums the certified M tables and `S_cert` in interval arithmetic.
  - The float model (`lnS_fast`, `config`, `lse`) does not appear in any certified quantity.
  - My recomputation uses nothing but the JSON windows, and it reproduces (lower) numbers. That confirms it in practice.

## 3. The rounding model "IEEE × proved factor": VERIFIED as rigorous, under stated hardware assumptions; superseded by the exact recomputation

**The argument is sound.**
- Every quantity is a nonnegative combination of nonnegative inputs, so the maps are monotone.
- For any summation order, a numpy sum or dot product of n nonnegative doubles under IEEE round-to-nearest has relative
  error ≤ γ_n.
- up(n) = (1 + (n+4)2^{−52})(1 + 2^{−50})² is about (1 + 2(n+4)u) and dominates 1/(1 − γ_{n+O(1)}), including its own rounding.
- The added (n+4)2^{−1060} covers underflow.

**I audited every operation chain in `lemS3.py`.** The chains are the kernel, Jc, the H update (nterm + 6), `_wsum`, the
knapsack, `emk` and `lnF`. In each, the up() argument is at least the number of roundings applied. `verify_logs()` runs
over every prime (stride 1). Directed choices are correct everywhere: m_0 and the bins from below, m_1 from above,
θ(10^7) from below.

**Assumptions it needs:** binary64 with round-to-nearest, gradual underflow (no FTZ/DAZ), and no fast-math reassociation
that changes the operation count. Reordering itself is harmless. I checked that this machine (arm64, numpy 2.5.5)
keeps subnormals: 2^{−1000}·2^{−60} gives 8.1e−320, not 0.

**Directed recomputation.** `lemS_exact.py` redoes Lemma S with exact integer ceil arithmetic, and S′ and the final sum
run in mpmath intervals. At 10^100 and 10^200 it gives numbers at or below the driver's, and on identical inputs (Sm_b, Sm_a) it
matches the driver's floating-point values to 10^{−4} decades. So the claimed rows do not depend on the IEEE assumption.

## 4. Brun–Titchmarsh (Yamada): VERIFIED citation; fallback rows VERIFIED

- arXiv:2312.16090, T. Yamada, "Explicit improvements of the Brun–Titchmarsh theorem for arbitrary intervals", v1
  26 Dec 2023. Only v1 exists; it is not refereed.
- Theorem 2, read from the arXiv HTML on 2026-11-28: "Let k ≥ 1 and a be relatively prime integers. Then, for any positive real
  numbers x and y with y > k, we have π(x, x+y; k, a) < 2y/(φ(k)(log(y/k) + 0.8601))", with
  π(x, x+y; k, a) = π(x+y; k, a) − π(x; k, a).
- PROOF.md quotes this correctly, and the case x = y = P, k = d² < P is a direct instance.
- Remaining risk: it is a preprint. That is why the fallback rows matter.
- Fallback rows (EFFECTIVE.md's form 4P/(dφ(d) log(2P/d²)), d* = ⌊√(2P)/e²⌋, the form the C63 referee accepted):
  - 10^100: **95.52** (claim 95.58);
  - 10^200: **191.68** (claim 191.85).

## Numbers I certify (upper endpoints, rounded up)

- Primary rows, using Yamada Thm 2: **N(10^60) ≤ 10^57.21**, **N(10^100) ≤ 10^95.27**, **N(10^200) ≤ 10^191.43**.
- Fallback rows, using only C63-accepted inputs: **N(10^100) ≤ 10^95.52**, **N(10^200) ≤ 10^191.68**.
- So the driver's stated values 57.25, 95.32, 191.60, 95.58 and 191.85 all hold, with margin.
- Not independently recomputed (time budget): 10^80, 10^150, 10^300 and 10^500. They rest on the driver's audited code only.
- 10^1000 is correctly not claimed.

## Minor notes
- PROOF §3: reword "also the left side is ≤ P" to say the number of primes hit is ≤ P.
- REPORT's attribution of the gain over C63 (0.25 Yamada, 0.74 the rest) is not separated run by run. PROOF says so;
  it is fine as a description.
- the driver's smooth-number tables use a y-grid coarser than 2^{i+1}. Exact y = 2^{i+1} is worth 0.04–0.17 decades for
  free (measured: 10^100 95.32 → 95.27; 10^200 191.60 → 191.43; Sm terms identical, only LPa/LPb/Fa move).
