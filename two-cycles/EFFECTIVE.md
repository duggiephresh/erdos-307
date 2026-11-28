# Effective bounds for 2-cycles, second form (Theorem E′)

Date 2026-11-28. Claim C63 (numbers for $10^{60}$ to $10^{300}$). Status: REFEREED, computational; the proofs are in this note and
the evaluation was recomputed independently with exact integer and rational coverage checks and interval arithmetic. The review is
`../reviews/two-cycles-effective/REVIEW.md`. Code: `effective2.py` (driver), `psirec.py` (smooth-number recursion); output
`effective2.out`; exact-count checks `test_psirec.py`, `t3.py`.

The set counted, $\{n : n''=n\ne n'\}$, is conjecturally empty (it is the set of members of prime solutions of Erdős #307), so these
are upper bounds for a set believed to be empty. They do not decide #307. This note refines Theorem E of `WINDOW.md` (§§6–7); its
notation, Lemmas 1.1–1.3, 2.1 and Proposition 3.1 are used unchanged and cited as W x.y.

## Results

**Theorem E′ (certified values, rounded outward).** $N(10^{60})\le10^{58.12}$, $N(10^{80})\le10^{77.15}$, $N(10^{100})\le10^{96.29}$,
$N(10^{150})\le10^{144.29}$, $N(10^{200})\le10^{192.59}$, $N(10^{300})\le10^{289.65}$. (Theorem E of `WINDOW.md` gives $10^{99.98}$ at
$10^{100}$ and $10^{197.98}$ at $10^{200}$.) Rows at $10^{500}$ and above are not recomputed here and stay as in Theorem E.

| $x$ | $\log_{10}$ bound (driver) | certified | dominant term | peak $P\approx R$ |
|---|---|---|---|---|
| $10^{60}$ | 58.119 | 58.12 | Count 2, 57.74 | $2^{50}$ |
| $10^{80}$ | 77.151 | 77.15 | Count 2, 76.82 | $2^{62}$ |
| $10^{100}$ | 96.292 | 96.29 | Count 2, 95.96 | $2^{67}$ |
| $10^{150}$ | 144.296 | 144.29 | Count 2, 143.99 (385 pairs patched) | $2^{88}$ |
| $10^{200}$ | 192.589 | 192.59 | Count 2, 192.28 | $2^{105}$ |
| $10^{300}$ | 289.653 | 289.65 | Count 2, 289.35 | $2^{135}$ |

**Without Brun–Titchmarsh** (Lemma B's first sum replaced by $P/D_1$ plus the number of squarefree $d$, same windows): $10^{97.14}$ at
$10^{100}$ and $10^{193.29}$ at $10^{200}$. The Brun–Titchmarsh step is worth 0.85 and 0.70 decades there.

**Computation notes.** The driver `effective2.py` runs in float64 with explicit inflation factors (S.4). The recomputation
(`../reviews/two-cycles-effective/indep_eval.py`) uses an independent Lemma S code with a $1+10^{-9}$ inflation at every step,
exact integer prefix sums for the $d$-sums, exact rational $X$, exact integer and rational tests for the window coverage (W1–W3) of
every pair, and mpmath interval arithmetic for the final assembly and for $S$. Lemma S in float64 is a rigorous dominance argument
under IEEE-754 with accurately rounded library functions, but it is not interval arithmetic. It was tested against 160 exhaustive
counts (all hold; ratio bound/exact 1.04–1.11 at the production settings).

Notation as in `WINDOW.md`: $\{a,b\}$ a 2-cycle, $b<a$, $b=mp$, $p=P^+(b)$, $a=kr$, $r=P^+(a)$; $\sigma(n)=\sum_{\ell\mid n}1/\ell$;
$X=X(x)$ is `WINDOW.md` §6.1's exact bound on $\sigma(b)$ for squarefree $b\le x$; $\mathcal C(x)$ = cycles with $b\le x$, and
$N(x)\le 2\#\mathcal C(x)$ (W §4). Recall $a=b\sigma(b)$, $b=a\sigma(a)$, $\sigma(a)\sigma(b)=1$, $\sigma(b)\in(1,X]$.

## 0. Four refinements of Theorem E

1. **Smooth cofactors (the largest gain).** In Count 1 the cofactor $m=b/p$ has all primes $<p\le 2P$, and
   $\sigma(m)=\sigma(b)-1/p>1-1/P$. Theorem E counted $m$ by $x/P$; we count it by a bound for squarefree $2P$-smooth $m\le x/P$
   with $\sigma(m)>1-1/P$. Same for $k=a/r$ in Count 2. This multiplies each count by a smooth-number density.
2. **Smooth counts by a rigorous recursion (Lemma S), not Rankin**, with an exponential weight $e^{\lambda\sigma(n)}$ that
   exploits $\sigma(b)>1$ (b side) and $\sigma(a)\ge 1/\sigma(b)$ (a side). For $x=10^{200}$, $z=2^{99}$: Rankin's method (Theorem E) gives
   $\Psi^*(x,z)\le10^{196.74}$; Lemma S gives $10^{194.22}$, and $10^{193.17}$ for those with $\sigma>1$.
3. **Brun–Titchmarsh for the number of primes in a class mod $d^2$** (Lemma B), and only squarefree $d$.
4. **Windows depending on one dyadic parameter (Proposition W)** in place of the union over all dyadic pairs in Theorem E $(i,j)$;
   pairs not covered are patched with the pair windows of Theorem E (no patch is needed at $10^{100}$, $10^{200}$, $10^{300}$).

Examined and not used: see §7.

## 1. Lemma S (weighted squarefree smooth counts)

For $y\ge2$, $\lambda\ge0$, $t>0$ let $F(t)=F_{y,\lambda}(t)=\sum_{n\le t,\ \mu^2(n)=1,\ P^+(n)\le y}e^{\lambda\sigma(n)}$ (so $F(t)=0$ for
$t<1$, $F(t)=1$ for $1\le t<2$). Then for $s_0\in\mathbb R$:
$\#\{n\le t:\mu^2(n)=1,P^+(n)\le y,\sigma(n)\ge s_0\}\le e^{-\lambda s_0}F(t)$ (Chernoff; $\lambda=0$ is the plain count).

**S.1 (identity).** $F(t)\log t=\int_1^tF(s)\,\frac{ds}s+\sum_{n\le t}w(n)\log n$ with $w(n)=e^{\lambda\sigma(n)}$ on squarefree smooth $n$ —
from $\log n=\log t-\int_n^t ds/s$. And $\sum_{n\le t}w(n)\log n=\sum_{p\le y}\log p\sum_{m\le t/p,\ p\nmid m}w(mp)
=\sum_{p\le y}e^{\lambda/p}\log p\sum_{m\le t/p,\,p\nmid m}w(m)\le\sum_{p\le y}e^{\lambda/p}\log p\,F(t/p)$, since $w(mp)=w(m)e^{\lambda/p}$ for $p\nmid m$
and $w\ge0$.

**S.2 (grid induction).** Fix $h\in(0,\frac13\log2)$, $v_k=kh$, and let $G_k$ be any numbers with $F(t)\le G_k$ for all $t\le e^{v_k}$
($F$ is nondecreasing, so this is a bound on a cell). For $t\in(e^{v_{k-1}},e^{v_k}]$ with $v_{k-1}>h$:
$\int_1^tF/s\le\sum_{1\le j<k}hG_j+(\log t-v_{k-1})F(t)\le\sum_{j<k}hG_j+hF(t)$, hence
$$F(t)\le\frac{\sum_{j<k}hG_j+\Sigma_k}{v_{k-1}-h},\qquad \Sigma_k\ \ge\ \sum_{p\le y}e^{\lambda/p}\log p\,F(e^{v_k}/p).$$
*Primes $\le Y_0=10^7$:* put $p$ in bin $m_p=\lfloor\log p/h\rfloor$ (so $\log p\ge m_ph$) and bound $F(e^{v_k}/p)\le G_{k-m_p}$;
if $m_p>k$ then $e^{v_k}/p<1$ and the term is $0$. *Primes in $(Y_0,y]$:* with $g(s)=F(e^{v_k}/s)$ nonincreasing and
$\vartheta(t)<1.01624t$ (Rosser–Schoenfeld 1962, Thm 9; the only Rosser–Schoenfeld input, as in `WINDOW.md` §6.2),
$\sum_{Y_0<p\le y}\log p\,g(p)\le1.01624\,[\,Y_0g(Y_0)+\int_{Y_0}^yg\,]-\vartheta(Y_0)g(Y_0)$ (`WINDOW.md` §6.2), with
$e^{\lambda/p}\le e^{\lambda/Y_0}$, $\vartheta(Y_0)$ computed exactly, $g(Y_0)\le G_{k-m_0}$ ($m_0=\lfloor\log Y_0/h\rfloor$), and
$\int_{Y_0}^yg=\int_{\log Y_0}^{\log y}F(e^{v_k-u})e^udu\le\sum_{m=m_0}^{\lfloor\log y/h\rfloor}G_{k-m}(e^{(m+1)h}-e^{mh})$ (on the cell
$u\in[mh,(m+1)h]$, $F(e^{v_k-u})\le G_{k-m}$). Starting values $G_k=1$ for $v_k<\log2$. By induction on $k$ the computed $G_k$ bound $F$.
(`psirec.F_table`; it stores $H_k=G_ke^{-v_k}$.)

**S.3 (small primes exactly).** Split $n=s\,n'$, $P^+(s)\le p_s=1000<P^-(n')$. Then $F_{y,\lambda}(t)=\sum_se^{\lambda\sigma(s)}F'(t/s)$
with $F'$ the same sum over $n'$ (primes in $(p_s,y]$). The weights $W_j=\sum_{s:\ \text{bin}(s)=j}e^{\lambda\sigma(s)}$ are computed exactly by a
knapsack over the 168 primes $\le1000$, where bins are added ($\lfloor\alpha\rfloor+\lfloor\beta\rfloor\le\lfloor\alpha+\beta\rfloor$, so
$s\ge e^{jh}$ for $s$ in bin $j$); $F'$ is bounded by S.2 with only the primes in $(p_s,y]$; then $F(t)\le\sum_{j\le k}W_jG'_{k-j}$, $t\le e^{kh}$.
(S.1 drops $p\nmid m$; doing the small primes exactly removes almost all of that loss.)
*Check against exact counts* (`test_psirec.py`, `t3.py`, by exhaustive enumeration; the weighted cases are in `../reviews/two-cycles-effective/test_lemS.py`): $\Psi^*(10^7,30)=913$, bound 928;
$\Psi^*(10^9,100)=249672$, bound 254502; $\Psi^*(10^{10},50)=22013$, bound 22369; $\Psi^*(10^{10},2000)=200884468$, bound 206033280.

**S.4 (floating point).** All quantities are sums of positive terms. Each step multiplies by $(1+10^{-10})$; a dot product or sum of
$n\le10^5$ positive doubles has relative error $\le nu\le1.2\cdot10^{-11}$ (Higham, Thm 3.1/4.3 type bound, $u=2^{-53}$). `exp`/`log` of
numpy are within a few ulp; weights are inflated by $1+10^{-13}$. The knapsack step inflates by $1+10^{-15}$ per prime (each step is one
add and one multiply). The window sum for large primes is a direct sum (an earlier prefix-sum version, which could cancel, was
replaced). Final totals get $+10^{-6}$ in $\log_{10}$. Table lookups assert the table is long enough. This is a rounding argument, not
interval arithmetic; the independent recomputation uses a larger margin ($10^{-9}$ per step), and the effect on the output is below $10^{-2}$ decades.

## 2. Lemma B (primes in one class mod $d^2$)

For $P\ge1$, integers $1\le D_1<D_2$, and any residues $c_d$:
$$\sum_{\substack{D_1<d\le D_2\\ \mu^2(d)=1}}\#\{p\in(P,2P]:p\equiv c_d\ (d^2)\}\le S(P;D_1,D_2):=\sum_{\substack{D_1<d\le d^*\\ \mu^2(d)=1}}\frac{4P}{d\varphi(d)\log(2P/d^2)}+\frac{P}{\max(d^*,D_1)}+\#\{\text{sqfree }d\in(\max(d^*,D_1),D_2]\},$$
$d^*=\min(D_2,\lfloor\sqrt{2P}/e^2\rfloor)$; also $S\le P$.
*Proof.* Only squarefree $d$ occur because $a$ is squarefree. If $\gcd(c_d,d)>1$ the class has no prime $>d$; else for $d\le d^*$
use Brun–Titchmarsh in the Montgomery–Vaughan form $\pi(X;q,c)\le\frac{2X}{\varphi(q)\log(X/q)}$ for $q<X$ with $X=2P$, $q=d^2$,
$\varphi(d^2)=d\varphi(d)$ ($\log(2P/d^2)\ge4$). For $d>d^*$: at most $P/d^2+1$ integers, and $\sum_{d>D}d^{-2}<1/D$. $\square$
**Citation.** The Montgomery–Vaughan inequality $\pi(x+y;k,c)-\pi(x;k,c)<2y/(\varphi(k)\log(y/k))$ for $k<y$, $\gcd(k,c)=1$
(*The large sieve*, Mathematika 20 (1973) 119–134; stated as such in Yamada, arXiv:2312.16090, §1) is used with $x\to0^+$, $y=2P$, $k=d^2$.
Yamada's Theorem 2, $\pi(x,x+y;k,c)<2y/(\varphi(k)(\log(y/k)+0.8601))$ for all real $x>0$ and $y>k$, is a stronger form that also suffices. The
primary text of Montgomery–Vaughan was not consulted; the statement is taken from Yamada. Without this step the first sum is replaced by the elementary
$P/D_1$ (see the fallback values in the Results).
*Evaluation* (`S_bound`): $f(d)=\mu^2(d)/(d\varphi(d))$ is summed exactly for $d<N_S=2^{24}$ (sieve; reverse cumulative sums of positive
terms, inflated by $1+10^{-7}$), in blocks $(a,2a]$ with $\log(2P/d^2)\ge\log(2P/(2a)^2)$. For $d\ge N_S$: blocks $(a,4a]$, each bounded by
the whole tail $T(a)$ (an overcount). **Lemma B.2.** For $A\ge2$,
$T(A):=\sum_{d>A}\mu^2(d)/(d\varphi(d))\le\frac{1.9437}A+\frac{2.3(\log A+1)}{A^2}+1.645\sqrt2\,(\tfrac23A^{-3/2}+A^{-5/2})$.
*Proof.* $d/\varphi(d)=\sum_{e\mid d}\mu^2(e)/\varphi(e)$, so with $d=ef$:
$T(A)\le\sum_e\frac{\mu^2(e)}{e^2\varphi(e)}\sum_{f>A/e}f^{-2}$. For $e\le A$, $\sum_{f>A/e}f^{-2}\le e/A+e^2/A^2$; for $e>A$ it is $\le\zeta(2)$.
Then $\sum_e\mu^2(e)/(e\varphi(e))=\prod_p(1+\frac1{p(p-1)})<1.9437$ (product over $p\le10^7$ computed, tail $\le\exp(1/(10^7-1))$; asserted in
the script), $\sum_{e\le A}\mu^2(e)/\varphi(e)\le\sum_g\frac1{g\varphi(g)}\sum_{h\le A}\frac1h\le2.3(\log A+1)$
($\sum_g1/(g\varphi(g))=\zeta(2)\zeta(3)/\zeta(6)<2.21$), and $\varphi(e)\ge\sqrt{e/2}$ gives the last term. $\square$

## 3. Lemma C (counts with smooth cofactors)

Let $P=2^i$, $D_1<D_2$ integers... ($D_2$ real). The number of cycles in $\mathcal C(x)$ with $p\in(P,2P]$ such that $a$ has a divisor in
$(D_1,D_2]$ is at most $M_1(P)\,S(P;D_1,D_2)$, where $M_1(P)$ is any upper bound for
$\#\{m\le x/P:\mu^2(m)=1,\ P^+(m)\le2P,\ \sigma(m)>1-2^{-i}\}$.
*Proof.* As W Lemma 4.1: the cycle gives $(m,p)$ injectively; $m=b/p<x/P$, all primes of $m$ are $<p\le2P$, and
$\sigma(m)=\sigma(b)-1/p>1-1/P$. For fixed $m$, $d\mid a$ forces $p\equiv c_d(m)\pmod{d^2}$ (W Lemma 1.3), and Lemma B bounds the number of
primes $p$. $\square$
Symmetrically (W Remark 1.3(iii)), cycles with $r\in(R,2R]$, $R=2^j$, and a divisor of $b$ in $(E_1,E_2]$ number at most
$M_2(R)\,S(R;E_1,E_2)$, where, splitting $\sigma(b)\in(s_q,s_{q+1}]$ for a grid $1=s_0<\dots<s_8=X$:
$M_2(R)=\sum_q\#\{k<xs_{q+1}/R:\mu^2(k)=1,P^+(k)\le2R,\ \sigma(k)\ge1/s_{q+1}-2^{-j}\}$ (since $k=a/r<b\sigma(b)/R$ and
$\sigma(k)=\sigma(a)-1/r=1/\sigma(b)-1/r$).
*Evaluation.* $M_1,M_2$ by Lemma S with $\lambda\in\{0,3,8,15,30\}$ (min taken), $y=2^s$ on a grid of $s$ with $2^s\ge2P$ (monotone in $y$).

