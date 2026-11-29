# TREE5: no structure hypothesis. Lemma U (universal jumper decomposition), Lemma N′ (symmetric pin). Theorem E, c = 1.1324

2026-11-29. Part of the note set described in `README.md`, which states the status of each component. Labels such as "new, unrefereed" in the text record the state when it was written; the refereeing that followed is recorded in `README.md`.
Certificate: `certify_tree5.py` → `certify_tree5.out` (exact rationals, all 212,540 bands, all PASS, exit 0).
Brute force: `brute_univ.py` → `brute_univ.out` (Lemma U, with controls). Step A: `step_a.py` → `step_a.out`.
Sanity of the closed forms (not part of the certificate): `check_combos.py` → `check_combos.out`.

**Bottom line.**
- **Theorem E: c = 11324/10000 = 1.1324**, complete modulo the inputs of §1. Ceiling of this tree: 1/2 + √10/5 = 1.1324555,
  i.e. (2c − 1)² = 8/5, set by **SB2** (Lemma N′ on a non-S1 jumper, saving 1/(2(β+ε)) + w₂ − w₁/4), margin +1.14·10⁻⁴ at
  β = 0.99995; it fails at 1.1325 (−1.36·10⁻⁴, β = 1.00004). Next: R5B +0.0395, L8 +0.0263, JJ′ +0.0588, R5A +0.223.
- **Step A.** The four TREE4 inequalities vanish together because c = 1/(2β) + w₁ − ε₁ (definition of w₁) turns every one of them
  into a positive multiple of 3w₂ − 4w₁ (up to O(ε₁)); 3/(2c − β) + 2/β − 4c is minimal at β = 1 exactly when (2c − 1)² = 3/2.
  SB1, LJ1, JJ are three faces of ONE family, the balanced S1 jumper P = q = B^{1/2} (with t = 1, resp. t = A/B^{1/2}, which is
  B/A exactly at B³ = A⁴); S3 is a different family (the new jumper types: three primes above B/q with q → A, or three nested
  jumps at B/A). None is a genuine obstruction (§2): SB1's point is closed by counting a (Σ, or Lemma N′ with the modulus t·r),
  LJ1's by the symmetric pin, JJ's by Lemma N′ counted both ways, S3's by Lemma U + Lemma N′ (no hypothesis needed).
- **Structure (Step B) is replaced by Lemma U** (§3): every jumper, for any 1 < A < B, has a recursive decomposition (depth j,
  m gap-level primes) with a jump modulus d = t·q₁⋯q_j < A, X_{<p₀} = t, and log(d/t) + ½log p₀ > ¾ log B (S1: j = m = 1) or
  > log B − ¼ log A (all other types). Brute force: 117,097 jumpers (integers and exact rational levels; depths 1–5, m ≤ 7,
  including B³ < A⁴ and B⁴ < A⁵), 0 violations; four controls fail.
