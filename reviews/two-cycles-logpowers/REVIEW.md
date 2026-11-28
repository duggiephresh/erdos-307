# Review of the log-power bounds for 2-cycles (C58, C59)

Date 2026-11-28. Independent review of `two-cycles/LOG_POWERS.md`. Read in full, together with the inputs it uses: `two-cycles/NOTES.md`,
`two-cycles/SHARPER.md` and their reviews. Every step of Lemmas D1, D2, G, S, K and T, Proposition E, Lemma P′ and the assembly was re-derived by hand.
The independent numerics are `ref_rough.py`, output `ref_rough.out`. This is new numpy code, not a rerun of `theta.c`. Run it with
`nice -n 15 python3 -I ref_rough.py` (about 1 min; needs numpy). As in the earlier reviews, the citations of the standard sieve and of Brun–Titchmarsh were
checked for form and hypotheses, not line by line.

The version reviewed carried a gap in Lemma D2 (below) and three slips; the note now contains the fix and the corrections, listed at the end.

## Verdicts

| Item | Verdict |
|---|---|
| Lemma D1 (§3) | **VERIFIED** |
| Lemma D2 (§3, integrality + recursion) | **VERIFIED with a fixable GAP**: D1 is applied to inner instances outside its hypothesis $t'\ge V_0$. The fix costs only a lower-order term and leaves the exponents unchanged (see (i)) |
| Lemma T (§4) | **VERIFIED** (one typo: a missing factor κ in the middle error term, harmless) |
| Lemma K (§2) | **VERIFIED**. All exceptional sets are ≤ (log V)^{−k}, including k = 3 |
| Prop. E (§5) | **VERIFIED** |
| Dyadic window $J_{m,P}$ (§1, item 6) | **VERIFIED**: $\lvert J_{m,P}\rvert<9/(8P)$ for $\sigma(m)>2/3$ |
| Theorem 1, ≪ x(log₃x)²(log₂x)⁹/log²x | **VERIFIED**. The exponents were recomputed and are correct (with Prop. E: (log₃x)³(log₂x)⁸) |
| Theorem 2, ≪ x(log₃x)²(log₂x)¹⁴/log³x | **VERIFIED, conditional on the one-paragraph D2 patch below**. The exponents are correct |
| Numerics (§9) | **REPRODUCED**: 24 cells of Θ/Φ match exactly |
| Novelty | New as far as checked (see the last section) |

**Overall.** Theorem 1 is unconditional and correct as written; the only flaw is a cosmetic constant. Theorem 2 is correct once D2's proof
gets one added sentence for the range $t_*\le t<V_0$. The bound $x(\log x)^{-3}$ and the stated powers of log₂x and log₃x survive.
Hypothesis T is correctly reported as not needed and is not claimed.

## D2 first

**(i) Integrality.** $\delta=1-\frac{d'}{d}\bigl(c+\frac{e'}{e}\bigr)=\frac{2de-d'(2e'+2ce)}{2de}$ with $2c\in\{0,1\}$, so $\delta\in\frac1{2de}\mathbb Z$. Correct.
- $0<\delta\le\kappa'/V'$ therefore gives $de\ge V'/(2\kappa')$.
- $de$ is squarefree with $P^+(de)=s$, so $\vartheta(s)\ge\log(V'/2\kappa')$.
- Using $\kappa'\le V'^{1/8}$ and Rosser–Schoenfeld (Thm 9, $\vartheta(x)<1.01624x$), this gives $s\ge0.86\log V'-O(1)\ge\frac12\log V'$.
- The window $W$ in the pinning step encodes the shell condition exactly, given $\pi_r$. So every prime in $W$ yields a shell pair, and
  $s_0\ge\max(t,\frac12\log V')$ is legitimate.

**(ii) Recursion.** (3.1) and (3.2) re-derived:
- $\delta(\pi)=\delta(\pi_r)-Z/s$ with $Z\in\{Y,X_r\}\le X_m$. Then $1-X^0Y^0=\delta(\pi_r)+Z^0/t\in(0,(\kappa'+2X_m)/t']$.
- So $\pi^0$ lies in the target-1 shell of the instance $(t',t,\kappa'+2X_m,c)$, and $t\le t'(\log t')^2$ holds because $T\le V'(\log V')^2$.
- $NM(t)\le 2\cdot\frac3t\,\mathrm{Sh}_{\rm inner}$. The factor 2, for the side of $t$, is missing in the text; it is a constant.
- The final sum is $\sum_{t\le\frac12\log V'}\frac1t\cdot\frac4{\log V'}\ll\frac{\log_3V'}{\log V'}$, plus $\sum_{t>\frac12\log V'}t^{-2}\ll\frac1{\log V'\log_2V'}$, plus $\varepsilon\sum_t\frac1t\le\varepsilon(\log_2V'+C)$. This matches the stated $B_2$.