## 4. Smooth parts

Cycles with $p\le z=2^{t_0}$: $b\le x$ squarefree $z$-smooth with $\sigma(b)>1$: at most $\min_\lambda e^{-\lambda}F_{z,\lambda}(x)$.
Cycles with $r\le z'=2^{t_0'}$: $a$ determines the cycle; if $\sigma(b)\in(s_q,s_{q+1}]$ then $a\le xs_{q+1}$ and $\sigma(a)\ge1/s_{q+1}$:
at most $\sum_q\min_\lambda e^{-\lambda/s_{q+1}}F_{z',\lambda}(xs_{q+1})$. ($t_0$ and $t_0'$ are chosen independently.)

## 5. Proposition W (one-parameter windows)

For each dyadic index $i$ choose an integer $D_1(i)\in[1,2^i/e]$ and $D_2(i)$, $T(i)=D_2(i)/D_1(i)$. Use windows
$(D_1(i),D_2(i)]$ for $a$ in Count 1 at $P=2^i$ and $(D_1(j),D_2(j)]$ for $b$ in Count 2 at $R=2^j$. A cycle with $p\in(2^i,2^{i+1}]$,
$r\in(2^j,2^{j+1}]$ ($i\ge t_0$, $j\ge t_0'$) is caught by one of the two counts if **any** of:
- (W1) $2^{j+1}\le T(i)$. *Proof:* if $a$ had no divisor in the window, $a=s_aA$, $s_a\le D_1(i)$, primes of $A$ $>T(i)\ge r$ (W Lemma 2.1), so
  $A=1$ and $a\le D_1(i)<p<a$. Contradiction.
- (W2) $2^{i+1}\le T(j)$ and $X D_1(j)\le2^j$. *Proof:* as W1, $b\le D_1(j)$, so $a=b\sigma(b)\le XD_1(j)\le2^j<r\le a$.
- (W3) W (3.1): $Xk_a/T(i)+k_b/T(j)\le1/(D_1(i)D_1(j))$, $k_a=\lfloor\log(Xx)/\log T(i)\rfloor$, $k_b=\lfloor\log x/\log T(j)\rfloor$
  (W Prop 3.1 with $D_1(i)<p<a$).
Pairs satisfying none are patched with the pair windows of Theorem E ($D=E=\Delta$, $T_a=2XK\Delta^2$, $T_b=2K\Delta^2$, bounded via Lemma C).
Every cycle with $p>z$, $r>z'$ is in a unique pair, so
$$\#\mathcal C(x)\le \mathrm{Sm}_b+\mathrm{Sm}_a+\sum_{i\ge t_0}M_1(2^i)S(2^i;D_1(i),D_2(i))+\sum_{j\ge t_0'}M_2(2^j)S(2^j;D_1(j),D_2(j))+\text{patches}.$$
The script uses $\log D_1(i)=\min(\theta\, i\log2+c_a,\ i\log2-1)$, $\log T(i)=\varphi\, i\log2+c_b$ (floors applied) and optimises
$(t_0,t_0',\theta,\varphi,c_a,c_b)$ on a grid. Coverage is checked for every pair. Known nit: the W1/W2 comparisons are floating-point
comparisons of logarithms with no margin (W3 has a $10^{-12}$ margin); an exact tie is not plausible, but it is not excluded by the code.

## 6. Theorem E′

**Theorem E′.** For every $x$ in the table above,
$$N(x)\le2\Bigl[\mathrm{Sm}_b+\mathrm{Sm}_a+\sum_iM_1S+\sum_jM_2S+\text{patches}\Bigr],$$
with every term bounded as in §§1–5, for any choice of the parameters. The right side was evaluated at the parameters listed in
`effective2.out` with the rounding safeguards of S.4 and again by the independent recomputation. Inputs from the literature:
Ufnarovski–Åhlander (via W Lemma 1.1), $\vartheta(t)<1.01624t$ (Rosser–Schoenfeld 1962), and the Brun–Titchmarsh inequality above.

## 7. Things examined and not used

- **The frame bound of C54** ($P^+(b)>x^\alpha$, $P^+(a)>x^\beta$: $\le(\log_3x+C)x^{2-\alpha-\beta}$): it bites only for $\alpha+\beta>1$; at the peak of the
  bound ($P,R\approx2^{105}$ at $x=10^{200}$, i.e. $\alpha\approx\beta\approx0.16$) it is useless, and where it applies Count 1/2 are already
  negligible.
- **Bonfioli barrier** (via $\sigma(a)+\sigma(b)\ge2$): $\min(a,b)>3.5\cdot10^{57}$ removes
  nothing for $x\ge10^{60}$ worth counting; $\omega(a)+\omega(b)\ge60$ is implied in spirit by the $\sigma$-weights (the weight
  $e^{\lambda\sigma}$ already forces many small primes), and adding it would need a two-member joint count, which the method lacks.
- **Any prime of $b$** (not only $P^+(b)$): Lemma 1.3 does hold for any prime $p\mid b$, but using another prime loses the smoothness of
  $m$ (modification 1), which is worth far more.
- **Lower bounds for $F$** (to restore $p\nmid m$ in S.1 for large primes): not needed; S.3 already brings the bound within 2–3% of
  exact counts at small sizes.
