# Referee 2: addendum to REVIEW.md (written after reading Referee 1's report)

> Editor's note. The report as written, anonymised (the referees are numbered 1–4), with details of how the work was
> organised removed; every finding and verdict is kept. File names and line numbers refer to the drafts that were reviewed, which
> are not reproduced. The results, with all repairs applied, are in `two-cycles/support-count/NOTE.md` (claim C81).

REVIEW.md is unchanged since I finished it. **The verdict is still VERIFIED.** This file overrides it only on the points below.

1. **Comparison with the first review.** I read Referee 1's report (`../referee-1/REVIEW.md`) lines 1–90 and searched the rest for
   "separat", "packing", "code" and "△". The proof there (§1) agrees with mine on every step, constant and condition. In what I
   read and searched, I didn't find Lemma S, Theorem R or the sharpness model in §2.1.
2. **9,055 vs 9,054 (repair 3): resolved.** The first review's check C includes the empty pair (∅, ∅), which isn't a solution.
   - Exact arithmetic gives 9,055 two-sided balanced pairs with that pair and 9,054 without it. The floating-point test picks
     exactly the same pairs as the exact test.
   - Minimal repair to the draft note, line 53: "9,054 ordered disjoint pairs of nonempty sets with |θ(P) − θ(Q)| ≤ log X". Or keep
     9,055 and say that it includes (∅, ∅).
   - That check uses the two-sided balance, which every solution satisfies by symmetry. The proof uses only one side, and
     REVIEW.md check B tests all 91,053 such pairs.
   - This comparison was an unsaved inline script. Removing (∅, ∅) gives check B's saved count of 9,054.
3. **Correct line numbers in the draft note, for REVIEW.md §3.** The line numbers there are wrong for repair 1, and incomplete for
   repairs 2–4:
   - Repair 1 ("Where this argument stops"): lines **49–51**.
   - Repair 2 (the GRH bound): lines **44–47**.
   - Repair 3 (the 9,055 check): lines **53–54**.
   - Repair 4 ("with floating-point logs"): lines **54–55**.
4. **Typo:** in REVIEW.md §3, repair 1, "unreferred" should be "unrefereed".
5. **Status.** This is the second review that the draft note (lines 3–4) says is still owed. It covers the 1.8898 theorem. It doesn't
   referee Lemma S, Theorem R or the 1.479 bound, because I'm their author. They need a different referee.