**The range $t_*\le t<V_0$. A GAP, fixable, with no change to the exponents.**
- D1 needs $\kappa'X_m\le V'^{1/8}$, which is used only through Lemma S, where $\eta=2X_m\kappa'\le V'^{1/8}$. For the inner instance this means
  $t'\ge V_0:=(2X_m(\kappa'+2X_m))^8$, a polynomial in $\kappa'X_m$.
- D2 as written invokes D1 for every $t\ge t_*=4(\kappa'+2X_m)$, which is below $V_0$.
- Fix: on $t_*\le t<V_0$ use the trivial bound $NM(t)\le 6K^2\log^2V_0/t$, exactly as the text already does for $t<t_*$. The outer s-weight
  is still $\le3(4/\log V'+\varepsilon)$, because the outer Lemma S has the outer $V'$. The added cost is
  $$\ll\log^2V_0\,\log_2V_0\,(1/\log V'+\varepsilon)\ll(\log(\kappa'X_m))^3\,\varepsilon\asymp(\log_4x)^3\,\ell_2/\log V,$$
- This is the same form as the text's own term $C\log^3t_*\,\varepsilon$, with $t_*$ replaced by $V_0$. It is smaller than the main term $B_2\asymp X_m^2\ell_2^4/\log V$ by about
  $X_m^2\ell_2^3/(\log_4x)^3$. So only a power of $\log(\kappa'X_m)$ is lost, on a lower-order term.
- The same remark applies inside D1, where the recursion for $t<V_0$ also needs the trivial bound. It is absorbed the same way, because
  $B_1\ge X_m^2\gg\log^3V_0$.

**Lemma T(iii) keeps target 1. VERIFIED.**
- $1-\sigma(d_1)\tau=\delta_m+\sigma(n)\tau$, with $\tau=c+f(E)<\frac32$ (from $\sigma(m)>\frac23$) and $\sigma(n)\le1/V$. So $\delta$ only grows, it stays $>0$, and it is $\le(\kappa+2)/V$.
- $(E,d_1)=1$ follows from $(E,m)=1$. Also $\sigma(d_1)\le X_m$, and $d_1$, $E$ are $Q$-smooth with $Q=T$.
- The model weights $a_\ell=1/\ell$ and $b_\ell=1/(\ell-2)\le3/\ell$ ($\ell\ge3$, $b_2=0$) satisfy the Setting, with $K$ absolute by Mertens.

**Lemma K's exceptional sets for k = 3. VERIFIED.**
- (a) Markov: $3V\cdot C/(Q\log Q)=C/((\log V)^{k-1}\log Q)\le C(\log V)^{-k}$. The primes $>\sqrt y$ give $O(Vy^{-1/2}L)$.
- (b) Rankin at $u_Q\ge u_1/1.01=39\ell_2^2/1.01$ (for k = 3) gives $e^{-(u/4)\log u+Cu/\log u}\le L^{-10}$.
- (c) There is no small-p term, because $p>P>y^{1/10}$.

## The rest of the §6 checklist, and every dependence on m, κ, V

- **The constant is wrong but harmless.** $\log V\ge L/(w_0u_1)=L/(6k^2(4k+1)\ell_2^3)$ is $L/(216\ell_2^3)$ for k = 2 and $L/(702\ell_2^3)$ for k = 3, not
  $L/(200\ell_2^3)$. It is used only in qualitative places, namely $X_m\kappa\le(\log V)^{1/8}$ and the Prop. E Rankin step $Q^{-1/(2\log L)}\le L^{-10}$, and both
  hold with any such constant.
- $y\ge x^{1/w_0}\ge e^{\sqrt L}$, $V\le V^*(y)$ (since $u_1>10\ell_2/\ell_3$), $Q<y^{1/10}$, and $\log x\le(\log y)^2$ all hold.
- $\log M/\log Q\ge\mu u_1/1.01=3k\ell_2/1.01\ge2k\ell_2$ for $m>x^\mu$. So $\Psi(M,Q)\ll ML^{-k}$.
- **Dependence on m** enters only through $E_m(Q)\le C\ell_2$ (or Prop. E), through $\sigma(m)\in(2/3,X_m]$, and through the coprimality of E. All are uniform.
- **κ and X_m** enter D1 and D2 polynomially and through $\log(X_m\kappa)$. κ = 2 + X_m in Lemma K and κ + 2 in Lemma T. Both are $\ll\log_3x$.
- **The dependence on V** is explicit everywhere: $T\le V(\log V)^2$ in Lemma G and Lemma S, and Case A of Lemma S gives the $\log_2V$.
- **Lemma G** was re-derived: Case A sums $1/\ell$ over $[V'/2,T]$ and gives $\ll\log_2V'/\log V'$, then multiply by $K\log T\le2K\log V'$. **Lemma S** was re-derived as well:
  the counts are $2+4H/\log(2+H)$, and the sub-cases are $w\le V'^{-1/4}$ and $s_0>V'^{3/4}/\eta$. Both are correct.
- **Lemma T typo.** The middle error term should read $\kappa\log_2V/L^k$, since it comes from $\Gamma\le C\kappa\log_2V$. It is lower order.
- **Lemma P′.** $x^{2-\alpha-\beta}=x^{1-\mu}L^{k+1}$ and $\Psi(Cx\log_3x,x^{2\mu})\ll x\log_3x\,L^{-k-1/4}$. The map $b\mapsto a$ is injective. Correct.

## Prop. E

- The pinning is correct. $m'=(d_1k')'r+d_1k'$. For $\ell\mid d$ with $\ell\nmid m$: if $\ell\mid(d_1k')'$ then $\ell\nmid m'$; otherwise $r$ lies in one nonzero class.
- The shell bound depends on $d_1$ only, so $r$ is free.
- Brun–Titchmarsh applies because $Y\ge r>Q\ge d^2$.
- Partial summation over $Q$-rough $k'$ gives $(1+\log(\log X/\log Q))/\log Q$ with $\log X/\log Q\ll\ell_2^3$, hence $\log_3x$.
- The range $d>Q^{1/2}$ is handled by Rankin. $\sum h(d)/\phi(d)<\infty$, and the weights $a_\ell=(\ell-1)/(\ell(\ell-2))\le3/\ell$ satisfy the Setting.
- The primes $\ell>L$ dividing $m'$ cost at most $e$. The net gain, $\ell_2\to\log_3x$, is as stated.

## The dyadic window

- For $p\in(P,2P]$, $\sigma(N_p)=1/(\sigma(m)+1/p)\in J_{m,P}$ with $|J_{m,P}|\le1/(2P\sigma(m)^2)<9/(8P)\le1/(3V^*(2P))$. Correct.
- Lemma 3 of `SHARPER.md` (verified earlier) then applies with $y=2P\ge e^{\sqrt L}$.

## Assembly and exponents (recomputed)

The count per dyadic P is
$\ll\frac{x}{\log P}\bigl[\frac{\ell_2\,\mathrm{Sh}_*}{\log^2Q}+(\log V)^{-k}+\text{lower}\bigr]$, with $\log Q\ge\log V=\log 2P/u_1$.

**k = 2.**
- With $\mathrm{Sh}_*\le B_1\asymp X_m^2\ell_2^2$, this is $x\,\ell_2X_m^2\ell_2^2u_1^2/(\log P)^3$.
- $\sum_{P\ge x^{1/w_0}/2}(\log P)^{-3}\ll(w_0/L)^2$.
- Total: $x X_m^2\ell_2^{3}(u_1w_0)^2/L^2=xX_m^2\ell_2^{3+6}/L^2$.

**k = 3.**
- $\mathrm{Sh}_*\le B_2\asymp X_m^2\ell_2^4/\log V$ gives an extra factor $u_1/\log P$.
- Total: $xX_m^2\ell_2^{5}(u_1w_0)^3/L^3=xX_m^2\ell_2^{14}/L^3$.

**Error terms.**
- The Lemma K term gives $x(u_1w_0)^k/L^k=x\ell_2^{3k}/L^k$. It is smaller for both k.
- The Lemma T terms (i) and (ii) are smaller by a power of log.
- The removed classes cost $\ll xL^{-k}$: b ≤ xL^{−k}, smooth b with $\Psi\ll xe^{-w_0/2}=xL^{-k}$, and Lemma P′.

The stated exponents ℓ₂⁹ and ℓ₂¹⁴, with (log₃x)², are **correct**.

## Citations

- **Halberstam–Richert Thm 2.2** is the Brun-sieve upper bound $S(\mathcal A;\mathfrak P,z)\ll XW(z)$ for $z\le X$, under $\Omega_1$, $\Omega_2(\kappa)$ and $R$. It is used correctly in
  dimension 2 (the pattern sieve of `NOTES.md`) and in dimension 1 for $\Phi(X,z)\ll X/\log z$, $2\le z\le X$. The latter is also classical; Tenenbaum III.6 gives it too.
- Montgomery–Vaughan BT, Tenenbaum III.5 Thm 1 ($\Psi\ll xe^{-u/2}$) and Rosser–Schoenfeld $\vartheta<1.01624x$ are quoted in the forms used.
- No Friedlander or Saias input is used, and none is claimed.

## Numerics

`ref_rough.out` is a fresh numpy sieve for $X\in\{10^6,10^7\}$, $z\in\{10,100,10^3,10^4\}$ and $y\in\{10^4,10^5,10^6\}$.
- All 24 Θ values and all 8 Φ values agree exactly with `two-cycles/theta.out`. For example $\Phi(10^6,10^4)=77270$, with $\Phi/A=1.269$; and $\Theta(10^7;10^3,10^5)=123251$.
- The range $\Phi/A\in[0.96,1.27]$ is confirmed on these cells.
- The $X=10^8$ cells were not recomputed.
- The numerics only illustrate the constant of a classical bound; the proofs do not rely on them.

## Novelty

- The search covered the literature on arithmetic-derivative cycles: Ufnarovski–Åhlander, Cohen–Iannucci (JIS 6) on derived-sequence cycles, Hare (JIS 6), and the Wikipedia survey.
  It found **no** published density bound for $n''=n$. The earlier notes of this repository are the only prior bounds: density zero (`NOTES.md`) and $x(\log_2x)^2/\log x$ (`SHARPER.md`).
- **A log² or log³ saving appears to be new.**
- Amicable numbers have much stronger bounds: Pomerance 1981 gives $x/\exp((\log x)^{1/3})$, and Pomerance 2014/15 gives $x/\exp((\log x)^{1/2})$. Those proofs use the divisor-sum structure of
  $s(n)=\sigma(n)-n$ (smooth parts and the multiplicativity of σ), which has no analogue for $n'$. The comparison is fair.
- The method is classical in its parts: the Erdős–Kátai pinning, an upper-bound sieve and Brun–Titchmarsh. The new elements are the integrality of $\delta$ at target exactly 1 and the D2 recursion.
- The search was limited, with one web query plus the prior reviews' checks, so "new as far as checked" is the right label.

## Edits made to the note after this review

1. D2: the sentence for $t_*\le t<V_0$ (trivial bound $6K^2\log^2V_0/t$) is added, and $V_0=(2X_m(\kappa'+2X_m))^8$ is stated.
2. The factor 2 for the side of $t$ is added to $NM(t)$, in D1 and D2.
3. The constant $200$ is replaced by $6k^2(4k+1)$ (216 for $k=2$, 702 for $k=3$).
4. The missing $\kappa$ in Lemma T's middle term is added (and in the corresponding term of Prop. E and of the assembly).
