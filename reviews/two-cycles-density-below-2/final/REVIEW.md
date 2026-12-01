# Final referee report on the second version of the proof of C80

Independent final referee report, 2026-11-30. I read the second version of the proof, both earlier reports (Referee A,
`../referee-a/REVIEW.md`, items Q1-Q4; Referee B, `../referee-b/REVIEW.md`, items E1-E6) and the source check
(`../source-check/SOURCE_WB.md`). Toy checks: `checks_v2.py` -> `checks_v2.out` (stdlib, 1 thread, under 1 minute).
Line numbers refer to the version reviewed; section numbers are those of the published note (`../../../two-cycles/density-below-2/NOTE.md`),
in which W1-W3 below have been applied.

## Verdicts

| Part | Verdict |
|---|---|
| **Lemma Q (sec. 2)** | **VERIFIED**, given the type-1 bound from Bombieri 1966 **Theorem 5** (P^1 case; CITED, primary text not read, see the source check). I re-derived 2.3(iii)-(vii) with the explicit constants and found no gap. There are two wording slips (W2, W3 below); in each case the written justification is wrong or incomplete but the stated inequality is true. |
| **Theorem 2** | **VERIFIED** given the CITED inputs (WINDOW Lemma 1.1 and §4, SUBEXP Lemma 1, BASE Lemma 2(b), FREE_WINDOWS Lemma F, Theorem V H-cases, the Ψ bound, Bombieri Thm 5). One wrong one-line justification in row N (W1): the stated hypothesis d <= N^Lambda is true, but the displayed chain proving it is false. |

No fatal error. Nothing below changes any exponent of the result. The result is asymptotic only: K = 6*Lambda + 4 is about 350 at c = 1.9, so K0 is about 2^374 (checks_v2.out item 5).

## 1. Fix-by-fix table

| Item | Fixed? | Notes |
|---|---|---|
| E1 (N := N_i) | **Yes** | N = min N_i is fixed. The Claim is pointwise for an interval of N_0 in [N, 2N), and I_i is split into such pieces ("Splitting", lines 214-216). q' > N^{delta/2} depends only on h, so rad(q') >= N^{delta/4} holds with the same N everywhere. Summing the pieces gives |S_i(h)| <= N_i N^{-eta}. Correct. |
| E2 (upper bound on k) | **Yes** | k <= N^{1/8} is in the statement. It is used only in 2.2: (1 + N^{-1/4})^k <= e^{N^{-1/8}} <= 2. It holds in the application, since k = O(L^{c'}) and N >= e^{S/(2c)}. No threshold in 2.3 depends on k. |
| E3 = Q1 (false VdC display) | **Yes** | I re-derived (VdC) line by line (sec. 2 below). Toy check: max lhs/rhs = 0.50 over 3000 random and extremal F (item 1). |
| E4 (completion "+1" summed over e') | **Yes** | Display (C) carries 4 G' log N E_{2^K}. In case (A): G' q*^{1/2} log N / N' <= 2 log N N^{-7delta/8}. For a type-2 l* this uses q*^{1/2} = l* <= N^{1-delta}. In case (B) it is <= 2 N^{-1/2+delta}. Both are absorbed. No new problem. |
| E5 = Q2 (constants; K0 depends on eps; 4^K) | **Yes** | One exponent eta = eps delta/2^{K+8} is used throughout, and K0 = 2^{K+9} c(2lambda+2M+c)/eps. The arithmetic k eta log N >= (2lambda+2M+c)S is exact (item 5). The 5^K CRT factor is correct: P(t_i = v mod g) <= 1/g + 1/(H_i - 1) <= 5/g because g < N^{delta/2} <= 4(H_i - 1). Toy check: max Pr/bound = 0.03 (item 4). Replacing the referee's 4^K by 5^K is harmless: 5^K is a constant absorbed by N^{-7delta/64}. |
| E6 (row T) | **Yes** | Y = r_1...r_{k-1} m', m' <= y_T = X0 x / prod_{i<k} R_i, and P^+(m') <= 2R_k <= 2e^{S/(2c)}. Psi is monotone in its second argument, and prod_{i<k} R_i cancels. With log y_T = L - O(k(MS+1)) = L(1 - o(1)), u = 2cL/S (1 - o(1)) and log u = (1/2)log L - O(log log L), we get u log u = (c - o(1))S. Correct, and uniform for tiny kappa. 2^k X0 = e^{O(L^{c'})} = e^{o(S)}. |
| Q3 (Holder chain; "+1" terms) | **Yes** | Both are written out, and I re-derived both (sec. 2). C_K = 16 is correct and uniform in K'. |
| Q4 (Weil-Bombieri) | **CITED, uses match** | See sec. 3. **Cite Bombieri 1966, Theorem 5 (P^1, g = 0): \|S\| <= (\|P\| + deg f - 2) sqrt(l), plus 1 when infinity is not a pole.** Do not cite Theorem 6 or the single-pole Corollary 2.6. v2 line 32 and line 330 give no theorem number; add "Theorem 5". |
| Question put to the referee: is a' a unit mod l? | **Yes, guaranteed. No separate case is needed.** | h = (d^2/q')h' with (h', q') = 1 by the definition of the reduced modulus (line 183). So a := h' is a unit mod q' (line 217). In (i), a -> a*ebar with e \| d_in, and d_in is coprime to q', so this is still a unit. Conjugation (the +- sign) keeps it a unit. By CRT, a_l is a times the inverse of q'/l^{e_l} mod l^{e_l}, which is a unit. So l \| a_l never happens for l \| q*. This is what gives the simple pole at 0 with residue +-a_l != 0 (type 1) and P(0) = -a_l prod tau_eps^2 != 0 (type 2). The case l \| h' is the case where l does not divide q' at all (l is inactive). It is handled by the Mobius step (i) or by sec. 2.2, not as a degenerate case. **Recommend one sentence in 2.3(v): "a_l is a unit mod l because (h', q') = 1."** |
| Line 72 o(1/S) -> O(1/S); near-miss 4X0L/Z; pin (4X0^2+2)L/Z | **Yes** | Applied (lines 100, 119, 127). |