- **Counts (Step C).** Lemma N′ (§4) = TREE4's Lemma N with Lemma U's modulus and a symmetric pin (gain π₀/2 − τ/2 instead of
  π₀/2 − τ). Only S1 needs more: row 5 (§5) adds the modulus t·r (r = a's largest prime below A) and the count of a with
  smoothness at r; row 8 (§6) uses TREE3's two-pin count or Lemma N′; row 9 (§7) uses Lemma N′ both ways.
- **The 2m/(m+1) pattern held at m = 4**: (2c − 1)² = 8/5. It is not produced by a structure hypothesis (there is none) but by
  the Lemma N′ class bounds: S1 ↔ 3/4 (m = 3), S2 ↔ w₂ − w₁/4 (m = 4), depth 2 and the S1 combinations of rows 5, 8 ↔ 5/6
  (m = 5), JJ ↔ 7/8. The limit (2c − 1)² = 2 is **structural for the present count shapes** (§11: a Lemma-1-consistent LL
  configuration at β = 1 on which every count saves ≤ 1/2 + w₂ + 2ε₁, with exact levels); the mixed-modulus count was not examined there.
- No mixed modulus d₁²d₂ anywhere (§10).

---

## 0. Statement

Notation as BASE.md §0, TREE2–TREE4 §0: L = log x, S = √(L log₂x), level φ means e^{φS}, saving v means x·e^{−(v+o(1))S};
K := 1/(2(β+ε)); c′ := c − K (so c′ = w₁ − ε₁ + ε/(2β(β+ε)) by the definition of w₁).

> **Theorem E.** N(x) ≤ x·exp(−(1.1324 + o(1))·√(log x·log log x)) as x → ∞.

Not explicit: k = 340,000 auxiliary variables, x₀(k) not computed (as for Theorems W, B, C, D).

## 1. Inputs and status

- **BASE.md**, **TREE2.md**, **TREE1.md Lemma 7**, **V_CHECK.md**, **TREE3.md** (refereed): used as TREE4 §1 uses
  them, with c → 1.1324, k → 340,000, error terms e^{−3.39S}. From TREE3: row 8a's two-pin count (§6.1, refereed), Lemma 7′,
  Corollary C′ (its proof uses only "p₀ > Z is a prime of n, n_{≤Z} | t", which Lemma U supplies), Σ*'s Step 2 count, the case
  tree rows 0–4, 6, 7. From TREE4 (refereed): the proof of Lemma N (§3 there), re-used in Lemma N′ with two changes (§4).
- **New here, unrefereed:** Lemma U (§3), Lemma N′ (§4), row 5 (§5), row 8 (§6), row 9 (§7), the limit configuration (§11).
- **Not used:** Lemma S, Lemma S′ and the hypothesis B³ ≥ A⁴ (S3), TREE3's JJ emptiness argument, TREE4's SB1/LJ1/JJ, the mixed-modulus count (modulus d₁²d₂),
  Lemma 5, Lemma 4 with λ < 1, model-game options.

## 2. Step A: the four vanishing inequalities, their extremal configurations, and why they vanish together

Band β = 0.9999951 (the band of β = 1), c = 1113/1000 (just above c* = 1.1123724): w₁ = 0.613008, w₂ = 0.815637, z₀ = 0.202630,
3w₂ − 4w₁ = −0.005118. TREE4's values there: S3 −0.005118, SB1 −0.001272, LJ1 −0.002551, JJ −0.002559 (`step_a.out`).

**Why together (algebra).** w₁ := c − 1/(2β) + ε₁ in every band, so K − c = −w₁ + ε₁ − ε/(2β(β+ε)) =: −w₁ + d, d ≈ 7.5·10⁻⁶. Hence
SB1 = (3w₂ − 4w₁)/4 + d, LJ1 = (3w₂ − 4w₁)/2 + d, JJ = (3w₂ − 4w₁)/2, S3 = 3w₂ − 4w₁: one linear functional. With w₂ = 1/(2c − β)
and w₁ = c − 1/(2β), 3w₂ − 4w₁ = 3/(2c − β) + 2/β − 4c, whose β-derivative 3/(2c − β)² − 2/β² vanishes at β = 1 exactly when
(2c − 1)² = 3/2: the minimum over bands is at β = 1 and hits 0 at c*. Every saving in these trees has the form K + (linear in w₁, w₂),
so this coincidence is generic; what is specific is the ratio 4 : 3.

**Why together (configurations).** The ratio 4 : 3 comes from the balanced S1 jumper: Pq > B and q > P force log q + ½log P > ¾log B
with equality only at P = q = B^{1/2}, and t < A/q = A/B^{1/2}.
- **SB1** (row 5, Lemma N on a of type S1) is tight at **C1**: τ = 0, π = ρ = w₂/2 (+η), b dense below P (Cor. C′).
- **LJ1** (row 8a) is tight at **C2**: π = ρ = w₂/2, τ = w₁ − w₂/2 (t ↑ A/B^{1/2}), Y light with δ = max(τ, π − τ).
- **JJ** (row 9 empty) needs t_Y > B/A and t_Y < A/q_Y ≤ A/B^{1/2}: the interval opens when A/B^{1/2} > B/A, i.e. B³ < A⁴ — again
  the balanced S1 jumper, now with t = B/A = A/B^{1/2}. Above c* it is nonempty: **C3** = X (τ = 0, ρ = 3w₂/4, π = w₂/4 + η),
  Y (τ = w₂/4 + 2η, π = ρ = w₂/2 + η) is Lemma-1-consistent (`step_a.out`).
- **S3** is Lemma S′'s hypothesis; its boundary is a different family: **C4a** j = 1, m = 3 (q → A, P₁, P₂, P₃ → B/q; exists iff
  3z₀ < w₁ ⇔ B³ < A⁴) and **C4b** depth 3 (q, q′, q″ → B/A, same condition). Both fit no type of Lemma S′.

Each configuration is written with exact levels in `step_a.py` (big primes at levels 1, 1.1, bodies at β), and **Lemma 1 holds at
every cutoff** (tightest slack −10⁻⁷ = the chain bottom, i.e. primes of level o(1); Lemma 7 and Cor. C′ are Lemma 1 at the cutoffs
p − 1). Savings there (c = 1.113 needed):

| config | TREE4 count | TREE5 counts (this file) | genuine? |
|---|---|---|---|
| C1 (SB1) | Lemma N 1.111978 | Lemma N′ 1.111978; **Σ (count a, d′ = b_{<P}, smoothness at r) 1.223702; N_r (modulus t·r) 1.316867** | no: the second count of §5 |
| C2 (LJ1) | two-pin 1.112707, Lemma N 1.112907 | **Lemma N′ ≥ K + ρ + π/2 + τ/2 = 1.214422** (guaranteed for every consistent Y); row 8 bound K + 5w₂/6 = 1.179698 | no: TREE4's pin f ≤ Π₀^{1/2} lost τ/2 |
| C3 (JJ) | (row assumed empty) | **count Y with X's modulus: 1.213733**; guaranteed max ≥ 1.214033 ≥ K + 7w₂/8 = 1.213683 | no |
| C4a, C4b (S3) | (Lemma S′ inapplicable) | Lemma N′ 1.214322, 1.212263; universal bound SB2 = 1.162385 | no: Lemma U needs no hypothesis |

So all four reflect choices (the hypothesis of Lemma S′, the one-sided pin, one count per row), not obstructions of the method. The
first inequality of the new tree that vanishes is SB2 (§8), whose extremal configuration is the balanced S2 jumper (§12).

## 3. Lemma U (universal jumper decomposition; no hypothesis on A < B)

**Setting.** 1 < A < B; n squarefree with no divisor in [A, B] and n_{≤B} ≥ A (a *jumper*).

