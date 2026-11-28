# Review of Theorem E′ (C63, numbers for 10^60 to 10^300)

Date 2026-11-28.

Scope: `two-cycles/EFFECTIVE.md`, `two-cycles/effective2.py`, `two-cycles/psirec.py`, `two-cycles/effective2.out`, `two-cycles/test_psirec.py`, `two-cycles/t3.py`.
Independent code, written from the mathematics and not from the driver scripts: `lemS_ref.py` (Lemma S), `indep_eval.py`
(the whole bound), `test_lemS.py` (exhaustive tests). Outputs: `indep_{60,80,100,150,200,300}.out`, `indep_{100,200}_fallback.out`,
`test_lemS.out`.

## Verdict

**VERIFIED. No error found that changes any claimed number.** All six bounds reproduce independently, with
outward rounding, to within 0.01 decades. Every recomputed number is at or below the driver's.

| x | driver | recomputation (upper end) | certified (rounded outward) | uncovered pairs (exact test) |
|---|---|---|---|---|
| 10^60 | 58.119 | 58.1130 | **N ≤ 10^58.12** | 3 (patched) |
| 10^80 | 77.151 | 77.1453 | **N ≤ 10^77.15** | 1 (patched) |
| 10^100 | 96.292 | 96.2856 | **N ≤ 10^96.29** | 0 |
| 10^150 | 144.296 | 144.2900 | **N ≤ 10^144.29** | 385 (patched) |
| 10^200 | 192.589 | 192.5832 | **N ≤ 10^192.59** | 0 |
| 10^300 | 289.653 | 289.6473 | **N ≤ 10^289.65** | 0 |

The certified values use the driver's parameters $(t_0,t_0',\theta,\varphi,c_a,c_b)$, which were taken as given and not
re-optimised. The term-by-term values agree too. At 10^200: SmB 184.999, SmA 185.307, Count 1 190.269, Count 2 192.278.
The driver has 185.01, 185.31, 190.27 and 192.28. The recomputed values are about 0.006 decades lower because the independent Lemma S recursion
leaves out the $hG_0$ cell (see 2 below).

## 1. The four gains

**(1) Smooth cofactors: VERIFIED.** $b=mp$ with $p=P^+(b)\in(P,2P]$. So $m<x/P$, $m$ is squarefree, every prime of $m$ is
$<p\le2P$, and $\sigma(m)=\sigma(b)-1/p>1-1/P$. The Chernoff step $\#\{\sigma\ge s_0\}\le e^{-\lambda s_0}F$ is valid for
$\lambda\ge0$. On the $a$ side, $k<a/R\le x s_{q+1}/R$ and $\sigma(k)=1/\sigma(b)-1/r\ge1/s_{q+1}-1/R$ on the bucket
$\sigma(b)\in(s_q,s_{q+1}]$. Each cycle lies in exactly one bucket, so $M_2=\sum_q$ is legitimate, and $S$ does not depend on $q$.
The smooth parts $\mathrm{Sm}_b$ and $\mathrm{Sm}_a$ are right, and so is the three-way split $p\le z$ / $r\le z'$ / both large.
In the code, the $y$-grid always has $y=2^s\ge2^{i+1}$ (asserted in the independent code).

**(2) Lemma S: VERIFIED as an upper bound, grid discretisation included.**
- Re-derivation. $\sum_{n\le t}w(n)\log n=F(t)\log t-\int_1^tF(s)\,ds/s$ by Fubini, and
  $\sum w(n)\log n=\sum_p\log p\sum_{m\le t/p,\,p\nmid m}w(mp)\le\sum_pe^{\lambda/p}\log p\,F(t/p)$.
- Cells. For $t\in(e^{v_{k-1}},e^{v_k}]$, $\int_0^{\log t}F(e^u)du\le\sum_{j=1}^{k-1}hG_j+(\log t-v_{k-1})F(t)$. This gives
  $F(t)\,v_{k-1}\le\sum_{j<k}hG_j+\Sigma_k$. The driver divides by $v_{k-1}-h$ and also includes a $j=0$ cell. Both are looser
  than necessary but valid. A bound at the right end of the cell covers the whole cell because $F$ is monotone.
