# Referee reports

Every referee report produced in this project is here, **copied as written**, including the ones that found errors
(file contents unchanged; only their folder moved). Each referee was a separate AI agent asked to re-derive the
work skeptically; none is a human review. The referee's own check scripts and outputs sit next to each report.

| Folder | Refereed work | Claims | Verdict in one line | Errors found |
|---|---|---|---|---|
| `number-rings/` | Number-ring theorems and examples (`number-rings/rings/REPORT.md`) | C4, C15–C19 | Lemma 0, T1, T2, T3 and all examples VERIFIED; T3 not new | Yes: the 2+2 "factorisation" holds only for κ = −1; the T2 corollary must be weakened to products of leading forms; the ℤ[i] family needs Hypothesis H, not a Dickson-type statement |
| `theorem-m/` | Theorem M and corollaries (`analytic/theorem-m/PROOF.md`) | C12 | VERIFIED, nothing false; novelty modest / folklore | Yes, minor: measure constant (4.5·T^{1−η}, Y ≥ 300); η ≥ ε/2 needs L/log Y → ∞; 2ε in Corollary C; the §5(b) optimality remark is not proved by its construction |
| `derivative-density/` | Theorem 1 and its 0.1576 corollary (`derivative-density/DESIGN.md` §5) | C30, C31 | Proof VERIFIED; independent numerics to 10⁹ | Wording only (name Siegel–Walfisz + Brun–Titchmarsh; ineffective constant; Cauchy–Schwarz tail) |
| `derivative-density-extension/` | The extension (`derivative-density/extend/EXTEND.md`) | C32–C36 | 0.22363 VERIFIED; 0.2968 VERIFIED mod Halász; conditional asymptotic VERIFIED; counts reproduced to 10⁹ | Yes: θ > 1/3 bracket is a sketch (GAP) with a slip in A′; constant is 0.4282495 not 0.4282502; two cosmetic errors in the Halász step |
| `related-aso-turan/REVIEW1–3` | Xu–Das–Bera Conjecture 4.1 (augmented Sombor index), proved with the two-zone prover tool | none here (tool validation; see `docs/TOOLS.md`) | REVIEW1: n ≤ 48 and cases (A), (B) verified. **REVIEW2: found a gap in the exchange step** (wrong sufficient condition; an "n ≤ 1000" check tested the wrong form). REVIEW3: no hole in the repaired chain | Yes (REVIEW2). Not a #307 result; included because it is a referee record of a tool listed here. The Lean proof is `AsoTuran.conjecture_4_1` (aso-turan-lean@3d9b73d, PALOMAR-2026-11-28-000044). |

Claims with status PROOF-UNREFEREED have no report here by definition. Items that were "re-checked by the main
session" (for example the unit-square case of C27, the C20 orbit) are not counted as refereed.
