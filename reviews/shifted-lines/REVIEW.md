# Review of the lines n′ = n + c: structure, Jacobi law and the x^{3/5} count (C66)

Date 2026-11-28. Independent review of `two-cycles/SHIFTED_LINES.md`. Every step was checked line by line and re-derived; an independent scan was run, and the primary sources were read where reachable
(Ufnarovski–Åhlander 2003; Luca–Pomerance–Shparlinski; Kovič 2012; Grau–Oller-Marcén–Sadornil 2021; Bonfioli's paper). Scripts in this directory: `myscan.c` (an independent scanner), `checks.py` (constants and data), `jac.py` (Jacobi law via sympy), `my_nt.txt` (its output).

## Verdicts

| # | Item | Math | Novelty |
|---|---|---|---|
| 1 | Structure (Thm A, Prop B, E_{±1}) | VERIFIED | KNOWN-ADJACENT: prior treatments exist (Ufnarovski–Åhlander; Grau–Oller-Marcén–Sadornil 2021; Bonfioli prop:lines); see §1 and §5 |
| 2 | Theorem D, x^{3/5+o(1)} | VERIFIED (one cosmetic inequality) | Plausibly new, modest. Beats Bonfioli prop:lines; no prior x^{3/5} found |
| 3 | Laws (Jacobi, parity, mass bound) | VERIFIED | Mostly prior art (Bonfioli, Kovič). The general-c Jacobi form was not found stated |
| 4 | Data | VERIFIED (independent rescan identical) | n/a |

## 1. Structure: VERIFIED
- **A(1) and A(2).** Write n = ℓ^e m. Then n′ = ℓ^{e−1}(em + ℓm′).
  - If ℓ ∤ e, then v_ℓ(n′) = e−1 and v_ℓ(c) = v_ℓ(n′ − n) = e−1.
  - If ℓ | e, then e ≥ ℓ, so ℓ^ℓ | n. Writing n = ℓ^ℓ r gives n′ − n = ℓ^ℓ r′, so r′ = c/ℓ^ℓ holds automatically.
  - Hence n = rad(n)·gcd(n, c) and v_ℓ(c) ≤ ℓ−2. Correct. This matches UÅ Thm 4 (n = p^p m ⇒ n′ = p^p(m + m′)), Thm 5 (0 < k < p ⇒ p^{k−1} ∥ n′) and Thm 6 (n′ = n ⇔ n = p^p), all read in the UÅ PDF.
- **A(3) and A(4).** Correct. Infinitely many trivial solutions occur iff c/p^p = 1 for some p. Otherwise r is composite and Barbeau's r′ ≥ 2√r caps r. The trivial family for c = p^p includes p^{p+1}, as stated.
- **E_1 and E_{−1}.** E_1 = squarefree n with Σ1/p = 1 + 1/n, i.e. Giuga numbers of value 1. E_{−1} = {1} ∪ PPN, with 2 ∈ PPN (A054377 starts at 2). Both correct. The data match: E_1 ∩ [1, 2·10^8] = {30, 858, 1722, 66198} and E_{−1} = {1, 2, 6, 42, 1806, 47058}.
- **"Even c ⇒ n odd" and "c = p^p ⇒ non-trivial n squarefree, p ∤ n".** Both correct.
- **Prop B.**
  - (1) q(m′ − m) = c − m, and m′ = m forces m = r^r. Correct.
  - (2) (Aq1 + M)(Aq2 + M) = M² + Ac. The cases A = 0 and N = 0 are both excluded correctly: N = 0 gives (Mq1)′ = Mq1.
  - (3) Hence there are no non-trivial one- or two-prime families. Correct.
- **Novelty.**
  - Thm A is a five-line consequence of UÅ Thm 5.
  - **Grau–Oller-Marcén–Sadornil, "On μ-Sondow numbers"** (arXiv:2111.14211; Acta Math. Hungar. 168 (2022)), Prop. 5, proves the same valuation identity ν_p(n) = ν_p(μ) + 1, with n/gcd(n, μ) squarefree, for the congruence class S_μ.
    - Caution: non-trivial E_c is not contained in S_{−c} once gcd(n, c) > 1. At ℓ | c, E_c gives e·(n/ℓ) ≡ c (mod ℓ^e) with 2 ≤ e ≤ ℓ−1, which is not the S_{−c} condition. So the results are parallel, not one containing the other.
  - Their S_μ quotient-one slice is exactly squarefree n′ = n − μ. Their Conjecture 1(ii) is non-emptiness of these lines.
  - Bonfioli treats the lines n′ = eN + c explicitly:
    - prop:lines: the "determined slot" p = (c − M)/(M′ − eM), i.e. Prop B(1) for squarefree n.
    - prop:lineanatomy.
    - prop:gap / cor:gos.
  - 
## 2. Theorem D: VERIFIED
- **Setup.**
  - b = Π{q | n, q ∤ c} and n/b = gcd·rad(gcd) ≤ c². Correct.
  - b ≥ X/(2c²) ≥ X^{4/5} needs only c² ≤ X^{1/5}/2. Since c² ≤ x^{1/10} ≤ X^{1/6}, this holds with room to spare.
  - (Cosmetic slip: at X = x^{3/5}, x^{1/20} = X^{1/12}, so "≤ X^{1/12}/√2" is not literally true. It is also not what is needed. Harmless.)
- **ω(b) = 1.** m = n/b ≤ c² pins n by B(1), giving ≤ c² ≤ x^{1/10} values overall. Correct.
- **Case I.** q1q2 ≥ X^{2/5}, so M ≤ X^{3/5}, and each M gives ≤ 2τ(|N|) values of n. Here 0 < |N| ≤ X^{6/5} + |c|·M log M ≤ X³, so τ ≤ exp(O(log X / log log X)). Correct.
- **Case II.** q2 < X^{1/5}, b/q1 ≥ X^{2/5}, and the greedy partial product e lands in [X^{2/5}, X^{3/5}). n lies in one class mod e² (Prop C(1) plus CRT), so there are ≤ X/e² + 1 values per e. The sum is ≤ ~2X^{3/5}. Overcounting is harmless. Correct.
- **Uniformity in c.** c enters only through b ≥ X^{4/5}, |N| ≤ X³ and the c² term. All of these hold uniformly. In fact the argument tolerates |c| up to about x^{3/50}, so x^{1/20} is conservative. The O-constant is absolute. Correct.
- **Comparison with LPS** (read from Pomerance's PDF, IJMM, received 2007, revised 2008):
  - LPS's "Giuga numbers" are counterexamples to Giuga's conjecture, defined by p²(p−1) | n − p, hence Carmichael.
  - They prove #G(x) = O(x^{1/2}/(log x)²) using residue classes mod d²λ(d).
  - They remark that weak Giuga numbers (p² | n − p, i.e. A007850) are easily O(x^{2/3}).
  - Tipu's bound O(x^{1/2} log x) is for the same counterexample set.
  - So the note's naming-trap remark is VERIFIED, as is the claim that the √x argument does not transfer.
- **Novelty.** For e = 1 this improves Bonfioli prop:lines (X/(log X)^{(1+o(1))log₃X}, squarefree only) to X^{3/5+o(1)}, with non-squarefree n included. It beats LPS's "easy x^{2/3}" by using the exact equation. My search was limited (one web search, no MathSciNet) and found no prior x^{3/5}. I rate it plausibly new but modest.

## 3. Laws: VERIFIED
- **C(1).** n′ ≡ n/q (mod q) and n′ ≡ c (mod q). Correct.
- **C(2), Jacobi law.**
  - For q | b_o: b_o/q ≡ c·u^{−1} (mod q), with u = (n/b)·2^{[2|b]}, which is a unit mod q.
  - Π_{x≠y}(y/x) = (−1)^{C(A,2)} by quadratic reciprocity. Hence (−1)^{A(A−1)/2} = (cu/b_o). Correct for every c ≠ 0, including negative c and b even.
  - Data: 998/998, checked independently with sympy (`jac.py`).
- **C(3), mod 8.** I re-derived it independently, without K1 T2:
  - q^{−1} ≡ q (mod 8) gives Σq ≡ 1 + cn.
  - n = s·5^{a3+a5}, so n − s ≡ 4(a3 + a5).
  - These give exactly ω ≡ 1 + (c−1)n + 2A + s (mod 8), and hence ω ≡ c + 1 (mod 2). Correct. Data: 157/157.
- **C(4).** n′ ≡ Ω (mod 2) for odd n. Correct for any odd n ∈ E_c, trivial or not.
- **Mass bound, recomputed.**
  - Σ_{first 8 odd primes} 1/q = 0.998956 < 1, and the 9-prime sum is 1.0334.
  - 3·5·7·11·13·17·19·23·29 = **3,234,846,615**. VERIFIED.
  - For c = 2^k every non-trivial n is odd and coprime to c, so the E_{2^k} claim follows. The data agree: no c = 2^k (k ≠ 2, k ≤ 8) has a non-trivial solution up to 2·10^8.
- **Novelty.**
  - C(1) is Bonfioli prop:lineanatomy(a), "pinning".
  - The mod-8 law is Bonfioli prop:mod8 (m·m′ ≡ S(m), Lean) applied to the line.
  - The parity law is his prop:parityfloor.
  - ω ≥ 9 and n > 3·5·…·29 are word for word Kovič 2012 Prop. 29 (for (a/b)′ = p²), and they are classical for odd Giuga numbers.
  - The Jacobi law for general c was not found in that form. It is new as a statement but routine.

## 4. Data: VERIFIED
- 172871510 = 2·5·7²·71·4969, and n′ − n = 7. It is non-trivial and fits the rad·gcd form (7² with v_7(7) = 1).
- An independent scanner was written, `myscan.c`, with a different derivative routine. Its triviality test is "p^p | n for some p", not the r′-test of the note, so agreement also confirms Thm A(1) on this range. Over n ≤ 2·10^8, 0 < |c| ≤ 300 it gave **1,027 lines, byte-identical after sorting** to ec_nt_200M_300.txt.
- On all 1,027 rows I checked n′ − n = c, the absence of p^p factors, the form n = rad·gcd, and v_ℓ(n) = v_ℓ(c) + 1 ≤ ℓ − 1. There were 0 failures. 357 rows are non-squarefree; 299 have c > 0 and 728 have c < 0. All match the note's description of the data. Ω-parity holds on all odd rows.

## 5. Novelty summary
- The mathematics is correct throughout. No false mathematical statement was found.
- Prior art that must be credited:
  - Grau–Oller-Marcén–Sadornil 2021 (μ-Sondow numbers; its Prop. 5 parallels Theorem A) and Bonfioli prop:lines, prop:lineanatomy and prop:gap treat these lines. Prop. B(1) and C(1) are in Bonfioli.
  - Kovič 2012 Prop. 29 holds the 3·5·…·29 / ω ≥ 9 constant.
- What survives as possibly new:
  - Theorem D's x^{3/5+o(1)}, uniform in c.
  - The general-c Jacobi law, as a statement (routine).
  - The explicit rad·gcd form for E_c, which is folklore level.
