# Referee A: RH rung G(5/16 + ε) via the period-2 tree (2026-12-05)

Independent referee report (Referee A) on an earlier version of the proof of C94. The repairs it asks for are applied in `../../../gap-ladder/NOTE-2.md` (§§3–7). The report is kept as written, apart from paths, script names and a few phrases. Section and lemma numbers are those of the version reviewed: its §1 is the note's (1.1) and §7, its §2 (Lemma A) is replaced by `NOTE.md` Lemma A (the note's Lemma 3.1), its Lemma 3.1 is the note's Lemma 4.1, its Lemma 4.1 is the note's Corollary 5.3, its §5 is the note's §7, and its §6 (sharpness notes) is reduced in the note to one remark; "NOTE" means `../../../gap-ladder/NOTE.md`, and d is the spacing exponent, written s in the note. The exact cycle and the margins at η = 10⁻⁴ (row β₁ = 1) are reproduced by `../../../gap-ladder/rungs2.py`.

## Verdict: ACCEPT WITH FIXES

The exponent 5/16 is right, given RH. The exact rational 2-cycle closes. The strict-margin perturbation closes for every small η > 0, with every margin linear in η. Lemma 3.1, the ingredient not present in the stationary tree, is correct as stated.

The written proof of Lemma A is wrong as it stands: its constants do not force a deficit. It is repaired by the refereed Lemma A of the gap-ladder NOTE (§3), with no change of exponent. Lemma 4.1 contains one false intermediate bound, but the bound it states survives. Several smaller gaps are listed below. None is fatal.

The improvement over (7 − √33)/4 is real within this method. Two changes produce it, neither present in the stationary tree:
- a collision threshold Δ = U^β with β > 1, which Lemma 3.1 handles;
- the period-2 alternation, which weights the small window h₂ by 2 − h₁.

The rung sits exactly on the boundary β₁ = 1 of Lemma 3.1's range. Step 1 needs r_pk ≥ r_cs, i.e. β₁ ≤ 2 − 3h₁, which is equality at h₁ = 1/3. So Lemma 3.1 holding at β = 1 exactly, and the floor term ΔG/U² being dominated there, is load-bearing. Both check out (issue 6).

## Issues

**1. Lemma A, constants: the "bad ⇒ deficit ≫ G" step is false as written. FIXABLE.**
- A bad c has fewer than G/(8 log Y) primes in (c + G/2, c + G]. That bounds ψ over any sub-interval by G/8 + o(G).
- The proof's sub-interval (y, y + y^h/16] has expected mass y^h/16 ≈ G/16, which is smaller than G/8.
- So badness forces no deficit at all on that sub-interval, and "|ψ(y + y^h/16) − ψ(y) − y^h/16| ≫ G" does not follow.

Fix: use the NOTE §3 construction.
- Fixed length H = 7G/16 and shifted points y ∈ I_c = [c + G/2, c + 9G/16), so that (y, y + H] ⊂ (c + G/2, c + G].
- Then ψ(y + H) − ψ(y) ≤ G/8 + o(G) for bad c, a deficit ≥ 5G/16 − o(G) ≫ G.
- The I_c have length G/16 and are disjoint because the spacing is ≥ G.
- (2.1) with h = H then gives #bad ≪ Y log²Y/G², the same bound. The exponent is unchanged.

**2. Lemma A, prime powers. FIXABLE.** "Prime powers contribute O(Y^{1/2}) = o(G/log Y)" is false for h < 1/2, since Y^{1/2} ≫ G. The correct statement: an interval of length ≤ √Y near Y contains at most one k-th power for each k ≤ log₂(3Y), contributing O(log²Y) = o(G) (NOTE §3).

Prime powers only increase ψ, so an upper bound on them is all the deficit needs.

**3. Lemma A, window form. MINOR.**
- The mean square is quoted with variable length y^h/16 ("Selberg 1943"). The citable form (Saffari–Vaughan / Selberg, NOTE (R2)) has fixed h. Issue 1's fix uses fixed H, which removes this.
- Lemma A is stated for 𝒞 ⊂ [Y, 2Y], but the children lie in [V, 9V]. Apply it on O(1) dyadic blocks.
- State explicitly that the exceptional set depends only on (Y, G), so adaptive choice of the parents is allowed (NOTE §3, last paragraph).

**4. Lemma 4.1, the range 1 ≤ |t| < D: the bound |S_D^sm(t)| ≪ D/|t| is false near |t| ≍ D. FIXABLE (no effect on the result).**
- For cD ≤ |t| ≤ D, the phase πt log x − 2πνx has a stationary point in supp w(·/D) for some ν ≠ 0. So |S_D^sm(t)| ≍ D/√|t| ≍ √D, not O(1).
- Also, Euler–Maclaurin to first order only gives O(|t|).

Fix: the Mellin/Lindelöf argument of the third bullet works for every t. It gives |S_D^sm(t)| ≪ D(1 + |t|)^{−B} + D^{1/2}(1 + |t|)^ε uniformly:
- the residue term D|t|^{−B} is non-negligible only for |t| ≤ D^{1/(2B)}, where it is the D(1 + |t|)^{−B} piece;
- the D(1 + |t|)^{−B} piece is ≤ E_spac after the dyadic sum;
- the D^{1/2} piece is exactly the E_off computation.

