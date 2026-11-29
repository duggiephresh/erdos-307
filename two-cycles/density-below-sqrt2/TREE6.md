# TREE6: one smoothness split for every jumper (Lemma T). Theorem F, c = 12071/10000 = 1.2071

2026-11-29. Part of the note set described in `README.md`, which states the status of each component. Labels such as "new, unrefereed" in the text record the state when it was written; the refereeing that followed is recorded in `README.md`.
Certificates: `certify_tree6.py` → `certify_tree6.out` (c = 1.2070, ε₁ = 10⁻⁵, 270,364 bands, all PASS, exit 0)
and `certify_tree6.py 1.20710 fine` → `certify_tree6_fine.out` (c = 1.2071, ε₁ = 10⁻⁶, 2,704,340 bands, all PASS, exit 0).
Brute force: `brute_T.py` → `brute_T.out` (the combinatorial input of Lemma T, with controls).
Stage A configuration: `step_a6.py` → `step_a6.out`.

**Bottom line.**
- **Theorem F: c = 12071/10000 = 1.2071**, complete modulo the inputs of §1. Ceiling of this tree (ε₁ → 0): **(2c − 1)² = 2,
  c = (1 + √2)/2 = 1.2071068**. It is set by three inequalities that coincide by construction, all at β ≈ 1: **IIIb** (row 7, LL,
  saving K + w₂; also case (i) of Lemma T), **ord** (w₂ > w₁, i.e. A < B, needed by Lemma U and the windows) and **I1**
  (z₀ > 3ε₁). They all say z₀ = w₂ − w₁ > 0, and z₀ = 0 at β = 1 exactly when (2c − 1)² = 2. The next inequality is Lemma T's
  own bound, **c ≤ √(3/2) − 3ε₁/2 = 1.22473** (margin +0.0177 at c = 1.2070).
- **Stage A.** SB2's extremal configuration (balanced S2 jumper: t = 1, P₁, P₂ → A^{1/2}, q → B/A^{1/2}) is genuine for TREE5's
  count (exact levels, Lemma 1 at every cutoff, Lemma 7: `step_a6.out`; at c = 1.1326 Lemma N′ with d = tq saves 1.132244 < c),
  but it is beaten by three different counts: Lemma N′ with the modulus h = tP₁P₂ (1.290720), the multi-pin count of X in row 8
  (1.290376), and Lemma T (min of its two cases 1.264830).
- **Stage B (the mechanism).** All jumper types (every depth j, every m, S1 included) are handled by ONE lemma, Lemma T (§3):
  split the class by whether the other member Y has ≥ k primes above e^{λS}, λ := level(D₀) + 2ε₁, D₀ := p₀q₁⋯q_j (Lemma U).
  (i) If yes, take Y's variables there and count Y with the modulus D₀ > B: saving K + w₂. (ii) If no, Y's cofactor is
  e^{λS}-smooth and TREE5's Lemma N′ saves 1/(2λ) + log(d/t)/S + ½π₀ + ½τ ≥ 1/(2λ) + ¾·level(D₀). Since 1/(2u) + 3u/4 ≥ √(3/2),
  every jumper saves ≥ min(K + w₂, √(3/2) − O(ε₁)). TREE5's S1/non-S1 split, rows R5A, R5B, L8, JJ′, SB2, TREE3's two-pin
  count and N_r/Σ_μ are no longer used.
- **Stage C (analysis, not a proof).** (2c − 1)² = 2 is forced by the parametrisation: w₁ by IIa (definition), w₂ by Prop. F at
  zero slack (z_cut = 1/(2c − β)), and the requirement A < B on which the windows, Lemma U and I1 rest. Row 7 is not the real
  obstruction: TREE5 §11's LL configuration is beaten by the same smoothness split (exact numbers in `step_a6.out`: 1.414 and
  1.49 against c = 1.21). Going past the point needs a tree defined for A ≥ B (no window), not done (§7).
- No mixed modulus d₁²d₂ anywhere (§8).

---

## 0. Statement