- Small primes. $\log p\ge m_ph$ gives $F(e^{v_k}/p)\le G_{k-m_p}$. A bin with $m_p>k$ gives $0$.
- Large primes. The partial summation was re-derived: it is $C[Y_0g(Y_0)+\int g]-\vartheta(Y_0)g(Y_0)$, which needs
  $CY_0>\vartheta(Y_0)$ (true). The cell bound for $\int_{Y_0}^yg$ is right, and so are the normalisations $H_k=G_ke^{-v_k}$
  (`wcell`, `wbnd`).
- Knapsack S.3. Bins only move down ($\lfloor\alpha\rfloor+\lfloor\beta\rfloor\le\lfloor\alpha+\beta\rfloor$), and $F(t)\le\sum_{j\le k}W_jG'_{k-j}$ is right.
- Independent implementation (`lemS_ref.py`) uses a different $J$ start ($j\ge1$), $10^{-9}$ index margins so that
  $mh\le\log p$ and $kh\ge\log t$ hold exactly, and a $(1+10^{-9})$ inflation at every step. Over the 160 test cases its
  values sit within 2.5% of the driver's `psirec` (lower).
- Exhaustive tests (section 3) include $\lambda>0$ and both the kernel and the large-prime branches. The tests shipped with the driver covered
  only $\lambda=0$, and never reached the large-prime branch.

**(3) Brun–Titchmarsh mod $d^2$: VERIFIED. The primary text was not reached.** The Deep Blue PDF of Montgomery–Vaughan,
Mathematika 20 (1973) 119–134, is behind a Cloudflare challenge, and Cambridge Core is paywalled. Secondary sources:
- T. Yamada, arXiv:2312.16090. Its §1 states that M–V proved $\pi(x+y;k,a)-\pi(x;k,a)<\frac{2y}{\varphi(k)\log(y/k)}$
  uniformly in $x$, for $k<y$ and $\gcd(k,a)=1$.
- Yamada's Theorem 2 independently proves the stronger bound
  $\pi(x,x+y;k,a)<2y/(\varphi(k)(\log(y/k)+0.8601))$ for all positive real $x$ and $y>k$.

The driver uses $\pi(2P;d^2,c)\le4P/(d\varphi(d)\log(2P/d^2))$. This is the case $x\to0^+$, $y=2P$, $k=d^2<2P$ (here
$d\le d^*\le\sqrt{2P}/e^2$). It is implied by either statement.

The rest of Lemma B checks out:
- $\varphi(d^2)=d\varphi(d)$.
- Classes with $\gcd(c,d)>1$ contain no prime in $(P,2P]$ when $d\le d^*<P$.
- The trivial bound $P/d^2+1$ holds for $d>d^*$.
- Lemma B.2 holds. $\sum_{f>y}f^{-2}\le1/y+1/y^2$ is true for real $y$, $\varphi(e)\ge\sqrt{e/2}$, and
  $C_1=\prod(1+1/(p(p-1)))<1.94360$ (rechecked).

Fallback without Brun–Titchmarsh ($P/D_1$ plus the number of squarefree $d$), at the same windows: 10^100 gives
**10^97.14** and 10^200 gives **10^193.29**. So BT is worth 0.85 and 0.70 decades. An earlier estimate of +1.5 decades was pessimistic.

**(4) Dyadic windows (Prop W): VERIFIED.**
- W1. $r\le2^{j+1}\le T(i)$ forces $A=1$, so $a\le D_1(i)<2^i<p<a$.
- W2. $B=1$ gives $a=b\sigma(b)\le XD_1(j)\le2^j<r$.
- W3 is Proposition 3.1 of `WINDOW.md`. The bound $k_a$ is valid because $T_a^{k}<a\le Xx$.

