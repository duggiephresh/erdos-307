# Reviews of claims

Each review re-derives the work independently and skeptically, including the reviews that found errors. None is a
human review. The check scripts and outputs of each review sit next to it.

| Folder | Refereed work | Claims | Verdict in one line | Errors found |
|---|---|---|---|---|
| `number-rings/` | Number-ring theorems and examples (`number-rings/rings/REPORT.md`) | C4, C15–C19 | Lemma 0, T1, T2, T3 and all examples VERIFIED; T3 not new | Yes: the 2+2 "factorisation" holds only for κ = −1; the T2 corollary must be weakened to products of leading forms; the ℤ[i] family needs Hypothesis H, not a Dickson-type statement |
| `theorem-m/` | Theorem M and corollaries (`analytic/theorem-m/PROOF.md`) | C12 | VERIFIED, nothing false; novelty modest / folklore | Yes, minor: measure constant (4.5·T^{1−η}, Y ≥ 300); η ≥ ε/2 needs L/log Y → ∞; 2ε in Corollary C; the §5(b) optimality remark is not proved by its construction |
| `derivative-density/` | Theorem 1 and its 0.1576 corollary (`derivative-density/DESIGN.md` §5) | C30, C31 | Proof VERIFIED; independent numerics to 10⁹ | Wording only (name Siegel–Walfisz + Brun–Titchmarsh; ineffective constant; Cauchy–Schwarz tail) |
| `derivative-density-extension/` | The extension (`derivative-density/extend/EXTEND.md`) | C32–C36 | 0.22363 VERIFIED; 0.2968 VERIFIED mod Halász; conditional asymptotic VERIFIED; counts reproduced to 10⁹ | Yes: θ > 1/3 bracket is a sketch (GAP) with a slip in A′; constant is 0.4282495 not 0.4282502; two cosmetic errors in the Halász step |
| `derivative-density-push/` | Upper density, prime values of n′, 2-adic lemma, triple density (`derivative-density/push/NOTES.md`) | C42–C47 | Theorem U, Ω(n′) ≤ 4 and ≤ 2, the upper bound for P(X) and the 2-adic lemma VERIFIED; the constant-1 count is VERIFIED as a heuristic; the triple constant is a GAP | Yes: one omitted sentence in the P(X) bound; the triple constant rests on an unproved uniformity and the ℓ = 3 data have not converged |
| `derivative-density-collision/` | Collision bounds (`derivative-density/collision/NOTES.md`) | C48–C51 | The naive collision hypothesis is FALSE (VERIFIED); the dyadic repair VERIFIED as a conditional; Theorem R VERIFIED for squarefree m′; Theorem C is a GAP as stated | Yes: Theorem C needs its hypothesis for all moduli; a harmless slip in the completion lemma |
| `two-cycles/` | Density zero for 2-cycles of the arithmetic derivative (`two-cycles/NOTES.md`) | C52 | Reduction, Key Lemma, assembly and the theorem VERIFIED (sieve citations checked for form, not line by line); numerics consistent at small scale | Nits only: the (1.1) width bound is not optimal; a lemma number in the test file; the hypotheses of Halberstam–Richert Thm 2.2 to be spelled out |
| `related-aso-turan/REVIEW1–3` | Xu–Das–Bera Conjecture 4.1 (augmented Sombor index), proved by an exact rewrite plus an interval-checked tail | none here (tool validation; see `docs/TOOLS.md`) | REVIEW1: n ≤ 48 and cases (A), (B) verified. **REVIEW2: found a gap in the exchange step** (wrong sufficient condition; an "n ≤ 1000" check tested the wrong form). REVIEW3: no hole in the repaired chain | Yes (REVIEW2). Not a #307 result; included as a mathematical review. The Lean proof is `AsoTuran.conjecture_4_1` (aso-turan-lean@3d9b73d, PALOMAR-2026-11-28-000044). |

Claims with status PROOF-UNREFEREED have no review here by definition. Items re-checked by the author (for example
the unit-square case of C27, the C20 orbit) are not counted as refereed.