## 2. Independent re-derivation of 2.3(iii)-(vii) (RE-DERIVED by hand unless marked)

- **(ii) Blocks.** In case (B) every active prime is < N^{delta/4}, so the greedy product first reaches [N^{delta/4}, N^{delta/2}). A small-prime block stops below N^{(1-delta)/2} * N^{(1-delta)/2}, so every annihilated block is <= N^{1-delta}. That gives H_(i) >= N^{delta/2}/2 and H_(i) B_(i) <= N^{1-delta/2} <= N' (large N). r <= 2Lambda/(1-delta) + 1 <= 3Lambda + 1, so K' <= 2r <= K. (Cosmetic: K = 6Lambda + 4 need not be an integer. It is used only as an upper bound for K', so this is harmless.)
- **(iii) (VdC).** Steps 1-5 are correct. The m-range for the averaged sum has at most N' + (H-1)B <= 2N' points. Expanding gives sum_{|t|<H}(H - |t|)U_t <= H(N' + 2 sum_{t>=1}|U_t|). The normalised form uses (1/H) sum <= (1/(H-1)) sum = E_t.
- **(iii) Iteration.** Supports shrink, so the length stays <= N' and |F^(i)| <= 1. The sum of F^(i) is U_{t_i} for F^(i-1), so x_{i-1}^2 <= 2/H_(i) + 4E_{t_i} x_i. With p_i = 2^{K'-i}, (u+v)^p <= 2^{p-1}(u^p + v^p) and Jensen give b_{i-1}^{2p} <= 8^p max(h0^{-1}, b_i)^p, which is better than the stated 2*8^p. Either way, b_{i-1} <= 4 max(h0^{-1}, b_i)^{1/2} (scan: 0 violations, item 2b). The constants follow C_{j+1} = 4 C_j^{1/2} with C_0 = 1. This increases to the fixed point 16 and never exceeds it. Since m <= 1 we have m^{2^{-j}} >= m >= h0^{-1}, so each max is attained by the C_j term. So **C_K = 16** holds uniformly.
- **Postnikov.** The inverse of (m + s) mod l^2 is mbar - s mbar^2 when l \| s, so each l^2-factor becomes periodic mod l after one 0-mod-l step and dies at the second. Multiplicative differencing distributes over products and commutes. So shifts from other blocks (not 0 mod l) do not interfere. Indicators at D_ann primes survive as W_t.
- **(iv) Completion.** The Mobius expansion of W_t is correct, with \|Bad_l\| <= 2^{K'}. The tail e' > G' is bounded by (T) with A = 2^K. The bound (1/q*) sum_{y != 0} q*/(2\|y\|) <= 1 + log q* is correct. Under z = beta + e'x the Fourier coefficient is Kc(y ebar') up to a unimodular factor, so its maximum is independent of beta and e'. Summing the "+1" terms gives G' E_{2^K}, as written.
- **(v) Type 2.** Stationary phase mod l^2 is correct. P(0) = -a_l prod_{eps != 0} tau_eps^2 != 0 needs non-degeneracy and a_l a unit (see the table). Signed collisions tau_eps = tau_eps' do not matter, because only the pole at 0 is used. So #roots <= 2^{K'+1}.
- **(v) Degenerate l.** The trivial bound is l^{e_l}, and Pi(t) <= prod_deg l.
- **(vi) Case (A).** P(l* \| sum_E s_j) <= 1/l* + 1/(H-1). Union over 2^{K'} sets E. Non-degenerate t: x_{K'} <= 2N^{-eps delta/128} + (log N)^{2^K} 2^{K+2}(N^{-delta/8} + 8 log N N^{-7delta/8}). This is within the stated 2^{K+5}(log N)^{2^K+1} N^{-delta/8}. Final bound 3N^{-eps delta/128}, since eps/128 < 1/16 and (log N)^{O(2^K)} <= N^{delta/16} once delta log N >= (log N)^eps.
- **(vi) Case (B).** For each assignment l -> E_l, the event is a CRT product of nonzero linear forms (the coefficients B_(i) are units mod l), so its fraction is 1/g. Near-uniformity gives the factor 5^{K'}. The bound prod_{deg} l <= sum_{g\|B*} g 1[all l\|g degenerate] then gives E Pi <= 5^K(1 + 2^K)^{omega(B*)}. omega(B*) <= 2 delta log N/(eps log log N) uses log log B* >= (eps/2) log log N. The max over y is taken pointwise in t before E_t, so there is no swap. Final bound 3N^{-eps delta/128}, with margin N^{-(7/64 - eps/128)delta}.
- **K' = 0.** There are no shifts and Kc is a Kloosterman-type sum, so the bounds still hold.
- **(vii) Assembly.** x^{2^{-K'}} <= x^{2^{-K}} for x < 1, and 16 * 3^{2^{-K}} <= 48. sum_e N'_e <= N_0 E_1 + G_0 with E_1 <= log N. 144 log N <= N^{eps delta/2^{K+8}} because eps delta log N/2^{K+8} >= eps (log N)^eps/2^{K+8}. So the Claim holds with eta = eps delta/2^{K+8}.
- **2.4.** d^{-2} * #h <= 1, which gives prod N_i N^{-k eta}. There is no C^k loss.
- **Uniformity.** Every "large N" threshold depends only on (K, eps), and so only on (Lambda, eps). None depends on delta (only via delta log N >= (log N)^eps) or on k (only k <= N^{1/8}, in 2.2). The saving beats every loss as delta -> 0 and k -> infinity.
- **Hypotheses in sec. 1.** delta = L^{-c'} >= (log N)^{-1+eps} needs c' < (1+2c')/4, that is c' < 1/2. delta log N >= L^{1/2-c'+o(1)} >= (2MS)^eps = L^{(1-2c')/4+o(1)}. k = O(L^{c'}) <= N^{1/8}. delta <= 1/4. Every prime of d is <= T = N^{1-delta}. d <= N^Lambda: see W1. In the Thin row d <= e^{lambda S} <= N^{2c^2} <= N^Lambda. kappa in [1/(2c), M + o(1)] gives log N in [S/(2c), (M + o(1))S].
- **Sec. 1 re-read.** Rows N and Thin use the new constants consistently: e^{-(2lambda+2M+c)S} from 2.4, and #d * e^{-(2lambda+2M+c)S} <= e^{-(lambda+M-1+c)S}. The Thin row needs D e^{-(2lambda+2M+c)S} <= D^{-1} e^{-(2M+c)S}. (P1)-(P3) are consistent. The shell count, near-miss, pin, Credit lemma and AM-GM are unchanged from v1, which both referees verified, and I re-checked the exponents.

## 3. Weil-Bombieri uses (CITED: Bombieri 1966 Thm 5; checked only that the use matches the standard statement)

- The sum is over z in F_l minus the poles, with the canonical additive character e(./l). f = a_l Phi_l(z) + y_l z is in F_l(z), and there is no multiplicative character. This matches Theorem 5 on P^1.
- **Poles.** f has at most 2^{K'} simple finite poles, all F_l-rational, plus a simple pole at infinity when y_l != 0. So (|P| + deg f - 2) <= 2^{K'+1}. When y_l = 0, infinity is not a pole and the bound picks up +1.
- **Excluded points.** Signed collisions can cancel a pole, and the sum still excludes those points, which costs at most 2^{K'} more. So |Kc_l| <= 2^{K'+1} sqrt(l) + 2^{K'} + 1 <= 2^{K+2} sqrt(l). The proof does not mention either correction, but its factor-2 slack covers both. **Recommend one sentence.**
- **Non-Artin-Schreier.** f has a simple pole at 0 with residue +-a_l != 0, a unit. Poles of g^l - g have orders divisible by l >= 2, so f is not of that form.
- **Toy check (item 3, K' = 3, with forced pole collisions).** Type-1 max |Kc_l|/(2^{K'+2} sqrt l) = 0.075 for l < 60. Type-2 max |Kc_l|/(2^{K'+1} l) = 0.18 for l < 24.

## 4. Remaining errors (exact locations); none fatal

- **W1 (line 86, row N).** "d <= e^{(lambda+M+1)S} <= N^Lambda" is false as written when kappa_Y is near 1/(2c): N^Lambda >= e^{(c+M)S} < e^{(lambda+M+1)S}. Correct justification: d <= T_Y D <= N e^{lambda S} <= N^{1+2c lambda}, and Lambda = 2c(c+M) >= 1 + 2c^2. The hypothesis holds. (The count #d <= e^{(lambda+M+1)S} on line 88 is fine.)
- **W2 (line 300, 2.3(iv)).** "omega(d) <= 2 log d/log log d" is meaningless for small d. Use omega(d) <= 2Lambda log N/log log N, which holds for every d <= N^Lambda and large N. The displayed bound is unchanged.
- **W3 (2.3(v), lines 318-334).** It does not say that a_l is a unit (true; see the table), the +1 for y_l = 0, or the cancelled-pole exclusions. These are absorbed by the slack. Add "Theorem 5" to the citation.
- (Cosmetic) K is not necessarily an integer. 2.3(iii) has 2 * 8^p where 8^p suffices.

## 5. Provenance labels

- **RE-DERIVED (by hand):** E1-E6 and Q1-Q3 fixes; 2.2; 2.3(i) Rankin tails (T) and E_A; (ii)-(vii); 2.4; the a_l-unit question; the application hypotheses and (P1)-(P3); row T and row N; the constant arithmetic for K0.
- **CHECKED NUMERICALLY (toy, checks_v2.out):** the (VdC) inequality; the Holder step constant and the limit 16; type-1 and type-2 complete sums at K' = 3, including pole collisions; case-(B) CRT degeneracy probability against (2^{K'})^omega 5^{K'}/g; the K0 arithmetic; the W1 inequality. **These do not show** anything about delta -> 0, k -> infinity, (log N)^{2^K} <= N^{delta/16}, or S-scale asymptotics. Those rest on the analytic arguments above. The toy l is < 60 and K' = 3, while the proof has K ~ 350.
- **CITED, not re-checked:** Bombieri 1966 Theorem 5 (primary text not read; see the source check); WINDOW Lemma 1.1 and §4, SUBEXP Lemma 1, BASE Lemma 2(b), FREE_WINDOWS Lemma F, Theorem V H-cases, the Ψ bound. The shell count, near-miss, pin and Credit lemma are carried over from v1, where two referees verified them. I re-checked their exponents but not their full proofs.