**Construction.** A₀ = A, B₀ = B, G₀ := n. For i = 1, 2, …: q_i := the smallest prime of G_{i−1} with (G_{i−1})_{≤q_i} ≥ A_{i−1};
h_i := (G_{i−1})_{<q_i}; A_i := A_{i−1}/q_i, B_i := B_{i−1}/q_i; g_i := (h_i)_{≤B_i}. If g_i ≥ A_i put G_i := g_i and continue; else stop,
j := i, t := g_j, Π := the primes of h_j above B_j, m := #Π, p₀ := min Π, **d := t·q₁⋯q_j**. **S1** means j = 1 and m = 1.

**Lemma U.**
- (U0) Well defined: q_i exists, q_i < A_{i−1}, h_i < A_{i−1}, h_iq_i > B_{i−1}, g_i ∉ [A_i, B_i], and the recursion stops with Π ≠ ∅.
- (U1) d | n, d < A.  (U2) n_{<p₀} = t, t < (A/B)·p₀, p₀ > B/A.  (U3) p₀ < q_j < … < q₁ and every q_i > B/A.  (U4) p₀q₁⋯q_j > B.
- (U5) S1: log(d/t) + ½log p₀ > ¾log B. Not S1: log(d/t) + ½log p₀ > log B − ¼log A.
- (U6) S1 is exactly TREE3's type S1: h₁ = tP, B/q < P < q, t < A/q, primes of t ≤ B/q; and q² > B.

