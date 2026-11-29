# V_CHECK: are the inherited ELEM steps valid at θ > 1?

Targeted check, 2026-11-29, of the steps of Theorem V (C75, `../ELEMENTARY_ONE.md` §§0–5) that BASE.md (§§1, 3, 4) and TREE2.md
re-use at θ > 1; the certificate lines for the H steps were re-read. Hypotheses were checked against the statements (not the proofs)
of SMOOTH Lemma 0 and Lemma 2 (`../SMOOTH_COFACTORS.md`), FREE Lemma F′ (`../FREE_WINDOWS.md`) and LATTICE Lemma F\* (`../LATTICE.md`).
Line numbers (l.) below refer to `../ELEMENTARY_ONE.md`.
Script: `v_check.py` → `v_check.out` (exact Fractions; θ = 26/25, 10773/10000, and 10774/10000 as a control).

## Verdict

**Yes: the inherited ELEM steps are valid at θ = 1.0773 (and at θ = 1.04).** Every θ < 1 in the re-used steps is an artefact of how ELEM
is stated, with one exception: Case 1's margins (ELEM l.144–145), which are **essential** and fail for θ > 1 exactly on the band
t_b ∈ (r₁, r₂). BASE §4.2 and TREE2 row 2 use Case 1 only outside that band, and the band is handled by their own counts.

## Step by step (line numbers of ELEMENTARY_ONE.md)

| Step | Where θ enters | Essential / artefact | At 1.0773 (1.04) | Re-certified? |
|---|---|---|---|---|
| Lemma 1 (l.30–71) | nowhere (q ≥ 4, unit C, M₁ ≥ M₂; no choice of dominant term, all three terms kept) | — | VERIFIED | not needed |
| Prop. 3.1 (l.107–118) | only via the window: hypothesis 1 ≤ D₁ ≤ e^{(M+1)S} (from F\*: D ≤ e^{(M+1)S}); bound uses τ\*(4D₂⁴(2P₁)²) = e^{o(S)} (log D₂ ≤ 21S) | artefact-free; γ ≤ 11 needed | VERIFIED: Case 1 γ < θ ≤ 11; Prop. F γ = β/2 ∈ [0.338, 0.740] | yes: BASE "γ ∈ (0,11]", TREE2 Fg/Fg2 |
| Saving formula (l.123–125) | Lemma 0 at level t_b "∈ [ℓ₀ − 0.1, M]", ℓ₀ = 1/(2θ) | artefact: SMOOTH Lemma 0 holds uniformly on any fixed compact [α₀, α₁] ⊂ (0,∞) (`../SMOOTH_COFACTORS.md`). At θ = c the range is [0.3641, 10] (1.04: [0.3808, 10]), i.e. below ELEM's own θ<1 range (>0.4) but positive | VERIFIED | not stated explicitly (trivial) |
| Per-m count (Prop. F step 1) | none; the per-(m,d) Lemma 1 bound does not depend on m, C_d(m) is a unit mod d² for every m because d \| a\* (LATTICE Lemma A), so the Prop. 3.1 total is Σ_m (fixed bound) and any subset of m may be used | — | VERIFIED | BASE §4.3 step 1 states it |
| T3 (l.136–138) | ℓ₀ = 1/(2θ); uses Lemma 0 at ℓ₀ − 0.1 and s(ℓ₀ − 0.1) > θ | artefact; needs ℓ₀ − 0.1 > 0 | ℓ₀ − 0.1 = 0.3641 > 0, s(ℓ₀−0.1) − θ = +0.2959 (1.04: 0.3808, +0.2731) | BASE states T3 at t_b ≤ 1/(2c₀); TREE2 checks 1/(2c) < R1 − ε |
| **Case 1 (l.140–147)** | γ = θ − s(t_b) ∈ (0, θ) (fine, ≤ 11); margins l.144 "(t_b−1)²/(2t_b) + 1 − θ ≥ 4η" and l.145 "1/t_b + t_b − 2θ ≥ 2 − 2θ = 8η" | **ESSENTIAL**: both lower bounds use 1 − θ > 0. For θ > 1 they hold iff t_b/2 + 1/(2t_b) ≥ θ, i.e. t_b ∉ (r₁, r₂) (l.145's margin is exactly twice l.144's) | FAILS at t_b = 1: −0.0773 and −0.1546 (1.04: −0.04, −0.08). VERIFIED for t_b ∉ (r₁,r₂): r₁ = 0.6765815327, r₂ = 1.4780184673 (1.04: 0.7543428629, 1.3256571371); ℓ₀ < r₁ (gap +0.2125), so T3 ∪ (Case 1 off-band) leaves exactly the band | yes: BASE §4.2 derives the condition t_b ∉ (r₁,r₂) itself; TREE2 row 2 |
| Case 2(i) (l.150–151) | range μ ≤ M − 2θ − η; window D₁ = e^{θS} ≤ e^{11S} (F′); saving M − μ − θ ≥ θ + η | artefact: η = (1−θ)/4 is negative for θ > 1 (−0.0193; 1.04: −0.01); any fixed η > 0 works; BASE uses η = 1/10 | M − 2θ − η = 7.7454 (7.82) | yes: TREE2 7.745 |
| Case 2(ii) (l.152–154) | SMOOTH Lemma 2 windows D₂,E₂ ≤ e^{3θS+o(S)} must be ≤ e^{11S}; Count 1 needs M − 3θ ≥ θ; Count 2 needs M − 5θ − η ≥ θ (ELEM writes ≥ θ + η) | artefact (SMOOTH Lemma 2 has no θ or size hypothesis: any D₁,E₁ ≥ 1 with a > D₁) | 3θ = 3.2319 ≤ 11; M − 3θ = 6.7681; M − 5θ − η = 4.5135 ≥ θ + η = 1.1773 (1.04: 3.12, 6.88, 4.70) | yes: TREE2 6.768, 4.5135, "3c ≤ 11" |
| Case 2′ (l.155–156) | mirror of Case 2 | as Case 2 | VERIFIED | as Case 2 |
| Case 3 (l.156) | δ = ε = θ in SMOOTH Lemma 2; needs M − 3θ ≥ θ and 3θ ≤ 11 | artefact | M − 4θ = +5.6908 (1.04: +5.84) | yes (6.768 covers it) |
| Uniformity (l.158–160) | Lemma 0 range [ℓ₀ − 0.1, M] | artefact (compact, positive) | [0.3641, 10] | implicitly |
| l.168 "Cases 2, 3 save ≥ θ for every θ < 1" | stated restriction | artefact: with M = 10, η = 1/10 the H cases hold for θ ≤ min((M−η)/6, M/4, (M+1)/3) = 1.65 | VERIFIED | — |