Count 1 at $i$ catches every cycle with $p$ in dyadic block $i$ whose $a$ has a divisor in the window, whatever $j$ is.
So the per-$i$ sum replaces the union over pairs legitimately. Patches use Theorem 2 of `WINDOW.md`, which needs $\Delta<p$
(asserted) and windows at least as large as $2\sigma(b)K\Delta^3$ (the independent code uses ceilings of upper bounds).

## 2. Computation (independent; `indep_eval.py`)

- **X.** Exact `Fraction` (sum of $1/p_i$ up to the largest primorial $\le x$). The floats match the driver's.
- **S_bound.** $f(d)=\mu^2(d)/(d\varphi(d))$ for $d\le2^{24}$ uses exact integer $\varphi$. It is ceil-rounded to integers at
  scale $2^{61}$, and the prefix sums are exact int64, so block sums are rigorous upper bounds. $d^*$ is the exact
  $\lfloor\sqrt{2^{i+1}}/e^2\rfloor$, checked at 4000 bits. All arithmetic is mpmath `iv`.
- **Windows.** The windows use the driver's formula, which is a free choice. $D_1(i)\le2^i/e$ is checked exactly. **Coverage W1, W2, W3 uses
  exact integer and rational comparisons for every pair** (375,150 pairs at 10^200, 862,112 at 10^300). The uncovered counts
  are identical to the driver's float tests (3, 1, 0, 385, 0, 0). So the no-margin float comparisons in W1/W2 did not flip anything.
- **Lemma S recursion.** float64 with a per-step $(1+10^{-9})$ inflation, against $\gamma_n\le10^{-10}$. The recursion is
  monotone with positive coefficients, so this is a rigorous dominance argument under IEEE-754 and libm accurate to 1 ulp.
  It is *not* interval arithmetic in that one component.
- **Final assembly.** Interval arithmetic. The reported value is the upper end.

**Weak spots in the driver's code** (none affects the numbers; the exact recomputation agrees):
- (a) `S_bound` takes block sums as differences of reverse cumulative float sums, with a $(1+10^{-7})$ inflation. For
  short blocks capped at $d^*$, the worst-case rounding bound exceeds that inflation. Real errors are far smaller.
- (b) The W1/W2 comparisons have no margin. They were exact-rechecked: no flips.
- (c) The grid point $v_k=kh$ is float-rounded and binning has no margin. Both are sub-ulp, and the independent code uses explicit margins.
- (d) The comment "uncovered" for 10^150 counts 385 pairs. They are patched correctly.

## 3. Lemma S against exhaustive counts (`test_lemS.out`)

Exact weighted sums $\sum e^{\lambda\sigma(n)}$ over squarefree $y$-smooth $n\le t$, from a full sieve to $2\cdot10^7$:
- 8 choices of $(t,y)$, with $y$ from 30 to $2\cdot10^7$;
- $\lambda\in\{0,3,8,15\}$;
- 5 branch configurations $(p_s,Y_0)\in\{(1000,10^7),(10,10^7),(10,10^3),(1000,2000),(2,100)\}$. The small $Y_0$ values force
  the large-prime partial-summation branch, by monkeypatching `psirec.Y0` for the driver's code.

**160/160 bounds hold for both implementations.** With the production settings $(p_s=1000)$ the ratio bound/exact is
1.04–1.11. With $p_s\le10$ it degrades to as much as about 2 for $\lambda\le8$. Fully degenerate settings (for example
$p_s=2$, $\lambda=15$) give valid but very loose bounds. The checks quoted in `EFFECTIVE.md` (913→928 and so on) are consistent with this.

## Minor notes for the record
- The fallback without Brun–Titchmarsh costs +0.7 to +0.85 decades at the same windows (measured; `indep_*_fallback.out`).
- The citation of M–V should add Yamada, arXiv:2312.16090, Thm 2: a stronger, independently proved form that suffices.
  The primary M–V text is still unread.
- Nothing is claimed here at 10^500 or above.