Notation as BASE.md §0 and TREE2–TREE5 §0: L = log x, S = √(L log₂x), level φ means e^{φS}, saving v means x·e^{−(v+o(1))S};
K := 1/(2(β+ε)).

> **Theorem F.** N(x) ≤ x·exp(−(12071/10000 = 1.2071 + o(1))·√(log x·log log x)) as x → ∞.

Not explicit: k = 3,800,000 (fine layer; 380,000 for c = 1.2070) auxiliary variables, x₀(k) not computed (as for Theorems W, B–E).

## 1. Inputs and status

- **BASE.md**, **TREE2.md**, **TREE1.md Lemma 7**, **V_CHECK.md**, **TREE3.md** (refereed): rows 0–4, 6, 7 of
  the case tree (TREE2 §3; IIa, IIb-1, LL), Lemmas 1–4, 6, 7, SUBEXP Lemma 1 and 3, Corollary C′, with c → 12071/10000 = 1.2071 and k as in §5.
- **TREE5.md (refereed):** Lemma U (§3 there) and Lemma N′ with d̃ = d (§4 there), used unchanged except
  that Lemma N′'s cofactor bound is taken at smoothness λ in case (ii) (§3 below). TREE4's Lemma N proof is inside Lemma N′.
- **New here, unrefereed:** Lemma T (§3).
- **Not used:** TREE5 rows 5/8/9 as written there (S1/non-S1, N_r, Σ_μ, two-pin, JJ′), Lemma N′ with d̃ = t·r, TREE3 §6.1,
  Lemmas S, S′, the mixed-modulus count (modulus d₁²d₂), Lemma 5, Lemma 4 with λ < 1, model-game options.

## 2. Stage A: SB2's extremal configuration

