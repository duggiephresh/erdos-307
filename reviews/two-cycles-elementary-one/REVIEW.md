# Review of Theorem V (C75), 2026-11-28

Two independent passes over `../../two-cycles/ELEMENTARY_ONE.md`, one of the write-up itself and one of a second, independently
derived proof of the same asymptotic statement. Each pass wrote its own tests; they are in this folder (`ref_lemma1.py`, `ref_lines.py`,
`cg_tests.py`, `cg_tests2.py` and their `.out` files). The author's tests are `lemma_check.py` and `certify_V.py` (an unchanged re-run of
`certify_V.py` reproduces `certify_V.out` line by line).

## Overall verdict: VERIFIED (asymptotic Theorem V, every θ < 1). No effective claim is made or endorsed.

Theorem V: N(x) ≤ x·exp(−(θ+o(1))√(log x·log₂x)) for every θ < 1. It uses no exponential sums (no Kloosterman, Estermann or Weil bound);
the analytic inputs are the divisor bound and Rankin's bound for smooth numbers.

| Part | Verdict |
|---|---|
| (i) Lemma 1, composite q: the n_z ≠ 0 step, #z, fibre; Lemma 1′ line count with det ∈ qℤ | VERIFIED |
| (ii) [L] Lemma F\* used with k = 3, M = 10 | VERIFIED |
| (iii) V ≥ 1 by the two-case split; branch and bound as supporting evidence | VERIFIED |
| (iv) Count structure, class coverage, no divisor/variable coupling | VERIFIED |
| (v) The case P₁ > d² (divisor bound at a large argument) | VERIFIED: it does not arise (explained below) |
| (vi) Explicitness | VERIFIED that no effective claim is made |
| (vii) Second, independent derivation (asymptotic part) | VERIFIED |

Here [W], [K], [S], [F], [L] are `WINDOW.md`, `SUBEXP.md`, `SMOOTH_COFACTORS.md`, `FREE_WINDOWS.md`, `LATTICE.md`.

## Pass 1: the write-up

### (i) Lemma 1 for composite q: VERIFIED
- **Equivalence.** With A ≡ C̄, the congruence becomes (x−A)(y−A) ≡ A². So x−A and y−A are units.
- **Dirichlet step.** There is t ∈ [1, T] with |u₀| ≤ q/T. Also T ≤ ⌈√(2q)⌉ < q for q ≥ 4, because 1/M₁ + 1/M₂ ≤ 2.
- **The lift.** (tx₁+u₀)(ty₁+u₀) = t(b₀+zq) + u₀². Checked algebraically.
- **#z.** For fixed u₀, the left side t·x₁y₁ + u₀(x₁+y₁) runs over an interval of length ≤ TM₁M₂ + (q/T)(M₁+M₂). This gives
  #z ≤ 1 + 2√2·M₁M₂^{1/2}q^{−1/2} + M₁M₂/q. Re-derived and correct.
- **n_z ≠ 0.** tx₁ + u₀ ≡ t(x−A) (mod q). The factor x−A is a unit and 1 ≤ t < q, so tx₁ + u₀ ≢ 0 (mod q), and in particular it
  is ≠ 0. This is the only place where primality could enter. "Unit" replaces it correctly for composite q.
- **Fibre.** A signed divisor u of n_z fixes x₁, then y₁. So each fibre has ≤ 2τ(|n_z|) points.
- **Size of n_z.** |n_z| ≤ (TM₁ + q/T)² ≤ 4q²M₁², using T ≤ q.
- **Trivial bound.** gcd(Cy−1, q) divides gcd(Cy−1, y) = 1. When that gcd is > 1 there are no solutions at all.
- **Lemma 1′ line count** (not used by V; checked as well). For v, w ∈ Λ, det(v, w) = (covolume) × (integer matrix determinant)
  ∈ qℤ. So ℓ_v takes values in qℤ on Λ for **every** v ∈ Λ, primitive or not. Dividing v by gcd(σ, τ) is invalid, because v/gcd
  can leave Λ (9,054 such vectors in a sample). The line bound 1 + (2|τ|X₁ + |σ|X₁X₂)/q and the factorisation
  (σn₁−τ)(σn₂−τ) = τ² − σc are correct.