*Proof.* Every divisor e of h_i gives the divisor e·q_i⋯q₁ of n (the q's are distinct primes not dividing h_i), so **h_i has no divisor
in [A_i, B_i]** (★).
1. i = 1: n_{≤B} ≥ A, so q₁ exists, q₁ ≤ B; q₁ is a divisor of n, so q₁ < A; h₁ < A by minimality; h₁q₁ = n_{≤q₁} ≥ A is a divisor,
   so h₁q₁ > B. Step i + 1 (when g_i ≥ A_i): g_i | h_i, so by (★) g_i > B_i; q_{i+1} exists and is a prime of g_i, so q_{i+1} ≤ B_i,
   and as a divisor of h_i it is not in [A_i, B_i], so q_{i+1} < A_i; h_{i+1} < A_i by minimality; h_{i+1}q_{i+1} ≥ A_i divides h_i,
   so it is > B_i. Since q_i > B_{i−1}/h_i > B_{i−1}/A_{i−1} = B/A > 1 and A_i = A_{i−1}/q_i > 1, the depth is < log A/log(B/A):
   the recursion stops. At the stop, h_j > B_{j−1}/q_j = B_j > A_j > g_j, so h_j ≠ g_j and Π ≠ ∅. This is (U0), and (U3)'s q_i > B/A.
2. (U1): t = g_j < A_j = A/(q₁⋯q_j), so d < A; t | h_j and the q's divide n and not h_j, so d | n.
3. (U3) ordering: q_{i+1} | h_i whose primes are < q_i; p₀ ∈ Π ⊂ primes of h_j, all < q_j.
4. (U2): the primes of n below q₁ are those of h₁. If the primes of n below q_i are those of h_i, then those below q_{i+1} (< q_i) are the
   primes of h_i below q_{i+1}; these are ≤ B_i (as q_{i+1} ≤ B_i), so they lie in g_i, hence in h_{i+1}. So the primes of n below
   p₀ (< q_j) are the primes of h_j below p₀; h_j = t·∏Π with t's primes ≤ B_j < p₀ ≤ every prime of Π. Hence n_{<p₀} = t. Next,
   t < A_j and p₀ > B_j give t/p₀ < A_j/B_j = A/B; and p₀ > B_j = B/(q₁⋯q_j) > B/A since q₁⋯q_j < A.
5. (U4): p₀ > B_j.
6. (U5), S1: log q₁ + ½log P > log q₁ + ½(log B − log q₁) = ½log B + ½log q₁ > ¾log B (P > B/q₁ and q₁² > q₁P > B).
   Not S1, j = 1, m ≥ 2: the two smallest primes P₁ < P₂ of Π divide h₁ < A, so P₁ < A^{1/2}; log q₁ + ½log P₁ > log B − ½log P₁ >
   log B − ¼log A (q₁P₁ > B). Not S1, j ≥ 2: if log p₀ ≤ ½log A, then by (U4) the left side > log B − ½log p₀ ≥ log B − ¼log A;
   otherwise log(q₁⋯q_j) > (j − 1)log(B/A) + log q_j > (j − 1)log(B/A) + log p₀ by (U3), so the left side > log(B/A) + (3/2)log p₀
   > log B − log A + ¾log A. (This "otherwise" branch is vacuous, kept for completeness: for j ≥ 2, log p₀ > ½log A would give
   q₁q₂ > p₀² > A, contradicting q₁⋯q_j < A from (U1); so the first branch always applies.)
7. (U6): j = 1, m = 1: h₁ = g₁·P with g₁ = t < A/q₁, primes of t ≤ B/q₁ < P < q₁; q₁² > q₁P > B. Conversely TREE3's S1 has g = t < A′. □

*Remarks.* (a) No inequality between A and B beyond A < B is used: Lemma U replaces Lemma S, Lemma S′ and any "B^m ≥ A^{m+1}"
classification. Types (j, m) of depth up to 3 are exhibited once B³ < A⁴ (C4a, C4b); the depth is bounded by log A/log(B/A) (step 1) and only j ≤ 3 is used or checked here (greater depths occur as B/A → 1, and are covered by Lemma U itself, which has no depth bound beyond that). (b) With the ordering (U3) one also gets, for j ≥ 2,
log(d/t) + ½log p₀ > max(log B − ½log p₀, (j + ½)log p₀) ≥ ((2j+1)/(2j+2))·log B ≥ (5/6)log B (not needed below).
(c) Both bounds in (U5) are sharp: S1 at P, q → B^{1/2}; S2 at q → B/A^{1/2}, P₁, P₂ → A^{1/2}, t → 1.

**Brute force** (`brute_univ.out`; exact: integers and Fractions for integers, exact rational levels for abstract instances; every claim
U0–U6 checked on every jumper found):

| set | jumpers | types (j, m) found | violations |
|---|---|---|---|
| integers, all subsets ≤ 6 of the first 16 primes × 132 (A, B), B/A from A^{0.05} to A | 98,853 | S1 64,801; (1,2) 8,714; (1,3) 124; (2,1) 19,905; (2,2) 1,471; (2,3) 7; (3,1) 3,389; (3,2) 295; (4,1) 143; (4,2) 2; (5,1) 2 | 0 |
| integers, random subsets ≤ 9 of primes < 400, random (A, B) | 3,661 | S1 95; depths 1–4 | 0 |
| abstract levels, A = 1, B ∈ (1.02, 1.9), clustered at the critical points | 8,959 | S1 5,902; (1, m ≤ 7); depths ≤ 5 | 0 |
| abstract levels, constructed nested jumpers (depth ≤ 4) | 5,624 | S1 2,562; depths ≤ 5, m ≤ 5 | 0 |

Controls (each must fail somewhere): C1 (the non-S1 bound claimed for S1): fails 6,455 / 9 / 548 / 315 times; C2 (non-S1 bound
with log B − 0.2log A): fails 521 / 23 / 13 / 22; C4 (S1 bound with 0.8 instead of ¾): fails 11,097 / 31 / 854 / 375; C3 (t = n_{<q_j}
instead of n_{<p₀}): fails on every instance. So (U5) is close to sharp and the S1 / non-S1 split is necessary.

## 4. Lemma N′ (count the other member with the jump modulus; symmetric pin)

**Setting.** {a, b} ∈ 𝒞*(x) in a band with Supply (rows 0–3 failed); A = e^{w₁S}, B = e^{w₂S}. X ∈ {a, b} is a jumper (no divisor in
[A, B], X_{≤B} ≥ A); Lemma U gives j, m, t, p₀, d. Y is the other member, with **variables** r₁ < … < r_k: for Y = b the k smallest
primes above e^{z_cut S} (Supply); for Y = a the k smallest primes above Be^{ε₁S} (a hypothesis when Y = a). Boxes R_i ≥ ½Be^{ε₁S}.
By (B), every prime of Y other than P₁(Y), P₂(Y) is < e^{(β+ε)S}. A modulus **d̃** is any divisor of X with d̃ < A and t | d̃ whose
primes other than t's exceed p₀ (d̃ = d, or in §5 d̃ = t·r).

**Lemma N′.** For the class fixed by (band, label, X-role, S1 or not, boxes D ∋ d̃, Π₀ with p₀ ∈ (Π₀, 2Π₀], F, R₁..R_k), the number of
cycles is ≤ x·exp(−(K + min(λ_D + min(φ, π₀ − φ), (k − 2)ε₁) − o(1))·S), uniformly; and every cycle lies in a class with
min(φ, π₀ − φ) ≥ max(0, π₀/2 − τ/2) − o(1). Hence (λ_D ≥ level(d̃) − o(1), π₀ ≥ log p₀/S − o(1), level(d) = τ + log(d/t)/S):
- with d̃ = d, by (U5): **saving ≥ K + log(d/t)/S + π₀/2 + τ/2 − o(1) > K + 3w₂/4 (S1), > K + w₂ − w₁/4 (not S1)** (**SB2**);
- with d̃ = t·r (r a prime of X above p₀ with tr < A): saving ≥ K + τ + μ + π₀/2 − τ/2 − o(1), μ = level of r.

*Proof.* TREE4 §3, Lemma N's proof, verbatim (fixed / summed / map and injectivity / modulus / pin / (H1), (H2) / sum / no double
counting / uniformity), with exactly two changes.
1. *Data from Lemma U instead of Lemma S′.* What the proof uses: d̃ | X squarefree, coprime to Y (gcd(a, b) = 1), d̃ < A ≤ B (so
   (H1): R_i ≥ ½Be^{ε₁S} ≥ ½d̃e^{ε₁S}); p₀ > B/A, so Π₀ ≥ p₀/2 > e^{z₀S}/2 > 8XL (I1); X_{<p₀} = t (U2), hence for every Z ∈ [p₀/2, p₀)
   X_{≤Z} = t_{≤Z} = d̃_{≤Z} (the other primes of d̃ exceed p₀), a function of d̃ — this makes the pin interval a function of (d̃, m);
   Corollary C′ at Z = Π₀ (p₀ > Π₀ is a prime of X, X_{≤Π₀} | t): Y_{≤Π₀} ≥ Π₀/(4XL·t); Lemma 7 at cutoff Π₀: consecutive divisors of
   g := Y_{≤Π₀} have ratio ≤ 𝒦 := 8XL·X_{≤Π₀} ≤ 8XL·t.
