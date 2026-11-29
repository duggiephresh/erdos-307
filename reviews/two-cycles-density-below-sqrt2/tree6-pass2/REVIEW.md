# TREE6 referee report (adversarial, main): Lemma T and Theorem F, c = 12071/10000

Second independent referee report, 2026-11-29, on `TREE6.md` (with `certify_tree6.py`), on the base of TREE5 §§3–4, 6–7, TREE4 §3,
TREE3 §4, TREE2, Lemma 7 and `BASE.md` §§0–5.5. The first report was not consulted.
Line numbers (l.) refer to the version reviewed; section numbers are those of the published note, in which the corrections listed here have been applied.

## Verdict: VERIFIED (modulo the inherited inputs listed in §1 of the proof)

I could not break Lemma T or the closing inequalities. The large jump has a clear source. TREE2–TREE5 always put Y's variables
just above B, so every jumper count was capped at "modulus < A plus a pin". Lemma T's case (i) is IIa's count with modulus
D₀ > B, using whatever variables Y has above D₀. Case (ii) turns the absence of such variables into extra cofactor smoothness.
Both steps are standard tools from the chain, applied with their hypotheses met. The new combinatorial input is T1–T4. Each of
these is a one-line consequence of Lemma U (U3: p₀ < q_j; U4: p₀·q₁⋯q_j > B), so it holds trivially for depth j ≥ 1.

## Attack points, one by one

**1. The split and D₀.**
- D₀ = p₀·q₁⋯q_j is a deterministic function of (X, A, B). The class fixes only its dyadic box D, so λ = ℓ + 2ε₁ is class data.
- The flag "Y has ≥ k primes above e^{λS}" is then a property of Y alone, so it is available at counting time. The two cases are
  complementary: "≥ k primes strictly above" against "< k primes strictly above".
- D₀ itself is summed, not fixed. The union bound Σ_c Σ_{D₀∼D} M_{D₀}(C_{D₀}(c); R) is IIa's argument verbatim. For each Y in
  the class, its own D₀ | X satisfies the congruence, and Y ↦ (c, r) is injective.
- Cost of the union: Σ_{D₀∼D} D₀^{−2} ≤ 1/D. That is a gain, not an e^{o(S)} loss. The box D adds O(L) classes.

**2. Case (i).**
- (H1): R_i ≥ r_i/2 > ½e^{λS} = ½D·e^{2ε₁S} ≥ ½(D₀/2)·e^{2ε₁S} ≥ ½D₀e^{ε₁S} for x large. The ε₁ gap absorbs the dyadic factor 2.
  (H2) is trivial.
- The case is empty if λ ≥ β + ε, since (B) allows at most 2 primes of Y at or above e^{(β+ε)S} and k > 2. So moduli satisfy
  D₀ ≤ e^{(R2+ε)S} with R2 + ε < 2. BASE's Lemma 3 holds for any fixed λ and needs only K1. K2b matters only for the claim's
  version of Lemma 3; it is satisfied anyway.
- Variables above the body are fine: Lemma 3 puts no upper bound on the P_i.
- Cofactor: every prime of c is a prime of Y. By (B), all but P₁(Y), P₂(Y) lie below e^{(β+ε)S]; for Y = a this goes through
  α₃ ≤ β₃. Lemma 4(b) at t = β + ε, j = 3 gives the saving K.
- Congruence: SUBEXP Lemma 1 for a squarefree d | X, with Y = c·∏r_i. It is symmetric in a and b because a = b′ and b = a′, and
  gcd(D₀, Y) = 1. The congruence is mod D₀², which is what Lemma 3 takes.
- Saving: K + ℓ ≥ K + w₂ − o(1), which is ≥ c by IIIb.

**3. Case (ii).**
- m's primes above e^{λS} are a subset of Y's primes above e^{λS}, so there are fewer than k of them. This counts P₁(Y), P₂(Y)
  and the standard variables correctly: the variables are removed from m, never added to it.
- Lemma 4(b) at t = min(λ, β + ε) ∈ [w₂,min − o(1), R2 + ε] ⊂ [0.5, 2], with λ_Ψ = 1 and j = k.
  - j = k = 3.8·10⁶ is a fixed constant. log(y/e) = L + O(kS), and e^H = O_{t₀}(1) is independent of j. So "fewer than k"
    is within Lemma 4(b)'s hypotheses.
  - Lemma 4 is uniform in t over a compact range, so a class-dependent t (one of O(L) values) is fine.
- The pin is untouched. σ(f) ∈ I(d_{≤Π₀}, m_{≤Π₀}), the f-count is uniform in (d, m), and the factors multiply.
- Chain of bounds: τ + log(d/t)/S + π₀/2 − τ/2 ≥ log(d/t)/S + ½·log p₀/S − o(1) > ¾·log D₀/S ≥ ¾ℓ. The middle step is T4.
  This needs τ ≤ π₀, which holds since t < (A/B)·p₀.
- AM–GM: 1/(2u) + 3u/4 ≥ 2√(3/8) = √(3/2). Correct.
- The λ ≥ β + ε branch (T3) is correct: there ℓ ≥ β + ε − 2ε₁.

**4. Coverage.**
- Rows 0–4, 6, 7 are unchanged. Rows 5, 8, 9 are exactly the jumper rows.
- In every use, Y has its standard variables:
  - row 5: X = a, Y = b, Supply;
  - row 8: X is either member; if X = b, then Y = a has ≥ k primes above Be^{ε₁S} by the case III hypothesis;
  - row 9: X := a, Y = b.
