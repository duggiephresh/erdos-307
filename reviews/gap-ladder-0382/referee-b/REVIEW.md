# Referee B: the gap ladder under RH, the rung (3 − √5)/2 (2026-12-05)

Independent second referee report (Referee B) on the version of the proof of C91 that already had Referee A's three fixes (`../referee-a/REVIEW.md`). Its first cosmetic note (use u_{n−1} in place of U_{n−1} in the window rule) is applied in `../../../gap-ladder/NOTE.md`; its second (a redundant O-term in the log D_n line) is applied there too. The report is kept as written (plain-text mathematics, LaTeX left as is), apart from the heading line and one sentence about where the result is filed. Section references are to the version reviewed.

**Verdict:** ACCEPT — G^\pm(2 - \varphi + \varepsilon) is PROVED given RH.

I independently re-derived the identities, Lemma A, the matrix recursion with losses, all window/separation margins, the negative-D finish, and the Saffari–Vaughan input. All three fixes from Referee A hold up with no mathematical gap. The acceptance is scoped strictly to the 2 - \varphi + \varepsilon rung; the version's §3 tree (1 - 1/\sqrt{2}) and §4 optimality claims stay INFERRED and are not claimed.

Independent Check-by-Check

Check    Result    Notes
One-step & disjointness    HOLDS    D' = D(x-u), u' = u + u^2/g, and x_1 < u_1 < x_2 < u_2 < \dots are exact once G_n < u_{n-1}.
Lemma A (bad-node count)    HOLDS    J(y) \subset (c+G/2, c+G] has length 7G/16; prime powers on length \le \sqrt{Y} add at most O(\log^2 Y) (at most 1 square, \le 1 per k-th power for k \ge 3), giving a \psi-deficit > G/9. Splitting [Y, 5Y] into 3 dyadic blocks gives \le K Y \log^2 Y / G^2 bad nodes.
Fix 1: Losses in recursion    HOLDS    T = \begin{pmatrix}-1 & 1 \\ -1 & 2\end{pmatrix} has eigenvalues \varphi, -1/\varphi and \varphi-eigenvector (1, \varphi^2) (\gamma/L = 1/\varphi^2 = 2 - \varphi). Initial \varphi-coordinate for (1/2, 1) is a_1 = \varphi/(2\sqrt{5}) \approx 0.3618 > 0. Bootstrapping L_k \le 2^k makes the error bound |e_k| = O((k + \log\log u_0 + \log K')/\log u_0) non-circular, so \sum \varphi^{-k} e_k^{(\varphi)} converges and \log D_n / \log S_n \to 2 - \varphi exactly.
Fix 2: Starting threshold u^*    HOLDS    Upper window margin is \frac{1}{2}L_n - \gamma_{n+1} = \frac{1}{2}\gamma_n + O(e_n), which is L_1/6 at n=1 and tends to (\varphi - 3/2)L_n \approx 0.118 L_n. Separation reduces to L_{n-1} - \gamma_n = \gamma_{n+1} \gg \text{polylog}. All margins grow like \varphi^n, so one u^*(K, K', C) covers every step; greedy stepping pushes u_0 past u^*.
Fix 3: Saffari–Vaughan (1977)    HOLDS    Standard RH additive-interval conversion of Selberg (1943): \int_1^X (\psi(x+h)-\psi(x)-h)^2\,dx \ll hX\log^2(2X/h) uniformly for 0 < h \le X. Caveat (secondhand via Goldston–Yıldırım) is accurately disclosed.
Negative D (G^-)    HOLDS    Demanding goodness for (c-G, c-G/2] at most doubles the bad count (absorbed in K'), and the final prime x \in (u_n - G_{n+1}, u_n - G_{n+1}/2] strictly exceeds x_n \le 2u_{n-1}, preserving disjointness.

Two Cosmetic Notes (Non-Blocking)

1. Tighten U_n vs. u_{n-1} in §2: Defining U_n := u_{n-1}^2/G_n and G_{n+1} := K' u_{n-1}(\log U_n)^{3/2}/G_n (using u_{n-1} rather than U_{n-1}) makes the bad-count cancellation K U_n \log^2 U_n / G_{n+1}^2 = K G_n / (K'^2 \log U_n) exact with zero factor-of-16 slack, and K' \ge \sqrt{8K} suffices directly since \log u_{n-1} < \log U_n.
2. Minor typo in Fix 1's \log D_n line: The note writes \log D_n = \log D_0 + \sum_{k\le n}(\gamma_k + O(\log L_k))\cdot\log u_0. Since \gamma_k = \log G_k / \log u_0 already includes the polylog losses of G_k, the exact inequality is simply \log D_n \le \log D_0 + (\sum_{k\le n}\gamma_k)\log u_0 (no extra O(\log L_k) term needed).