- **Tests.**
  - Exhaustive (`ref_lemma1.py`): every q ∈ [4, 36] (composites, squares 4/9/16/25/36, prime powers), every unit C, **every corner K mod q**,
    1 ≤ M₂ ≤ M₁ ≤ 60. That is 17,403,300 boxes, with 0 violations even of the stronger bound with τ\* replaced by 1.
  - Max J/(1 + M₁√(M₂/q) + M₁M₂/q) = **1.405**, at (q, C, K, M₁, M₂) = (35, 9, 14, 3, 3). So the constant-free ratio is at most 1.405
    for general corners (it is smaller for K = 0). The bound itself is unaffected.
  - Proof replays: 3,000, covering squares d² of composite d ≤ 400, random composite q ≤ 40,000, prime powers and highly composite q,
    random K, and the regimes M₁ > q and M₁ > q². Each replay checks the Dirichlet step, the lift congruence, n_z ≠ 0, |n_z| ≤ 4q²M₁²,
    the #z bound and the fibre bound: 0 failures.
  - Prime pairs (p₁, p₂) ∈ (P₁, 2P₁] × (P₂, 2P₂] with q = d²: 300 instances, 0 exceed the bound. Max ratio 0.087.
  - `ref_lines.py`, q ≤ 40, all C (units and non-units): det ∈ qℤ and the line count, 7,371 cases, 0 violations.

### (ii) Lemma F\* with k = 3, M = 10: VERIFIED
The proof of [L] Lemma F\* uses M only through three facts:
- p₁ + p₂ < 4e^{MS};
- Q = q₁(a)···q_{k−1}(a) < (2e^{MS})^{k−1};
- D ≤ e^{(M+1)S}.

These give log n₂ − log D ≥ L/2 − ((k+1)M+1)S − (k+1)log 2. For fixed (k, M) this is ≥ L/3 once x ≥ x₀(k, M), because S = o(L).
At k = 3, M = 10 the margin is L/2 − 41S − O(1). [F] Lemma F then applies with T = q₃(a) ≤ 2R₃. Nothing else depends on M = 6.
The non-H hypothesis on both members holds in Case 1. Lemma A's m ≥ 2 holds because a non-H b > √x has ω(b) → ∞. The mirror
(window on b\*, variables r₁, r₂) is the stated mirror of [L].

### (iii) V ≥ 1: VERIFIED
Assume t_a ≤ t_b (the mirror case is symmetric). Then:
- y₂ ≥ t_b;
- y₁ + y₂ − t_a ≥ 2t_b − t_a ≥ t_b.

So LAT2_b ≥ 1/(2t_b) + t_b/2 = 1 + (t_b−1)²/(2t_b) ≥ 1. The equality set (t_b = 1, t_a ∈ [½, 1], and the mirror) is right: on it,
TRIV_a = 1/(2t_a) ≤ 1 and LAT2_a ≤ 1.

The proof's actual margins also check out by hand, with γ = θ − s(t_b):
- P₂^{1/2} term: ≥ 1 − θ = 4η.
- Window-top term: 1/t_b + t_b − 2θ ≥ 2 − 2θ = 8η.
- γ < θ < M + 1, as F\* needs.

`certify_V.py` reproduces every line of `certify_V.out`: the 8,913 boxes, the 3,133 leaves ≥ 1, and 0 failures in (1), (4) and (5). The box lower
bounds in `lower()` are valid. The branch and bound is supporting evidence only; the hand proof is the proof. **Erratum (cosmetic, fixed in the copy here):** the
script's docstring gave the threshold as 1 − 10⁻⁹ while the code certifies 1 − 10⁻⁵; the threshold is 1 − 10⁻⁵.