## Which case fails for θ ≥ 1

Case 1 via Prop. 3.1 (LAT2), at l.144–145; §5 (Prop. 5.1, l.171–173) is the same fact as a game: at reduced profiles LAT2 =
1 + (t_b−1)²/(2t_b), value 1 at t_b = 1, and T3 gives only 1/(2t_b) < θ there. For θ > 1 the failing set is t_b ∈ (r₁(θ), r₂(θ)).
BASE/TREE2 do not use Case 1 there: TREE2 row 2 = Case 1 only for β₃ ∉ (r₁, r₂); the band is covered by row 3 (Prop. F: Prop. 3.1's
per-m count with the z_cut-smooth m-set, Lemma 4(b) in place of Ψ; saving β/2 + 1/(2z_cut) = c exactly) and rows 4–9 (IIa, Σ\*,
IIb-1, LL, LJ, JJ-empty), which are BASE/TREE2 counts, not ELEM's. A grep of TREE2 §§7–8 and BASE §5 finds no other use of ELEM
Case 1 or Prop. 3.1.

## Not checked
- Proofs of the cited sub-lemmas (only statements read): WINDOW Lemmas 4.1/4.2 (taken as ELEM l.151 recites them), FREE Lemma F, LATTICE Lemmas A
  and F\*, SUBEXP Lemma 1, SMOOTH Lemmas 0/2, Lemma 4(b) of BASE.
- TREE2 rows 4–9 and BASE §5 (their own counts); the band-wise certificate; Lemma 1's proof beyond confirming it is θ-free.
- Minor, not θ-related: BASE has t_a ≤ t_b + O(1/S) (dyadic) where ELEM has t_a ≤ t_b; the third exponent needs only t_a ≤ y₁, as
  BASE says.
