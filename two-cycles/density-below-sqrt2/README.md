# Density of 2-cycles of the arithmetic derivative: every constant below √2

Date 2026-11-29. Claim C77. Status: REFEREED (see "Status" below). The set counted, {n : n″ = n ≠ n′}, is conjecturally empty (it
is the set of members of prime solutions of Erdős #307), so this is an upper bound for a set believed to be empty. It does not
decide #307.

## Theorem

Let N(x) = #{n ≤ x : n″ = n ≠ n′}, where ′ is the arithmetic derivative. For every fixed c < √2,

  N(x) ≤ x·exp(−(c + o(1))·√(log x·log₂x))   as x → ∞.

The theorem is asymptotic, not explicit. For c close to √2 the proof uses about 4.5·10⁶ auxiliary prime variables with
ε₁ = 10⁻⁶, and the losses that the proof absorbs into the o(1) fall below the saving only once log log x is of order 2·10⁷
(`LEMMA_C.md` §4; review `lemma-c-pass2`, §6). Every input is effective, but no x₀ is computed, and x₀ is astronomically large.
For realistic x the effective bounds of C63 remain the relevant ones.

The certified values are c = 1.41420 (Theorem H1 of `TREE8.md`) and, without Lemma C, c = 1.2909 (Theorem H0; the certificate
passes at 1.29099 without slack for the o(1) terms, and the statement keeps slack); the proof gives every fixed c < √2 with ε₁
small and k large.

## What is new, and what is classical

- **The archimedean count of the small parts** (`BASE.md` Lemmas 1–2): for a 2-cycle {a, b} and a cutoff Z, the near-miss
  1 − σ(a_{≤Z})σ(b_{≤Z}) lies in [1/(a_{≤Z}b_{≤Z}), 4XL/Z]; with the spacing of σ on squarefree integers this gives joint lower
  bounds for the small parts at every cutoff and pins of one factor to a short interval. Combined with the k-variable count of
  C61 strictly above √q, this passes the constant 1 of C75 (Theorem W, c = 1.04).
- **The case trees** (`TREE1.md`–`TREE8.md`): structure lemmas for a member whose divisors jump over a window (Lemma S′,
  Lemma U, Lemma T), the top-variable count (Count G, `TREE7.md`), and the count of the jumper with two pins (Count G2 and
  Lemma CJ, `TREE8.md`). Each tree is certified by an exact-rational script.
- **Lemma C** (`LEMMA_C.md`): a single-shift q-van der Corput count for the composite moduli d² (d squarefree), with saving ε₁ per
  variable and no restriction on ω(d). It is an instance of the classical q-analogue of van der Corput's inequality
  (Heath-Brown 1978; Graham–Ringrose; Irving 2015), proved in full in the note. Its classical inputs are Estermann's bound and
  the Weil–Bombieri bound for rational functions (Bombieri, Amer. J. Math. 88 (1966), Thm. 5, in the form (D + m − 2)√ℓ with
  the poles counted on P¹ including ∞). The constant in this classical bound is quoted in its standard form and checked
  numerically for ℓ ≤ 211.

**Remark (not a theorem).** The case organisation of this proof is capped at √2: in `TREE8.md` Layer 1 the rows J and LL and
the window condition WIN all reduce to (c + 4ε₁)² ≤ 2. Nothing is claimed about other organisations of the counts.

C75 (every θ < 1, no exponential sums) is superseded as to the constant; C75 keeps its own statement, which uses no exponential
sums, whereas this proof uses Estermann's bound (through C61) and, for the last step, the Weil–Bombieri bound.

## Files, in dependency order

Names used in the notes for earlier results of this repository: WINDOW = `../WINDOW.md` (C62–C63), SUBEXP = `../SUBEXP.md` (C61),
SMOOTH = `../SMOOTH_COFACTORS.md` (C67–C68), FREE = `../FREE_WINDOWS.md` (C69–C70), LATTICE = `../LATTICE.md` (C74),
ELEM = `../ELEMENTARY_ONE.md` (C75, Theorem V).

| file | content | used by the final theorem | certificate / tests |
|---|---|---|---|
| `BASE.md` | Theorem W, c = 1.04: set-up, Lemmas 1–6, Prop. F, the base case tree | Lemma 1.0, §1.1, Lemma 1, Lemma 2(b), Lemma 3, Lemma 4(a), SUBEXP Lemma 1, §4.1 (H cases) | `certify_ineq.py`, `check_extra.py` |
| `BASE_AUDIT.md` | audit of every cited input of the chain | — | `kloost_sq.py` |
| `TREE1.md` | Theorem A, c = 1.0475; **Lemma 7** (chain lemma) | Lemma 7 | `certify_tree.py` |
| `TREE2.md` | Theorem B, c = 1.0773 (Lemma S) | — (superseded) | `certify_tree2.py` |
| `V_CHECK.md` | the steps of Theorem V re-used at θ > 1; H cases valid for θ ≤ 1.65 | yes | `v_check.py` |
| `TREE3.md` | Theorem C, c = 1.0873 (Lemma S′, **Corollary C′**, Lemma 7′) | Corollary C′, row 8a (precedent of the two-pin count) | `certify_tree3.py`, `brute_lemmaS3*.py`, `brute_chain.py`, `check_counts.py` |
| `TREE4.md` | Theorems D1, D2, c = 1.0976, 1.1123 (Lemma N) | Lemma N (template of Lemma N′) | `certify_tree4.py`, `brute_modulus.py`, `extremal_sigma.py` |
| `TREE5.md` | Theorem E, c = 1.1324 (**Lemma U**, **Lemma N′**) | Lemma U, the pin choice of Lemma N′ | `certify_tree5.py`, `brute_univ.py`, `step_a.py`, `check_combos.py` |
| `TREE6.md` | Theorem F, c = 1.2071 (Lemma T, **(T4)**) | (T4) | `certify_tree6.py`, `brute_T.py`, `step_a6.py` |
| `TREE7.md` | Theorem G, every c < √(3/2) (**Count G**, Lemma T′, rows W, J, LL) | yes | `certify_tree7.py`, `brute_U7.py`, `tree7_sim.py`, `stage_a7.py` |
| `TREE8.md` | Theorems H0 (c = 1.2909) and H1 (every c < √2): Count G2, Lemma CJ, rows JL, JJ; Layer 1 with Lemma C | yes | `certify_tree8.py` (`certify_L0.out`, `certify_L1.out`), `brute_tree8.py`, `tree8_sim.py` |
| `LEMMA_C.md` | Lemma C | yes (Layer 1) | `lemma_test.py` |

Each `.py` has its output beside it (`.out`); all certificates use exact rationals. Run any of them from this folder with
`python3 -I -B <script>.py > <script>.out` (arguments as stated in each note's Files section). The simulations (`tree7_sim.py`,
`tree8_sim.py`) and brute-force scripts test structure on abstract configurations; they are evidence, not part of the proofs.

Within the notes, labels such as "new, unrefereed" record the state at the time of writing; the refereeing is recorded below.
Some sections of the working versions (model-game comparisons, unused variants, a conditional layer) are omitted and marked as
such; none of them is used.

## Status

- **TREE3–TREE8 and Lemma C:** each refereed in two independent passes (`../../reviews/two-cycles-density-below-sqrt2/`,
  folders `tree3-pass1` … `tree8-pass2`, `lemma-c-pass1`, `lemma-c-pass2`). Every referee wrote an independent exact certificate
  or brute force; the corrections are applied in the notes (among them: Count G requires the pinned factor F ≤ e^{11S}; Fact L
  in the form κ_Y ≥ B_X − log 2/S; Count G2 requires F₁F₂ ≤ e^{20S}; row JJ carries the label bit p_U < p_V; Layer 0 is stated as
  c ≤ 1.2909; in Lemma C, [W] is cited in Bombieri's form with the bound 4√ℓ, the constant for e = 2, ℓ ∥ j is 3√ℓ, and Lemma C2 is
  stated for any threshold Y₀ ≥ ½e^{4ε₁S}).
- **BASE.md:** refereed in this form (`base-pass2`, verified with minor fixes, applied) with §5.6′ refereed separately
  (`base-pass3`); an earlier draft was refereed first (`base-pass1`) and its repairs are incorporated.
- **TREE1.md and TREE2.md:** one referee pass each (`tree1`, `tree2`). Of these, the final theorem uses only Lemma 7, which was
  re-checked in the second pass on TREE3 (`tree3-pass2`, §6), and `V_CHECK.md`, a targeted check of the Theorem V steps at θ > 1.
- **Base inputs audited** (`BASE_AUDIT.md`): no input is used outside its proved range.
- No human mathematician has checked any of this; see `ACKNOWLEDGMENTS.md`.