Band of β = 1 at c = 1.1326 (above TREE5's ceiling 1.1324555): w₁ = 0.632608, w₂ = 0.790367, z₀ = 0.157758, TREE5's
SB2 = −0.000386. Exact levels (`step_a6.py`; η = 10⁻⁵):
- **X** (row 8 jumper): t = 1; P₁ = w₁/2 − 2η, P₂ = w₁/2 − η (so P₁P₂ < A); q = w₂ + ε₁ − P₁ + η (so P₁q > Be^{ε₁S}, q < A);
  big primes at levels 1, 1, 1.1. X has no divisor in [A, Be^{ε₁S}], X_{≤B} ≥ A; Lemma U: j = 1, m = 2, t = 1, Π = {P₁, P₂}.
- **Y** (light): a dense chain of total level P₁ + η below P₁ (Cor. C′ forces Y_{<P₁} ≥ P₁ − τ), variables just above
  Be^{2ε₁S}, body at β, one top prime. Y_{≤B} < A.
- **Lemma 1 at every cutoff** (just below every prime of X and Y): holds, tightest slack −10⁻⁷ = the chain bottom (stand-in for
  primes of level o(1)); Lemma 7's chain condition holds for X and for Y. The configuration is consistent.

| count (c = 1.1326 needed) | saving | margin |
|---|---|---|
| TREE5 Lemma N′, d = tq, exact best pin on Y_{<P₁} | 1.132244 | −0.000356 |
| TREE5's guaranteed bound SB2 = K + w₂ − w₁/4 | 1.132214 | −0.000386 |
| Lemma N′ with d̃ = h = tP₁P₂ (TREE3 8b's modulus), symmetric pin | 1.290720 | +0.158120 |
| row 8: count X, modulus v = Y_{≤B}, pins q at B, P₂ at Q, P₁ at P₂ (multi-pin TREE3 8a) | 1.290376 | +0.157776 |
| Lemma T case (i): K + level(P₁q) | 1.290386 | +0.157786 |
| Lemma T case (ii): 1/(2λ) + (Lemma N′, d = tq) | 1.264830 | +0.132230 |
| Lemma T case (ii), bound valid for every jumper: 1/(2λ) + ¾·level(D₀) | 1.225376 | +0.092776 |

At c = 1.1450 (the "5/6 group" point) the same picture: TREE5 1.113949; d̃ = h 1.306220; multi-pin 1.275181; Lemma T 1.258935.
So SB2's configuration is genuine only for the one modulus TREE5 used. Of the three counts that beat it, d̃ = h and the multi-pin
count are type-specific (each has its own bad family: d̃ = h gives only 5w₂/6 against tq when π₁ = w₂/3, and the multi-pin count
needs Y light); Lemma T is uniform, so it is the one taken to Stage B.

## 3. Lemma T (every jumper; smoothness split on the other member)

**Setting.** {a, b} ∈ 𝒞*(x) in a band with Supply (rows 0–3 failed); A = e^{w₁S}, B = e^{w₂S}, 1 < A < B (ord). X ∈ {a, b} is a
jumper: no divisor in [A, B], X_{≤B} ≥ A. Y is the other member and has **standard variables**: if Y = b, its k smallest primes
above e^{z_cut S} (Supply); if Y = a, its k smallest primes above Be^{ε₁S} (a hypothesis when Y = a; it holds in rows 8, 9).
Lemma U (TREE5 §3) gives j, t, p₀, q₁, …, q_j, d = t·q₁⋯q_j. Put **D₀ := p₀·q₁⋯q_j**.

**Combinatorial input** (from Lemma U; `brute_T.out`):
- (T1) D₀ | X and D₀ > B. [U3: p₀ is a prime of h_j, distinct from the q's; U4.]
- (T2) p₀² < D₀. [U3: p₀ < q_j.]
- (T3) d | X, d < A, X_{<p₀} = t, every prime of d/t exceeds p₀. [U1, U2, U3.]
- (T4) log(d/t) + ½log p₀ > ¾·log D₀. [log(d/t) = log D₀ − log p₀ and (T2).]

**Class.** Fixed: band, label, which member is X, boxes D ∋ D₀ and D_d ∋ d (dyadic), Π₀ with p₀ ∈ (Π₀, 2Π₀], F (pin box),
R₁..R_k, and the case flag below. ℓ := log D/S (so ℓ ≥ w₂ − o(1) by T1), λ := ℓ + 2ε₁ (a function of the class).
**Case (i):** Y has ≥ k primes above e^{λS}. **Case (ii):** Y has < k primes above e^{λS}. (Exhaustive; the flag is a property of
the cycle once D is fixed.)

**Lemma T.** Uniformly over classes:
- case (i): the class has ≤ x·exp(−(K + min(ℓ, (k − 2)ε₁) − o(1))S) cycles;
- case (ii): ≤ x·exp(−(1/(2·min(λ, β + ε)) + min(¾ℓ, (k − 2)ε₁) − o(1))S) cycles (for the classes with the pin choice of
  Lemma N′, into which every cycle falls).
Hence every cycle with a jumper X saves ≥ min(K + w₂, 1/(2(ℓ + 2ε₁)) + ¾ℓ [ℓ + 2ε₁ < β + ε], K + ¾(β + ε − 2ε₁)) − o(1)
≥ min(K + w₂, √(3/2) − 3ε₁/2, K + ¾(β + ε − 2ε₁)) − o(1) (certificate rows IIIb, T2, T3).

*Proof, case (i): count Y with the modulus D₀ (IIa's count with a different modulus and different variables).*
- *Empty unless λ < β + ε:* by (B) Y has ≤ 2 primes ≥ e^{(β+ε)S} and k > 2.
- *Variables:* r₁ < … < r_k the k smallest primes of Y above e^{λS}; boxes R_i ≥ r_i/2 > ½e^{λS}.
- *(H1):* D₀ ≤ 2D = e^{(ℓ+o(1))S} ≤ e^{(λ−ε₁)S} for x large, so R_i ≥ ½D₀e^{ε₁S} (the ε₁ gap absorbs the dyadic factor 2 and needs exactly e^{ε₁S} ≥ 2, true for x large). *(H2):* R_i ≥ ½e^{3ε₁S}.
- *Modulus:* D₀ | X squarefree (T1), coprime to Y (gcd(a, b) = 1). SUBEXP Lemma 1 (roles as needed): with c := Y/∏r_i,
  Σ r̄_i ≡ C_{D₀}(c) (mod D₀²), (r_i, D₀) = 1.
- *Cofactor:* every prime of c is a prime of Y below e^{λS} or above r_k; by (B) (for Y = a via α₃ ≤ β₃) all are < e^{(β+ε)S}
  except P₁(Y), P₂(Y). c ≤ Xx/∏R. Lemma 4(b) (t = β + ε, λ_Ψ = 1, j = 3): #c ≤ (Xx/∏R)·e^{−(K−o(1))S}.
- *Map:* Y ↦ (c, r) injective; Y determines the cycle.
- *Summed:* D₀ ∼ D squarefree; c; r through the congruence. *Union bound:* every cycle of the class has its own D₀ ∼ D dividing X,
  so #class ≤ Σ_c Σ_{D₀∼D} M_{D₀}(C_{D₀}(c); R).
- *Lemma 3* (modulus exponent ≤ β + ε ≤ R2 + ε < 2; fixed k): M_{D₀} ≤ e^{o(S)}∏R(D₀^{−2} + D₀^{−1}e^{−(k−2)ε₁S});
  Σ_{D₀∼D} D₀^{−2} ≤ 1/D, Σ D₀^{−1} ≤ 1 + 2S (over a dyadic box Σ_{D₀∼D} D₀^{−1} ≤ 1 already suffices; the weaker bound is harmless). Total ≤ x·e^{o(S)}·e^{−KS}(e^{−ℓS} + e^{−(k−2)ε₁S}).
- *No pin. No double counting needed* (over-counting over e^{o(S)} classes is harmless). *Uniformity:* Lemma 3 uniform for moduli
  ≤ e^{(R2+ε)S}; Lemma 4(b) on the compact range of β + ε.

*Proof, case (ii): TREE5 Lemma N′ with d̃ = d, cofactor at smoothness λ.* TREE5 §4's proof verbatim (choice of f: Corollary C′
at Z = Π₀ and Lemma 7 at cutoff Π₀ with ratio ≤ 8XL·t, f on either side of Π₀^{1/2}; fixed: the class data; summed: d ∼ D_d,
m := Y/(f·∏r_i), f ∼ F, r through the congruence mod d²; map Y ↦ (f, m, r) injective; modulus d | X squarefree coprime to Y,
d < A ≤ B so (H1) with the standard variables; pin: Lemma 1(iv) at Z = Π₀ with X_{≤Π₀} = d_{≤Π₀} (T3), Lemma 2(b), uniform in
(d, m); Lemma 3 at λ = w₁; Σ_{d∼D_d} d^{−2} ≤ 1/D_d), with one change, the count of m:
- m's primes are those of Y_{≤Π₀}/f, Y's primes in (Π₀, B], and Y's primes above B other than the r_i. In case (ii) fewer than k
  of them exceed e^{λS}, and all are ≤ 2e^{10S} (non-H). So m = s·e with s e^{λS}-smooth and e having < k primes in
  (e^{λS}, 2e^{11S}]; also (by (B)) m = s′e′ with s′ e^{(β+ε)S}-smooth, e′ | P₁(Y)P₂(Y). m ≤ Xx/(F∏R), log(Xx/(F∏R)) = L + O(kS).
  Lemma 4(b) at the smoothness level t = min(λ, β + ε) (it is t, not λ, that lies in the compact range [w₂,min, R2 + ε] ⊂ [0.5, 2], certificate; λ itself can exceed R2 + ε since ℓ < 2w₁), λ_Ψ = 1, j = k:
  #m ≤ (Xx/(F∏R))·e^{−(1/(2 min(λ, β+ε)) − o(1))S}.
The rest is TREE5's bookkeeping: saving ≥ 1/(2 min(λ, β+ε)) + min(λ_{D_d} + min(φ, π₀ − φ), (k − 2)ε₁) − o(1) with
λ_{D_d} + min(φ, π₀ − φ) ≥ τ + log(d/t)/S + π₀/2 − τ/2 − o(1) ≥ log(d/t)/S + ½log p₀/S − o(1) > ¾·log D₀/S − o(1) ≥ ¾ℓ − o(1) (T4).

*The closing inequality.* Case (i): K + ℓ ≥ K + w₂ − o(1) (T1), ≥ c by IIIb. Case (ii), λ < β + ε: 1/(2(ℓ + 2ε₁)) + ¾ℓ =
1/(2u) + ¾u − (3/2)ε₁ with u = ℓ + 2ε₁ > 0, and 1/(2u) + ¾u ≥ 2·√(3/8) = √(3/2) (AM–GM), ≥ c + 3ε₁/2 by T2. Case (ii),
λ ≥ β + ε: ℓ ≥ β + ε − 2ε₁, so K + ¾ℓ ≥ K + ¾(β + ε − 2ε₁) ≥ c by T3. (k − 2)ε₁ ≥ c by K1. □

*Remarks.* (a) Lemma T uses no type information: S1, S2, any depth, any m. (b) The point of the split: a large modulus needs the
variables high up; if they are not available high up, the counted member is smooth at that height, which pays for the smaller
modulus. (c) Equality in T2 needs ℓ + 2ε₁ = √(2/3) and log(d/t) + ½log p₀ = ¾log D₀, i.e. p₀ ≈ q_j and j = 1, t ≈ 1: the
balanced S1 jumper with P ≈ q ≈ e^{S/√6}. Whether that is genuine at c ≈ 1.2247 was not examined (it is not binding here).

**Brute force** (`brute_T.out`; exact integers / exact rational levels; decompose() copied verbatim from TREE5): 93,712 jumpers
(subsets ≤ 6 of the first 16 primes × 88 (A, B)), 2,432 (random subsets of primes < 400), 30,219 (abstract levels, B/A from
A^{0.001} to A^{0.9}), 19,351 (constructed nested jumpers, depth ≤ 8, m ≤ 7): **0 violations of T1–T4**. Controls: C1
(q₁⋯q_j > B, i.e. D₀ without p₀) fails 93,712 / 2,432 / 30,219 / 19,351 times; C2 (exponent 0.8 in T4) fails 49,623 / 53 / 8,410 /
2,424; C3 (p₀q₁ > B) fails 25,017 / 2,377 / 11,997 / 13,235; C4 (D₀ < A^{3/2}) fails 8,235 / 2 / 1,284 / 188.

## 4. The case tree

| # | condition | count | saving | where |
|---|---|---|---|---|
| 0–4 | as TREE2/TREE3 | discard; Theorem V; T3/ELEM; Prop. F; IIa | ≥ c | TREE2 §3 |
| 5 | not 4; a has < k primes > Be^{ε₁S} | **Lemma T, X = a, Y = b** | IIIb, T2, T3 | §3 |
| 6, 7 | as TREE2 (IIb-1; LL) | | K + w₁; K + w₂ | TREE2 |
| 8 | case III; one light, one jumper X | **Lemma T** (Y need not be light) | IIIb, T2, T3 | §3 |
| 9 | case III; both jumpers | **Lemma T** with X := a | IIIb, T2, T3 | §3 |

Row 5: BASE §5.3 steps 1–4 give a_{≤B} > A and no divisor of a in W_a ⊇ [A, B]: a is a jumper; b has Supply. Rows 8, 9 (case III):
neither member has a divisor in [A, B]; a has ≥ k primes above Be^{ε₁S}; b has Supply; so whichever member is X, Y has its standard
variables. **Coverage:** rows 0–9 are yes/no properties tested in order (TREE2 §3); Lemma U's decomposition and D₀ are
deterministic functions of (X, A, B), and the case flag of Lemma T is a property of the cycle given the class, so every cycle of
rows 5, 8, 9 lies in a class of case (i) or (ii). Classes: TREE2's list plus X-role, D, D_d, Π₀, F, the flag: e^{o(S)} in all (the
depth j ≤ w₁/z₀ + 1 is bounded, but no class datum depends on j). Each class is bounded by counting one member (Y), which
determines the cycle; #𝒞*(x) ≤ e^{o(S)}·x·e^{−(c−o(1))S}; with Lemma 1.0 and N ≤ 2#𝒞: **Theorem F.** ∎

## 5. Parameters, certificate

- Main certificate: c = 12070/10000, ε₁ = 10⁻⁵, ε = 5·10⁻⁶, **k = 380,000**: (k − 2)ε₁ = 3.79998 ≥ c (K1); kε₁ = 3.8 >
  2(w₂,max + ε₁) = 3.76578 (K2) and > 2(R2 + ε) = 3.76582 (K2b: Lemma T (i) moduli ≤ e^{(β+ε)S}). r₁ = 0.5310939, r₂ = 1.8829061;
  270,364 bands β_j = R1 − ε + jε.
- Fine certificate (Theorem F): c = 12071/10000, ε₁ = 10⁻⁶, ε = 5·10⁻⁷, **k = 3,800,000** ((k − 2)ε₁ = 3.799998; kε₁ = 3.8 >
  3.76637 = 2(R2 + ε)); 2,704,340 bands; same inequality list.
- Per band: z_cut = min(β, 1/(2c − β)), w₂ = z_cut − 2ε₁, w₁ = c − 1/(2β) + ε₁, z₀ = w₂ − w₁, K = 1/(2(β+ε)).

| name | inequality | used in | min margin, c = 1.2070 (β) |
|---|---|---|---|
| F, zc | β/2 + 1/(2z_cut) − c ≥ 0, z_cut ≤ β | row 3 | 0, 0 (identities) |
| Fg, Fg2 | 0 < c − 1/(2z_cut) ≤ 11 | row 3 | +0.2655, +10.06 |
| pos | w₁ > 0 | windows | +0.2655 |
| **ord** | w₂ − w₁ > 0 (A < B) | Lemma U, windows | **+0.000184 (0.99991)** |
| **I1** | z₀ − 3ε₁ > 0 | windows, (H2), Π₀ > 8XL | **+0.000154 (0.99991)** |
| IIa | w₁ + K − c ≥ 0 | rows 4, 6 | +1.1·10⁻⁶ (definition of w₁) |
| **IIIb** | w₂ + K − c ≥ 0 | row 7; Lemma T (i) | **+0.000191 (0.99991)** |
| T3 | K + ¾(β + ε − 2ε₁) − c ≥ 0 | Lemma T (ii), λ ≥ β + ε | +0.01773 (0.8165) |
| T2 (band-indep.) | (c + 3ε₁/2)² ≤ 3/2 | Lemma T (ii), λ < β + ε | 1.456885 ≤ 1.5 |

Band-independent (all OK at c = 1.2070): K1, K2, K2b; Lemma 3 modulus range max(w₂,max + ε₁, R2 + ε) = 1.88291 ≤ 2; Lemma 4
levels {β + ε, z_cut} ⊂ [R1 − ε, R2 + ε] ⊂ [0.5, 2] and the Lemma 4(b) smoothness level t = min(λ, β + ε) ∈ [w₂,min, R2 + ε] = [0.53107, 1.88291] ⊂ [0.5, 2] (it is t, not λ, that lies in this range; λ itself can exceed R2 + ε; λ_Ψ = 1, j ≤ k fixed);
E: ε/(2β²) = 8.86·10⁻⁶ < ε₁; V_CHECK: ℓ₀ − 0.1 = 0.3143 > 0, s(ℓ₀ − 0.1) = 1.5911 > c, M − 4c = 5.172 > 0, H cases valid for
c ≤ 1.65; H steps M − 3c = 6.379, M − 5c − η = 3.865 ≥ c, M − 2c − η = 7.486 ≥ 0, 3c = 3.621 ≤ 11; 2 > c; T3 threshold
1/(2c) = 0.4143 < R1 − ε; first band +6.4·10⁻⁶.
**Binding check** (every band at c + 10⁻⁴ = 1.2071): I1 −4.6·10⁻⁵, ord −1.6·10⁻⁵, IIIb −8.9·10⁻⁶, all at β ≈ 1.0000; nothing
else fails. TREE5's SB2 and L8 printed for information (not used): −0.181, −0.120.
**Fine certificate at c = 1.2071** (`certify_tree6_fine.out`): all 2,704,340 bands PASS; margins I1 +7.6·10⁻⁶, ord +1.06·10⁻⁵,
IIIb +1.13·10⁻⁵ (β = 0.999994), T3 +0.01764, T2 1.457094 ≤ 1.5; every band-independent condition OK (E: 8.87·10⁻⁷ < ε₁).
Binding check at c + 10⁻⁵ = 1.20711: I1 −1.24·10⁻⁵, ord −9.4·10⁻⁶, IIIb −8.7·10⁻⁶ (β = 1.000003); nothing else fails.
Remark: I1's 3ε₁ is more than Lemma T needs (Π₀ > 8XL needs only z₀ > 0); harmless. Strictness: ord, I1 are compared with o(1) terms and have fixed positive minima (finitely many bands); the rest enter savings
≥ c − o(1).

**Ceiling of this tree.** IIIb, ord, I1 all read z₀ ≥ O(ε₁): at β, z₀ = 1/(2c − β) + 1/(2β) − c − 3ε₁, minimal at β = 2c/(1 + √2)
with value (1 + √2)²/(4c) − c − 3ε₁; it vanishes (ε₁ → 0) exactly at **c = (1 + √2)/2 = 1.2071068, (2c − 1)² = 2** (at β = 1).
The next ceiling (if z₀ ≤ 0 were allowed) is T2/T3: √(3/2) = 1.2247449.

## 6. Stage B: the mechanism

TREE2–TREE5 ran into a sequence (2c − 1)² = 2m/(m + 1) because each count of a jumper was "K + (modulus below A) + (pin)",
with the variables of the other member forced just above B (the H1 budget). Lemma U's bounds then decide the class: S1 ↔ ¾,
S2 ↔ w₂ − w₁/4, depth j ↔ (2j + 1)/(2j + 2), … — a list that tends to IIIb but never reaches it with finitely many count shapes.
The uniform fact behind Lemma T: **every jumper has a divisor D₀ > B whose prime above its smallest prime carries at least
half of it (T2), and Lemma N′'s modulus d plus the pin recovers ¾ of D₀ (T4).** The only obstacle to using D₀ itself as a
modulus is the H1 budget; the smoothness split converts "variables not available above D₀" into a cofactor gain 1/(2λ) − K.
At β = 1 the two cases balance as min(½ + ℓ, 1/(2ℓ) + ¾ℓ) with ℓ ≥ w₂; the first is IIIb, the second ≥ √(3/2). So no type
resists: after Lemma T the jumper rows are limited only by IIIb, i.e. by the parametrisation. A per-type iteration
(identify the next binding type, add a count) is not needed.

## 7. Stage C (analysis; not a proof): the parametrisation

**Which rows force (2c − 1)² = 2.** w₁ := c − 1/(2β) + ε₁ makes IIa (rows 4, 6: K + w₁) exact; w₂ := z_cut − 2ε₁ with
z_cut = 1/(2c − β) makes Prop. F (row 3) exact. Everything in rows 4–9 is built on the window [A, B]: "jumper", "light", Lemma U,
the variables "just above B", I1 (Π₀ > B/(2A) > 8XL). The window empties when w₁ = w₂, i.e. 1/(2β) + 1/(2c − β) = c, whose
first occurrence (in c) is at β = 1, (2c − 1)² = 2. IIIb (row 7) is the same inequality up to O(ε₁): K + w₂ − c = z₀ + ε₁ − ε/(2β(β+ε)).
So three different things — the window, the row-7 count and Lemma T's case (i) — fail together, which is why it looks structural.

**Is it a real limit?** Not for row 7: TREE5 §11's LL configuration (Lemma 1 at every cutoff, both members light) is beaten by the
smoothness split (`step_a6.out`, analysis section): at c = 1.21, β = 1, b has < k primes above θ = z_cut + 2ε₁, and the LL count
of b with cofactor smoothness θ saves 1.414185 (> c by 0.204); if instead b had ≥ k primes at level ≈ 1, counting b with the modulus
r_a·a_{≤Z} (r_a a's smallest prime above B, level ≤ 1 − 2ε₁) and the pin on b_{≤Z} saves 1.486425. So "the present count shapes save
≤ K + w₂" (TREE5 §11) was a statement about the variable placement, not about the cycle. What does NOT exist is a tree for A ≥ B:
- a different w₂: impossible inside this tree, Prop. F has zero slack (β/2 + 1/(2z_cut) = c), so z_cut cannot be raised; a larger
  z_cut needs Prop. F itself to be re-done (e.g. with its own smoothness split), not attempted;
- a different w₁: lowering w₁ breaks IIa (K + w₁ < c) unless IIa also gains — the split would give 1/(2θ) + w₁ when b has
  < k primes above θ, but when b has ≥ k primes above θ it needs a divisor of a above B, which "a has a divisor in W_a" does not
  provide; not attempted;
- row 7 (both light) and row 6 (IIb-1) would need the split in the role of the lighter member; row 7 is then fine on the
  configurations tried (above), but no lemma is written;
- a mixed-modulus count (variables among the body primes, square modulus g·x, or a mixed modulus with d₁ = g, d₂ = the other small part):
  not examined here; Lemma T reaches the same end (modulus budget raised to ≈ β) without the mixed modulus for the jumper rows.
**Verdict on C:** with the windows as defined, (2c − 1)² = 2 is a hard limit of the tree (A < B is used by Lemma U, I1, and the
definition of every row 5–9); it is not shown to be a limit of the method. Passing it requires re-parametrising rows 3, 4, 6, 7 with
the smoothness split so that no window is needed; then the next visible ceiling is Lemma T's √(3/2) = 1.2247 (T2/T3).

## 8. Mixed-modulus layer

**Empty.** No count uses a modulus d₁²d₂. The certified value does not depend on the mixed-modulus count.

## 9. Honesty: what is proved, what is not

- **Largest c with a complete proof here: 12071/10000 = 1.2071 (Theorem F)**, modulo the inputs of §1, among which TREE5's Lemma U and Lemma N′
  (and TREE4's Lemma N proof inside it) are refereed.
- **New, one author, not refereed:** Lemma T. Where to look first: (1) case (ii)'s use of Lemma 4(b) at the class-dependent smoothness
  λ (the same device as TREE5's Σ_μ and BASE's Prop. F): m's primes above e^{λS} must be fewer than k INCLUDING P₁(Y), P₂(Y) and
  the variables' complement — they are a subset of Y's primes above e^{λS}; (2) case (i)'s variables are Y's primes above e^{λS},
  not the standard ones: (H1) with D₀ ≤ 2D, and the cofactor still only (β+ε)-smooth; (3) (T1) D₀ | X (p₀ ∉ {q_i}); (4) the
  modulus range: Lemma T (i) uses moduli up to e^{(β+ε)S}, so K2b and λ ≤ 2 are checked with R2 + ε.
- **Unproved / not claimed:** anything above 12071/10000 = 1.2071; Stage C's statements are analysis; the genuineness of Lemma T's T2 point
  (§3 Remark (c)) was not examined.
- **Inherited caveats:** as TREE4 §10 / TREE5 §12 (Theorem V and ELEM Prop. 3.1 at θ = c > 1, numerical conditions re-checked at the
  new c; Prop. F's per-m uniformity; BASE's cited inputs). ord and I1 now have margins ~1.5·10⁻⁴ (fixed positive, so o(1) is
  absorbed for x large, but x₀ grows).

## 10. Files

- `TREE6.md` (this file).
- `certify_tree6.py` → `certify_tree6.out` (exact certificate at c = 1.2070, exit 0, ~25 s).
  Run: `nice -n 19 python3 -I -B certify_tree6.py 1.2070 > certify_tree6.out`.
- `certify_tree6.py 1.20710 fine` → `certify_tree6_fine.out` (Theorem F, exit 0, ~4.2 min).
- `brute_T.py` → `brute_T.out` (T1–T4 on 145,714 jumpers, controls C1–C4; ~3 min).
- `step_a6.py` → `step_a6.out` (Stage A configuration, Lemma 1 at every cutoff, savings; Stage C LL configuration).