### (iv) Count structure: VERIFIED
**The count (Proposition P).**
- b = m·p₁p₂, and the cycle ↦ (m, p₁, p₂) map is injective. There are ≤ Ψ(W, 2P₃) values of m.
- For each m, the count sums over **all** d ∈ (D₁, D₂]. C_d(m) depends only on (m, d), so this is a union bound over a superset
  and there is no coupling between divisor and variables.
- When d ∤ a\* for every cycle (for example, gcd(d, m′) > 1 or d not squarefree), that d's set is empty. So Lemma 1 is only ever
  invoked with C a unit mod d². This uses [K] Lemma 1 and the paragraph of [L] showing gcd(d, C_d(m)) = gcd(d, m′) = 1 for d | a\*.
- Lemma 1 is applied with corner K = P₂, M₁ = 2P₁ − P₂ ≥ M₂ = P₂, and q = d² ≥ 4.
- The sums Σ1 ≤ D₂, Σ1/d ≤ 1 + log D₂ and Σ_{d>D₁} d⁻² ≤ 1/D₁ are right.

**The saving** is s(t_b) + min(γ, y₂/2, y₁ + y₂ − γ − t_a). At reduced profiles that is 1/(2t_b) + t_b/2.

**Coverage.** Every cycle with b > √x falls in exactly one class. The class is given by the H/non-H descriptors of both members
(e^{o(S)} classes), and each class is handled as follows:
- Case 1 (both non-H): (T3) if the larger third-prime level is ≤ ℓ₀, otherwise Proposition P from the member with the larger level.
- Case 2 / 2′: the structure of [F] §5, with [W] Lemma 4.2 replacing Lemma C of [F] in branch (ii). The margin is μ − 3θ > 10 − 5θ − η ≥ θ + η.
- Case 3: as in [F].

[S] Lemma 0 is used only at levels in [ℓ₀ − 0.1, 10], with log W = L + O(S).

### (v) Reduction mod d² when P₁ > d²: VERIFIED, the issue does not arise
Lemma 1 is used only in Case 1, where b is non-H. So P₁ ≤ 2e^{10S} and d ≤ D₂ ≤ e^{O(S)}. The range 4D₂⁴(2P₁)² = e^{O(S)}, and
τ\* = exp(O(S/log S)) = e^{o(S)}. The write-up states exactly this ("log(D₂⁴P₁²) ≪ S"). The lemma itself remains correct when M₁ > q, since #z, n_z ≠ 0
and the fibre bound do not use M₁ ≤ q; the replays include M₁ > q and M₁ > q². The "Consequence" in Lemma 1 (switch to the trivial bound for M₁ ≥ q²)
gives the q^{o(1)} form for other uses. H members never meet Lemma 1, because they are handled by the one-prime counts of [W].

### (vi) Explicitness: VERIFIED (no effective claim)
Theorem V is asymptotic. It uses only τ(n) = n^{o(1)}, Rankin's bound (or Canfield–Erdős–Pomerance) for Ψ, and e^{o(S)} bookkeeping. The write-up says
that Lemma 0 of [S] and the η margins are not quantified. The inputs are explicit apart from the divisor bound and the Ψ estimate; no effective version has
been verified.

## Pass 2: a second, independent derivation of the asymptotic statement

The second derivation was checked by reconstruction (its full text was not available, so each step was re-proved independently). It gives the same
asymptotic theorem from the same kind of inputs: the congruences of [W] and [K], greedy windows, the box/Dirichlet principle, the divisor bound and Ψ. Verdicts:

- **Composite diagonal bound.** Re-derived: with A = C̄, (Cx−1)(Cy−1) ≡ 1 becomes (x−A)(y−A) ≡ A², a unit; the same shift L = P − A serves both variables, which is
  the whole point; the Dirichlet step gives t ∈ [1, T] with tL ≡ u₀, |u₀| ≤ q/(T+1); n ≠ 0 uses only that x−A is a unit and 1 ≤ t < q. The constant stated
  there (12) should be about 16 if T is rounded up; this is cosmetic. Exhaustive numerics (`cg_tests.py`): over every shift and every unit λ, moduli q = d²
  (squares of composites included) and others, the maximum of count/(P^{3/2}q^{−1/2} + 1) is 2.53, with no violation of the stated bound.