2. *Symmetric choice of f.* Put T := Π₀^{1/2}. If g ≤ T: f := g, φ ≥ π₀ − τ − o(1) and φ ≤ π₀/2, so min(φ, π₀ − φ) = φ ≥ π₀ − τ − o(1)
   ≥ π₀/2 − τ/2 − o(1) (as τ ≤ π₀). If T < g ≤ T𝒦^{1/2}: f := g, |log f − log T| ≤ ½log 𝒦. If g > T𝒦^{1/2}: if T𝒦^{−1/2} < 1 the claimed
   bound is ≤ o(1) (take f := 1); otherwise the interval [T𝒦^{−1/2}, T𝒦^{1/2}] (ratio 𝒦, inside [1, g]) contains a divisor f of g by
   Lemma 7. In the last two cases min(φ, π₀ − φ) ≥ π₀/2 − ½log 𝒦/S = π₀/2 − τ/2 − o(1). The pin count (Lemma 2(b): ≤ 4F²|I| + 1
   squarefree f ∼ F with σ(f) in an interval of length |I| ≤ 8X²L/Π₀) gives the factor e^{−(min(π₀−φ, φ) − o(1))S} on either side of
   π₀/2, so TREE4's restriction f ≤ Π₀^{1/2} (which loses τ/2) is not needed.
The sum, Lemma 3 (λ = w₁), Lemma 4(b) (t = β + ε, λ = 1, j = 3; log(Xx/(F∏R)) = L + O(kS) since F ≤ Π₀ < A), Σ_{d̃∼D} d̃^{−2} ≤ 1/D,
Σ d̃^{−1} ≤ 1, and the bookkeeping are TREE4's. □

## 5. Row 5 (Σ*): not row 4; a has < k primes above Be^{ε₁S}. X := a, Y := b

BASE §5.3 steps 1–4 give a_{≤B} > A and no divisor of a in W_a ⊇ [A, Be^{ε₁S}]: a is a jumper, with ω(mid) → ∞ mid primes in
(e^{z₀S}, A) and < k primes above Be^{ε₁S}, none in [A, Be^{ε₁S}].

**a not S1:** Lemma N′ (d̃ = d): saving ≥ K + w₂ − w₁/4 − o(1) ≥ c (**SB2**).

**a S1** (data t, P, q; levels τ, π, ρ; Lemma U gives ρ ≥ w₂/2, w₂ − ρ ≤ π ≤ ρ, τ ≤ w₁ − ρ, τ ≤ π − z₀, up to o(1)). Let r be the
largest prime of a below A (r ≥ q), μ its level (box as class data). Since tr | a and a has no divisor in [A, B]: **either tr < A
(case A) or tr > B (case B)**. Three counts are available:
- **N_q** = Lemma N′ with d̃ = tq: saving ≥ K + ρ + π/2 + τ/2 − o(1).
- **N_r** (case A) = Lemma N′ with d̃ = tr (tr < A, t | tr, r > q > P = p₀): saving ≥ K + μ + π/2 + τ/2 − o(1).
- **Σ_μ** = TREE3 §4 Step 2 (Σ*'s count of a, refereed) with its modulus d′ chosen as below and its smoothness level w₁ replaced by μ:
  - *Choice of d′ (per cycle):* d′ := the largest divisor of b_{<P} with d′ ≤ Qe^{−ε₁S} (Q the box of q). If b_{<P} ≤ Qe^{−ε₁S}, d′ = b_{<P}
    ≥ (P − 1)/(4XL·t) (Cor. C′ at Z = P − 1); else d′ ≥ Qe^{−ε₁S}/(8XL·t) (Lemma 7 at cutoff P − 1, ratio ≤ 8XL·a_{<P} = 8XL·t). So
    level(d′) ≥ min(π, ρ − ε₁) − τ − o(1) ≥ π − τ − ε₁ − o(1) (π ≤ ρ).
  - *Fixed:* band, label, "a S1", boxes Q, D′ ∋ d′, the box of r, R₁..R_k. *Summed:* the cofactor u := a/∏r_i (named c′ in earlier drafts; c′ now means only c − K); d′ ∼ D′ squarefree;
    (r_i) through the congruence. *Variables:* the k smallest primes of a that are ≥ q (TREE3: they exist); R_i ≥ Q/2 ≥ ½d′e^{ε₁S} (H1),
    R_i > ½e^{z₀S} (H2, I1). *Map:* a ↦ (u, r) injective. *Modulus:* d′ | b squarefree, coprime to a; Σ r̄_i ≡ C_{d′}(u) (mod d′²)
    (SUBEXP Lemma 1, roles exchanged). *Cofactor:* the primes of u are t, P, the primes of a in [q, r] that are not variables (all ≤ r),
    and < k primes above Be^{ε₁S} (≤ 2e^{10S}); so u = s·e, s e^{(μ+o(1))S}-smooth, e with < k primes in (e^{μS}, 2e^{11S}]; u ≤ Xx/∏R.
    Lemma 4(b) at smoothness μ ∈ [w₂/2 − o(1), w₁] (compact, `certify`: [0.3005, 0.8319] ⊂ [0.3, 0.9]), λ = 1, j = k:
    #u ≤ (Xx/∏R)·e^{−(1/(2μ) − o(1))S}. *Sum:* Lemma 3 (λ = w₁), Σ_{d′∼D′} d′^{−2} ≤ 1/D′. *No double counting needed* (each cycle in
    the class of its own d′, r). *Uniformity:* as TREE3.
  - Saving ≥ min(π − τ − ε₁ + 1/(2μ), (k − 2)ε₁) − o(1).