- Light/jumper is a dichotomy in case III (n_{≤B} < A or ≥ A).
- Row 5's jumper property comes from BASE §5.3 steps 1–4. These use no inequality that fails at c = 1.2071.
- TREE2's STR, JJ and SA inequalities, and BASE's I2/I3, all fail massively at this c. I checked that none of them is used by
  any surviving row.
- Lemma U has no depth bound beyond log A/log(B/A) ≈ 7·10⁴. No class datum depends on j.

**5. Binding, my own certificate** (`ref_cert.py` → `ref_cert.out`, exact rationals, valid for every real β, not only band
ends).
- z₀ = z_cut + 1/(2β) − c − 3ε₁. Also min(β, 1/(2c − β)) + 1/(2β) ≥ min(√2, (3 + 2√2)/(4c)), since g(β) = 1/(2c − β) + 1/(2β)
  is convex with minimum at β = 2c/(1 + √2).
- Hence the three faces of z₀ > 0:
  - ord ⇐ (3 + 2√2)/(4c) > c + 3ε₁;
  - I1 ⇐ (3 + 2√2)/(4c) > c + 6ε₁;
  - IIIb = z₀ + ε₁ − ε/(2β(β+ε)) > z₀ (by E).
- T2 and T3 ⇐ (c + 3ε₁/2)² < 3/2.
- c = 1.2071, ε₁ = 10⁻⁶: all PASS. z₀ ≥ +1.0562·10⁻⁵ and I1 margin +7.562·10⁻⁶. These match the author's band minima to every
  printed digit.
- c = 1.20711 and c = 1.2071068 fail, as they should. The exact ceiling at ε₁ = 10⁻⁶ is c < 1.207103781.
- Author's fine run re-run once: 4 min 23 s, exit 0, output **identical** to certify_tree6_fine.out.

**6. Adversarial search.**
- `ref_brute.py` is my own Lemma U, written from the TREE5 text. It ran on 305,391 jumpers: integers, random integers, exact
  levels with B/A ∈ [0.001, 0.9], and constructed nests up to depth 8 with m ≤ 7. Result: **0 violations** of T1–T4 and of
  t < (A/B)p₀.
- Controls that must fail: "q₁⋯q_j > B", "exponent 0.8 in T4", "t = X_{<q_j}", "D₀ < A^{3/2}" and "p₀ > q_j". All of them fail.
- `ref_adv.py` lets the adversary choose Y, i.e. choose the case. It minimises min(K + ℓ, 1/(2·min(λ, β+ε)) + Lemma N′'s
  worst-pin gain) over random jumpers, an S1 grid and a hill-climb, at β ∈ {0.6, 0.8165, 0.9, 1, 1.2, 1.8}.
  - Minimum margin: +1.2·10⁻⁵ at β = 1, which equals the analytic floor (IIIb).
  - At β ≈ 0.8165 and at 1.2 the minimiser is the balanced S1 jumper, P = q ≈ √(2/3)/2, with margin +0.0177. This is exactly
    the T2 point.
  - No configuration fell below c.

**7. Hidden assumptions.**
- θ ≤ 1: Lemma 4 is used only with λ_Ψ = 1, and smoothness t > 1 is allowed.
- Order of constants: c, then ε₁, ε = ε₁/2, then k from K1, then x₀(k). There is no circularity.
- o(1) direction: ord and I1 are compared with o(1) terms. They have fixed positive minima over finitely many bands, so x₀
  grows but nothing breaks. IIIb, T2, T3 and IIa enter savings ≥ c − o(1), which the theorem allows.
- Boundaries: the case flag uses strict/non-strict correctly. D₀ > B strictly gives ℓ ≥ w₂ − log 2/S.

## Minor remarks (no effect on the verdict)
- §3 writes "Σ D₀^{−1} ≤ 1 + 2S". Over a dyadic box the sum is O(1). The weaker bound is still correct.
- The binding margins (~10⁻⁵) are fixed and positive, so they are fine asymptotically. They make x₀ astronomically large; the
  proof already disclaims explicitness.
- Remark (c), whether the T2 point is genuine, is not needed: T2 has margin 0.0177.

## What I did not check
- The inherited inputs themselves were not re-proved:
  - Theorem V / ELEM Prop. 3.1 at θ = c > 1 (only the numerical conditions, via the author's script);
  - Prop. F's per-m uniformity;
  - SUBEXP Lemmas 1, 3, 4, Estermann, [Ψ];
  - TREE2's row 7 beyond reading it;
  - TREE5's Lemma N′ pin argument, beyond re-reading it and checking that its hypotheses (U2, I1, d < A) hold in case (ii).
- step_a6.py, brute_T.py and the Stage A/C tables were not examined. They are not part of the proof.
- Lean: none.

## Files
- `REVIEW_MAIN/ref_cert.py` → `ref_cert.out` (own exact certificate)
- `REVIEW_MAIN/ref_brute.py` → `ref_brute.out` (independent Lemma U and T1–T4 brute force, with controls)
- `REVIEW_MAIN/ref_adv.py` → `ref_adv.out` (adversarial level-profile search)
- `REVIEW_MAIN/certify_tree6_fine_rerun.out`, `rerun_time.txt` (author's script, re-run)