- **Rectangle corollary** (sides P₁ ≥ P₂, common shift): J ≪ (P₁P₂^{1/2}/d + P₁/d² + 1)·d^{o(1)}, which implies the form needed; for P₁ > q it first reduces
  the box modulo q. Numerics (`cg_tests2.py`): maximum ratio to the claimed form 2.07. The lifting identity checked on 158,703 solutions of 300 random instances, 0 failures.
- **Harmonic sum over d ∈ (P₂^{1/2}, P₂^{3/2}].** The main term gives P₁P₂^{1/2}·log P₂; the +P₁/P₂ term gives the same order (this is why the range stops at P₂^{3/2});
  the saving against the trivial P₁P₂ is P₂^{1/2}/log P₂ whatever the window bottom is, as long as the window lies inside (P₂^{1/2}, P₂^{3/2}]. The d^{o(1)} there needs
  the reduction modulo d² when P₁ is a power of x; in Pass 1's setting P₁ is e^{O(S)} and this is not needed.
- **Non-unit C.** A remark that "no loss" occurs for non-unit C was found incomplete (working modulo d₁² loses a factor d₂, up to P^{1/2}, unless recovered as in
  Lemma R(ii) or Lemma M of [L]; the branch d₂ > P^{1/2} carries τ(m′)). It is not used: d | a\* forces gcd(d, m′) = 1.
- **Reductions.** Small members (b ≤ x·e^{−S}) number at most x·e^{−S}, which is saving exactly 1. Both members are squarefree. a\* ≥ a/(4P₁) and is coprime to m′ ([L] Lemma A);
  C_d(m) is a unit. The one-variable congruence holds for any prime of b with its cofactor, d dividing the other member.
- **Tiers by the size of the largest prime.** Tier 1 (top prime above x^{1/8}): a greedy divisor or a determinacy identity
  (k_a·k_b − k_a′k_b′)·P = k_a′k_b + k_a² (right side positive), or the lattice with d a large prime; every subcase saves a power of x. Tiers 2 and 3: the dichotomy
  α₃ ≤ β₂ or β₃ ≤ α₂ (if both failed, α₂ ≥ α₃ > β₂ ≥ β₃ > α₂); the window (P₂^{1/2}, P₂^{1/2}·Q₃] ⊂ (P₂^{1/2}, O(P₂^{3/2})] lies in a\*; the cofactor is Ψ(x/(P₁P₂), 2P₃); the saving
  is β₂/2 + 1/(2β₃) ≥ β₂/2 + 1/(2β₂) ≥ 1. All checked.
- **Binding case.** β₂ = β₃ = 1, where the saving is exactly 1; this matches the ceiling 1/(2y) + y/2 of the free-window method with exponential sums (C73), so
  the constant 1 is reached here by elementary means.
- **Relation to C74.** [L] Lemma L treats xy ≡ λ in a box with two independent shifts and needs a two-dimensional Dirichlet step, which costs a rate 1/3 at the window top.
  In the application both variables carry the same shift −A, so a one-dimensional Dirichlet step suffices: no conflict, and the weaker lemma of C74 is correct as stated.
- **Effective numbers.** The second derivation also stated effective ranges of x. These were not reproduced and are not used or endorsed here; the asymptotic
  statement does not depend on them.

Both passes agree that Theorem V is VERIFIED asymptotically, that the binding case is t = 1, and that passing through a\* removes the non-unit C issue.

## Residual notes (none affects the verdict)
1. Lemma 1 is Cilleruelo–Garaev Theorem 1(4) extended to composite q and unequal sides. Novelty against the literature was not checked.
2. The inputs from [W], [K], [S], [F] and [L] are taken as refereed. Only the pieces listed above were re-read.
3. Errata fixed in the write-up and the copied scripts: the constant-free ratio is ≤ 1.405 for general corners (not 1.28); the certifier's threshold is 1 − 10⁻⁵.