*Case A.* If N_r ≥ c − o(1), done. Otherwise μ < c′ − (π + τ)/2 + o(1). With ρ ≤ μ + o(1) and π ≥ w₂ − ρ − o(1):
π > w₂ − c′ + (π + τ)/2 − o(1), i.e. **π − τ > 2(w₂ − c′) − o(1)**, and π + τ ≥ π − τ gives **2μ < 4c′ − 2w₂ + o(1)** (4c′ − 2w₂ > 0:
R5A0, not needed: it only makes 1/(4c′ − 2w₂) well defined, and the case is empty where it is small, since μ ≥ w₂/2). So Σ_μ ≥ 2(w₂ − c′) − ε₁ + 1/(4c′ − 2w₂) − o(1) ≥ c (**R5A**).
*Case B.* t > B/r > B/A, so τ > z₀ − o(1); N_q ≥ K + (ρ + π/2) + τ/2 > K + 3w₂/4 + z₀/2 − o(1) ≥ c (**R5B**).
In each class the better count is used (the class data τ, π, ρ, μ and the case are fixed), so every class saves ≥ c − o(1).

## 6. Row 8: case III, one light member Y, one jumper X

Case III as TREE2/TREE3 (neither member has a divisor in [A, B]; a has ≥ k primes above Be^{ε₁S}; b has Supply).
- **X not S1:** Lemma N′ (count Y; Y light is not needed): saving > K + w₂ − w₁/4 − o(1) ≥ c (**SB2**).
- **X S1:** two counts. (i) TREE3 §6.1 (row 8a; count X, modulus v = Y_{≤B}, pins on P at Q and on q at B), refereed: saving ≥ K + w₂ − τ
  − o(1) (TREE3: G ≥ w₂ − τ; only S1's own inequalities and Lemma 1 are used, not B³ ≥ A⁴). (ii) Lemma N′ (count Y, d̃ = tq): saving
  ≥ K + ρ + π/2 + τ/2 − o(1). Then ⅓(i) + ⅔(ii) ≥ K + w₂/3 + ⅔ρ + ⅓π = K + w₂/3 + ⅓(ρ + π) + ⅓ρ > K + w₂/3 + w₂/3 + w₂/6, so
  **max(i, ii) > K + 5w₂/6 − o(1) ≥ c** (**L8**). (ρ + π > w₂ − o(1): Pq > B; ρ ≥ w₂/2.)

## 7. Row 9: case III, both members jumpers

- **Some member X not S1:** count the other member with Lemma N′ on X's decomposition: saving > K + w₂ − w₁/4 − o(1) ≥ c (**SB2**).
- **Both S1** (gap primes P_X ≠ P_Y, coprime; let X be the one with P_X < P_Y). Lemma 1 at Z := P_X − 1 (Z > B/A − 1 > 4XL; P_X > Z
  is a prime of X): X_{≤Z}·Y_{≤Z} ≥ Z/(4XL), with X_{≤Z} = t_X and Y_{≤Z} | Y_{<P_Y} = t_Y; so **τ_X + τ_Y ≥ π_X − o(1)**.
  Count (α): Y with Lemma N′ on X: ≥ K + ρ_X + π_X/2 + τ_X/2 − o(1). Count (β): X with Lemma N′ on Y: ≥ K + ρ_Y + π_Y/2 + τ_Y/2 − o(1)
  > K + 3w₂/4 + τ_Y/2 − o(1). Then ½(α) + ½(β) ≥ K + ½ρ_X + ¼π_X + 3w₂/8 + ¼(τ_X + τ_Y) ≥ K + ½(ρ_X + π_X) + 3w₂/8 > K + 7w₂/8, so
  **max(α, β) > K + 7w₂/8 − o(1) ≥ c** (**JJ′**). (Both counts are uniform; which one a class uses is decided by its levels.)

(Sanity of the closed forms of §§5–7 against random exact configurations at β = 0.9, 1, 1.2: `check_combos.out`, all sample
minima of (best count − closed form) ≥ 0; e.g. at β = 1: L8 +0.00023, JJ′ +0.00075, R5A +0.000004, R5B +0.0011, S2 +0.010, depth-2
+0.027.)

## 8. Parameters, case tree, certificate

- ε₁ = 10⁻⁵, ε = 5·10⁻⁶, **k = 340,000**: (k − 2)ε₁ = 3.39998 ≥ c (K1); kε₁ = 3.4 > 2(w₂,max + ε₁) = 3.32745 (K2). Error terms
  e^{−3.39S}. c = 11324/10000; r₁ = 0.6010529, r₂ = 1.6637471 (rational enclosures to 10⁻¹⁵); 212,540 bands β_j = R1 − ε + jε.
- Per band: z_cut = min(β, 1/(2c − β)), w₂ = z_cut − 2ε₁, w₁ = c − 1/(2β) + ε₁, z₀ = w₂ − w₁, K = 1/(2(β+ε)), c′ = c − K.

| # | condition | count | saving | where |
|---|---|---|---|---|
| 0–4 | as TREE2/TREE3 | discard; Theorem V; T3/ELEM; Prop. F; IIa | ≥ c | TREE2 §3 |
| 5 | not 4; a has < k primes > Be^{ε₁S} | a not S1: Lemma N′. a S1: N_q / N_r / Σ_μ | SB2; R5A (tr < A), R5B (tr > B) | §5 |
| 6, 7 | as TREE2 (IIb-1; LL) | | K + w₁; K + w₂ | TREE2 |
| 8 | case III; one light, one jumper X | X not S1: Lemma N′. X S1: max(TREE3 8a, Lemma N′) | SB2; L8 | §6 |
| 9 | case III; both jumpers | a non-S1 member: Lemma N′. both S1: Lemma N′ both ways | SB2; JJ′ | §7 |

**Certificate** (`certify_tree5.py`, exact Fractions at every band end; TREE4's machinery with the list below):

| name | inequality | used in | min margin (β) |
|---|---|---|---|
| F, zc | as TREE2 | row 3 | 0, 0 (identities) |
| Fg, Fg2 | 0 < c − 1/(2z_cut) ≤ 11 | row 3 | +0.3005, +10.17 |
| I1, ord | z₀ − 3ε₁ > 0, w₂ − w₁ > 0 | windows, (H2), Π₀ > 8XL, Lemma U (A < B) | +0.1543 (0.938) |
| **SB2** | K + w₂ − w₁/4 − c ≥ 0 | rows 5, 8, 9 (non-S1) | **+0.000114 (0.99995)** |
| L8 | K + 5w₂/6 − c ≥ 0 | row 8, X S1 | +0.0263 (0.9886) |
| JJ′ | K + 7w₂/8 − c ≥ 0 | row 9, both S1 | +0.0588 (0.9750) |
| R5A0 (not needed; kept) | 4c′ − 2w₂ > 0 | row 5, case A | +0.00005 (first band) |
| R5A | 2(w₂ − c′) − ε₁ + 1/(4c′ − 2w₂) − c ≥ 0 | row 5, a S1, case A | +0.2234 (1.0530) |
| R5B | K + 3w₂/4 + z₀/2 − c ≥ 0 | row 5, a S1, case B | +0.0395 (0.9886) |
| IIa | w₁ + K − c ≥ 0 | rows 4, 6 | +3.1·10⁻⁶ (definition) |
| IIIb | w₂ + K − c ≥ 0 | row 7 | +0.1543 |

Band-independent, at c = 1.1324 (all OK): K1, K2; Lemma 3 modulus range λ = w₂,max + ε₁ = 1.6637 ≤ 2; Lemma 4 levels {β + ε, z_cut} ⊂
[0.601, 1.664] and μ ∈ [0.3005, 0.8319] (λ = 1, j ≤ k fixed); E: ε/(2β²) = 6.9·10⁻⁶ < ε₁; V_CHECK: ℓ₀ − 0.1 = 0.3415 > 0,
s(ℓ₀ − 0.1) = 1.4640 > c, M − 4c = 5.47 > 0, H cases valid for c ≤ 1.65; H steps M − 3c = 6.60, M − 5c − η = 4.24 ≥ c, M − 2c − η ≥ 0,
3c ≤ 11; 2 > c; T3 threshold 1/(2c) = 0.4415 < R1 − ε; first band +4.4·10⁻⁶.
**Binding check** (every band at c + 10⁻⁴ = 1.1325): only SB2 fails, −1.36·10⁻⁴ at β = 1.00004. TREE4's S3, SB1, LJ1, JJ are printed
for information (not used): −0.159, −0.040, −0.079, −0.079 at c = 1.1324.
Strictness: I1, ord, R5A0 are compared with o(1) terms and have fixed positive minima; the rest enter savings ≥ c − o(1).


**Ceiling of this tree.** SB2 at β = 1 reads w₂ − (5/4)w₁ + O(ε₁) ≥ 0 with w₂ = 1/(2c − 1), w₁ = c − ½: (2c − 1)² ≤ 8/5,
c ≤ 1/2 + √10/5 = 1.1324555; 4/(2c − β) + 5/(2β) is minimal at β = 1 exactly there.

## 9. Coverage, classes, union bound

Rows 0–9 are yes/no properties tested in order. Lemma U's decomposition is a deterministic function of (n, A, B), so "S1 / not S1" is a
well-defined property; rows 5, 8, 9 split by it, row 5 further by case A/B (tr < A or tr > B, exhaustive since a has no divisor in [A, B]).
Classes: TREE4's list, plus the S1 flag, the boxes of r and D′, and in each class the choice of count (determined by its levels):
e^{o(S)} in all. Each class is bounded by counting one member (which determines the cycle); #𝒞*(x) ≤ e^{o(S)}·x·e^{−(c−o(1))S}; with
Lemma 1.0 and N ≤ 2#𝒞: **Theorem E.** ∎

## 10. Mixed-modulus layer

**Empty.** No count uses a modulus d₁²d₂.

## 11. General m, and the limit (2c − 1)² = 2

**What the pattern was.** TREE2 (Lemma S, B² ≥ A³) and TREE4 (Lemma S′, B³ ≥ A⁴) stopped at (2c − 1)² = 2m/(m + 1), m = 2, 3, because the
hypothesis B^m ≥ A^{m+1} reads m·w₂ ≥ (m + 1)w₁, i.e. at β = 1 m/s ≥ (m + 1)s/2 with s = 2c − 1. Here there is no hypothesis; the
class bounds of Lemma N′ have the same shape: S1 ↔ ¾ (m = 3; closed in rows 5/8/9 by the second counts), S2 ↔ w₂ − w₁/4 (m = 4: the
present ceiling), depth 2 (Remark (b)) and L8, R5B ↔ 5/6 (m = 5), JJ′ ↔ 7/8 (m = 7), depth j ↔ (2j + 1)/(2j + 2). A class bound
K + λ·w₂ ≥ c reads, at β = 1 (K = ½, w₂ = 1/s, c = (1 + s)/2), s² ≤ 2λ: λ = ¾, ⅚, ⅞ give 3/2, 5/3, 7/4, and SB2 (λw₂ replaced by
w₂ − w₁/4) gives 8/5. As λ → 1 they tend to K + w₂, i.e. **IIIb**: (2c − 1)² ≤ 2.

**Is (2c − 1)² = 2 structural?** Only as a sketch: the class of counts is not defined, the mixed-modulus count is not examined, and the point (2c − 1)² = 2 is where w₁ = w₂ at β = 1 under the present parameter choice (w₁ = c − 1/(2β) + ε₁). With that caveat: for the present count shapes (modulus from the other member below its variables + smooth
cofactor + Lemma-1 pins; the mixed-modulus count not examined). Configuration (exact levels, `step_a.py`, last section), β = 1, case III row 7 (LL):
- a = f_a · (k primes at level w₂ + 3ε₁/2, the variables) · (body: primes at level 1, ≥ 3 of them) · (top primes);
- b = f_b · (Supply: k primes at level z_cut + ε₁) · (body at level 1) · (top primes);
- f_a, f_b: interleaved dense chains (each prime = the product of all smaller primes of a and b together), level(f_a) = level(f_b) =
  (w₂ + 2ε₁)/2, so f_af_b reaches every cutoff up to the first prime above B.
Lemma 1 holds at every cutoff (tightest −10⁻⁷, the chain bottom), both members are light, neither has a divisor in [A, B]. Every count of
the present shapes saves ≤ K + w₂ + 2ε₁: a modulus dividing the other small part has level ≤ (w₂ + 2ε₁)/2 and its pins can at most
determine the counted small part (level (w₂ + 2ε₁)/2; the single pin at B already does); a modulus containing a prime above B has level
≤ z_cut = w₂ + 2ε₁ by (H1), and then no pin cutoff lies above the tiny primes; both cofactors are smooth only at level β = 1; Prop. F does
not apply (Supply). K + w₂ = c at β = 1 iff (2c − 1)² = 2: at c = 1.21, K + w₂ + 2ε₁ = 1.20422 < c (`step_a.out`). Breaking it needs a
count of a different shape: a modulus above B (variables higher up, e.g. among the body primes, which needs a new Supply-type
lemma), a cofactor saving better than 1/(2β), or the mixed-modulus count at this cell.

## 12. Honesty: what is proved, what is not

- **Largest c with a complete proof here: 11324/10000 = 1.1324 (Theorem E)**, modulo the inputs of §1 (TREE4's Lemma N proof included,
  which is refereed).
- **Ceiling of this tree:** 1/2 + √10/5 = 1.1324555 (SB2 at β = 1). Its extremal configuration is the balanced S2 jumper (j = 1, m = 2):
  t → 1, P₁, P₂ → A^{1/2}, q → B/A^{1/2}. Not examined whether it is genuine: a two-pin count of X for S2 in row 8 (pins on q at B and on
  P₂ at Q, modulus v) gives at that point δ + (w₂ − ρ) + (ρ − π₂) ≥ w₁/2 + w₁/2 + z₀ = w₂, and an N_r/Σ_μ pair in row 5 looks as for S1,
  so the next ceiling is plausibly the 5/6 group ((2c − 1)² = 5/3, c ≈ 1.1455); not done.
- **New, one author, not refereed:** Lemma U; Lemma N′ (the symmetric pin, and d̃ = t·r); row 5 (N_r, Σ_μ with smoothness at r, cases
  A/B); rows 8 and 9 as combinations; §11. Where to look first: Lemma U step 4 (n_{<p₀} = t through the recursion); (U5) for j ≥ 2;
  Lemma N′ change 2 (f on both sides of Π₀^{1/2}); Σ_μ's cofactor (no prime of a in (r, Be^{ε₁S}]) and Lemma 4 at the class-dependent
  smoothness μ; R5A's two derived inequalities; JJ′ (Y_{≤Z} | t_Y needs P_X < P_Y).
- **Inherited caveats:** as TREE4 §10 (Theorem V and ELEM Prop. 3.1 at θ = c > 1, numerical conditions re-checked at 1.1324; Prop. F's
  per-m uniformity; BASE's cited inputs).
- **Not claimed:** anything above 1.1324. The structural statement of §11 is about the listed count shapes only.

## 13. Files

- `TREE5.md` (this file).
- `certify_tree5.py` → `certify_tree5.out` (exact certificate, exit 0, ~3 min).
  Run: `nice -n 19 python3 -I -B certify_tree5.py > certify_tree5.out` (optional argument: c·10⁴).
- `brute_univ.py` → `brute_univ.out` (Lemma U, U0–U6, controls C1–C4; ~1 min).
- `step_a.py` → `step_a.out` (Step A configurations C1–C4b, Lemma 1 at every cutoff, savings; the limit configuration of §11).
- `check_combos.py` → `check_combos.out` (sanity of the closed forms of §§5–7; not part of the certificate).