So the stated bound for C is unchanged.

In the same bullet, "residue ≪ D|t|^{−B} ≪ U^{−100}" is false for small D (D = 1, |t| ≈ 1 gives a residue of size 1). It is harmless for the same reason.

**5. Lemma 4.1, missing structural facts. FIXABLE (one paragraph).** The multiplicity decomposition uses two facts that are not proved for β > 1 (NOTE Lemma B parts 1–2 only cover Δ ≤ U):
- C_diag = N, and pairs with multiplicity k contributing exactly k;
- the partner of m + d being m′ + a.

Both are true here. For fixed u′, distinct integers x′ ≠ x″ give |c(u′, x′) − c(u′, x″)| ≥ U²/G² > 2Δ, because β + 2h < 2. Hence:
- (i) there are no same-parent collisions;
- (ii) each m has at most one partner m′, and the partner map is injective.

Add this. Lemma 3.1's conclusion a ≥ 1 then makes the consecutive-gap pigeonhole consistent.

**6. Lemma 3.1. HOLDS.** I checked it line by line.
- In step 1 the parent terms u, u′ cancel exactly, because c(u, u+m+d) − c(u, u+m) = −u²d/(m(m+d)). This is why no |u − u′| floor enters the a/d relation.
- Step 2 uses 2Δ = o(U²/G²), i.e. β + 2h < 2. The same inequality excludes a ≤ 0.
- Step 3 needs |u − u′| ≤ U ≤ Δ, i.e. β ≥ 1. The floor term ΔG/U² from steps 3–4 is ≤ ΔG²/(dU²) because d ≤ G.
- The claim "no separate G/U floor" is therefore correct for β ≥ 1, including β = 1.
- For β < 1, step 3 gives a relative error (U + Δ)G/U² ≍ G/U. In the exponent bookkeeping this acts like replacing β by 1 in the spacing term. That is the "curvature floor" of §6.

**7. Lemma 4.1, other points. MINOR.**
- T_D is defined as DU²/(ΔG²) in the statement but as ε_D^{−1} log U in the proof. Either works; the log costs U^ε.
- The hypothesis "T_D ≥ U/Δ_par at D = G" is never used and can be dropped. It holds anyway: margins 0.314 and 0.200.
- The rest checks out:
  - the majorant g ≥ 0 with ∫g ≍ ε_D and supp ĝ ⊂ [−T_D, T_D];
  - Fourier inversion with phases (u′/u)^{2πit}(d/a)^{πit};
  - |S_d S̄_a| ≤ (|S_d|² + |S_a|²)/2;
  - Montgomery–Vaughan with frequency spacing ≍ Δ_par/U, using MV (not the trivial K²) on |t| ≤ 1, which is valid but slightly weaker than NOTE B″;
  - E_off ≪ U^ε(DK + E_spac) using ε_D T_D = log U and D ≥ 1;
  - M ≤ G/D;
  - M·DK ≤ GK;
  - M·E_spac = ΔG³K/(UΔ_par) = U^{r+(1−d)+β+3h−2}, with D cancelling identically;
  - O(log²U) dyadic pairs.
- At β = 1 the bound reduces to NOTE Lemma B″ minus its K²G³/U term (which never binds), as it should.

**8. Section 5, "Cauchy–Schwarz". MINOR.** The extraction is Caro–Wei/Turán (N²/C), not Cauchy–Schwarz. Also state that the closure map is monotone non-decreasing in (r_in, d_in), and that surplus parents can be discarded without losing spacing. Then "outputs ≥ (r₀, d₀)" is invariant over all cycles. Both facts are true: r_cs is either 2h/(2 − h) or (r + d + 1 − β − h)/(2 − h).

**9. Section 5, perturbation as written uses β₁ = 1 − η < 1, outside Lemmas 3.1/4.1. FIXABLE.** The quoted margins (LemA₂ = 1.84·10⁻⁴, r₀-close = 1.00·10⁻⁴) are reproduced only by plugging β₁ = 1 − η into the β ≥ 1 formula. That is not justified.

Recomputed at η = 10⁻⁴:

| variant | LemA₁ | LemA₂ | r₀-close | d₀-close | Disj₁ | Disj₂ |
|---|---|---|---|---|---|---|
| β₁ = 1 − η, β ≥ 1 formula (the proof's numbers) | 1.96e-2 | 1.84e-4 | 1.00e-4 | 1.58e-4 | 0.313 | 0.300 |
| β₁ = 1 − η, with the G/U floor (correct for β < 1) | 1.96e-2 | 1.24e-4 | 6.50e-5 | 1.58e-4 | 0.313 | 0.300 |
| **β₁ = 1 (recommended)** | 1.96e-2 | 1.24e-4 | 1.00e-4 | 1.58e-4 | 0.313 | 0.300 |

All three close strictly. In every variant, LemA₂, r-close and d-close are linear in η: 1.240η, 1.0035η and 1.585η for β₁ = 1, the same down to η = 10⁻⁸. So the cycle closes for every small η > 0.

Fix: keep β₁ = 1 and quote the β₁ = 1 row. τ(η) = 5/16 + 1.63η, and the claimed τ = 0.312663 at η = 10⁻⁴ is confirmed. The "10,001-point audit over D" is pointless: D cancels in M·E_spac.

**10. Generation-0 seeding: the justification is wrong, the conclusion survives (up to o(1)). FIXABLE.** "Since 6/17 < 3/7" does not show that thinning to spacing V₁^{11/17} keeps V₁^{6/17} children.

Correct argument:
- A spacing cell of length V₁^{11/17} pulls back to a g-interval of length ≍ V₁^{11/17}/u₀^{0.8} = u₀^{0.1059}, which holds at most u₀^{0.1059} + 1 integers.
- So greedy thinning keeps ≥ u₀^{0.6}/(log u₀ · u₀^{0.1059}) = V₁^{6/17 − o(1)}.

This is the packing maximum, so the claim "K₁ ≥ V₁^{6/17}" is false at η = 0 by a log factor. It is fine for the perturbed target r₀ = 6/17 − 2η. The seeding step also needs:
- von Koch (h₀ = 0.6 > 1/2);
- a clean start state (NOTE §1);
- Lemma A at step 1, where r₀ − (1 − 2h₁) = 1/51 > 0;
- d₀ ≥ h₁.

All hold.

**11. Section 1, error bookkeeping. MINOR.** "O(Λ^k · o(1))" is garbled. Each step has log V_{j+1} = (2 − h)log V_j + O(1), log x_j = log V_j + O(1) and log(x_j − u_j) ≤ h log V_j + O(1). So:
- log V_{2k} = Λ^k(log V₀ + O(1)), since the O(1)s are damped geometrically;
- log D_{2k} and log S_{2k} carry O(k) additive error on top of a leading term ≍ Λ^k log V₀.

The ratio tends to (h₁ + (2 − h₁)h₂)/(3 − h₁), with the seed's log D₀ and log S₀ negligible.

The other per-step losses are U^ε from Lindelöf, Lemma A's ε, log factors and Caro–Wei constants. They enter r and d as o(1) per step, as V grows. They do not accumulate, because the box {r ≥ r₀, d ≥ d₀} is invariant with a fixed margin ≥ c·η, and each loss is below that margin once V₀ is large (depending on η). This should be said in the text.

Only upper bounds are needed: D_{n+1} ≤ D_n G_n and S_{n+1} ≥ S_n V_n. Given ε, take η with 1.63η < ε/2 and V₀ ≥ V*(η). Then every node of every late even generation has 0 < D ≤ S^{5/16+ε}, and S increases, so G(5/16 + ε) holds. No infinite path (König) is needed.

**12. Section 6 sharpness remarks. MINOR (not part of the theorem).**
- I did not verify the period-3 or crash-landing claims.
- A random 2-cycle scan under the same one-step map found nothing below 5/16: best 0.312623 at β₁ ≈ 0.990. For this I extended the map to β < 1 with the floor.
- With only the K² term and Lemma A, h₁ = 0.35 would allow τ ≈ 0.311. The packing/β₁ ≥ 1 boundary is what pins 5/16, consistent with §6 item 1.

Label these as remarks.

## Independently verified

- **Exact 2-cycle in rationals.**
  - Step 1 terms: 35/51, 36/51, 36/51, so C = 12/17 and r_cs = r_pk = 2/5, d = 3/5.
  - Step 2 terms: 7/10, 8/10, 8/10, so C = 4/5 and r_cs = r_pk = 6/17, d = 11/17.
  - Side conditions:
    - LemA: +1/51 at step 1, and 0 at step 2 (equality, hence the perturbation).
    - Disj: 0.314 and 0.300.
    - β + 2h: 5/3 and 17/10.
    - h < 1/2 holds, and r + d = 1 (packed) at both steps.
- **τ formula.** (1/3 + (5/3)(3/10))/(8/3) = 5/16, and τ(η) = 5/16 + 1.63η.
- **Consistency with the refereed stationary rung.** At β = 1 the binding K² term gives r = 2h/(2 − h) = 1 − 2h, so h = (7 − √33)/4 = 0.3138593.
- **Perturbation margins.** All six recomputed at η = 10⁻⁴, 10⁻⁶ and 10⁻⁸, in three variants (table above). All are strictly positive, and the binding ones are linear in η.
- **Grid search over η-offsets with β₁, β₂ ≥ 1.** Strictly closing parameter sets exist with τ − 5/16 = 2.45·10⁻⁵ at grid step 10⁻⁴.
- **Line-by-line checks:** Lemma 3.1, and the Lemma 4.1 Fourier/MV/Mellin/dyadic bookkeeping (with the corrections in issues 4–5).

Scripts (not kept): exact cycle, three perturbation variants, grid search; η-scaling, stationary consistency, 2-cycle scan.

No machine search for #307 solutions was done.
