# Short Kloosterman sums to cube-free moduli: an iterated $q$-van der Corput bound

Date 2026-11-28. Claim C71. Status: REFEREED (the review is `../reviews/kloosterman-cubefree/REVIEW.md`; Theorem 1 and
Corollaries 2, 3 in one pass, Corollary 4 in a second pass; the corrections of both are applied below). Numerical sanity checks:
`numerics.py` → `numerics.out`; the independent checks of the review are in `../reviews/kloosterman-cubefree/`. No proof step depends on them.

This is a result on exponential sums; it is not about the arithmetic derivative by itself. It is used by `../two-cycles/NEAR_ONE.md`
(Corollary 4 below is the form used there).


Notation. $e(t)=e^{2\pi it}$. $\omega,\tau$: number of prime factors, number of divisors. For $\gcd(y,m)=1$, $\iota_m(y)$ is the
inverse of $y$ mod $m$. A modulus $q$ is **cube-free** if $\ell^3\nmid q$ for all primes $\ell$; every $q_1\mid d^2$ with $d$ squarefree is
cube-free. For $q=\prod\ell^{e_\ell}$ and an interval $I$ containing $N$ integers,
$$S=S(h,q,I)=\sum_{n\in I,\ (n,q)=1}e\bigl(h\,\iota_q(n)/q\bigr),\qquad \gcd(h,q)=1.$$
For a finite set of integers $c_1,\dots,c_k$ and $S\subseteq[k]=\{1,\dots,k\}$, $c_S=\sum_{i\in S}c_i$ ($c_\emptyset=0$).

## 0. Results


**Theorem 1 (k-fold q-van der Corput, cube-free moduli).** Let $q\ge2$ be cube-free, $\gcd(h,q)=1$, $I$ an interval with $N\ge1$
integers, $k\ge1$, and $r_1,\dots,r_k\ge1$ integers with $R:=r_1\cdots r_k\mid q$ and $\max_j r_j\le N$. Let $q_\flat=\prod_{\ell\mid q,\ \ell\le\max(k,2)}\ell^{e_\ell}$
(so $q_\flat\le B_k:=\prod_{\ell\le\max(k,2)}\ell^2$). Then
$$|S|^{2^k}\le(4N)^{2^k-1}\Bigl\{\sum_{j=1}^kr_j\;+\;A_k(q)\Bigl[N\Bigl(\frac{q_\flat R}{q}\Bigr)^{1/2}+\Bigl(\frac qR\Bigr)^{1/2}\Bigr]\Bigr\},\qquad
A_k(q)=2^{(k+2)\omega(q)}\,q_\flat\,\tau(q)^k\,(1+\log q).$$
The shifts $r_j$ may use a prime $\ell$ with $\ell^2\| q$ **once or twice** (e.g. $r_1=r_2=\ell$): a shift by $\ell$ halves the local modulus
$\ell^2\to\ell$ (Lemma 2(b)(ii)), and $A_k(q)=q^{O_k(1/\log\log q)}=q^{o(1)}$.

**Corollary 2 (factor choice).** In Theorem 1 suppose moreover every prime factor of $q$ is $\le y$ ($y\ge2$). Put $W=(q/y)^{1/(k+2)}$
and suppose $yW\le N$. Then
$$|S|\le4N\,C_k(q)^{2^{-k}}\Bigl(\frac{yW}N+\frac1W\Bigr)^{2^{-k}},\qquad C_k(q)=2k\,q_\flat^{1/2}A_k(q)=q^{o(1)}.$$

**Corollary 3 (explicit exponent).** Fix $\eta\in(0,1)$, $\kappa\in[0,\eta)$ and an integer $k\ge1$ with
$$\frac{1+(k+1)\kappa}{k+2}<\eta .\tag{0.1}$$
Then for every cube-free $q$ whose prime factors are all $\le q^\kappa$, every $h$ coprime to $q$ and every interval $I$ with
$N\ge q^\eta$ integers,
$$|S|\le N\,q^{-\delta_k(\eta,\kappa)+o(1)},\qquad \delta_k(\eta,\kappa)=2^{-k}\min\Bigl(\eta-\frac{1+(k+1)\kappa}{k+2},\ \frac{1-\kappa}{k+2}\Bigr),$$
the $o(1)$ depending only on $k$ (uniform in $h$, $I$, $N\ge q^\eta$). **Two regimes, which must not be read as one statement.**
- *(i) Smoothness tending to 0* (every prime of $q$ at most $q^{\kappa}$ with $\kappa\to0$; $\kappa=0$ itself is vacuous, so this is a limit):
  $\delta(\eta):=\lim_{\kappa\to0}\max_k\delta_k(\eta,\kappa)\ \ge\ 2^{-1/\eta}\,\eta^2/(1+\eta)$ (take $k=\lceil1/\eta\rceil-1$, $k\ge1$); for example
  $\delta(0.4)=0.0375$ ($k=2$), $\delta(0.3)=0.0125$, $\delta(0.2)=1/480$ ($k=4$).
- *(ii) Primes up to $N^{1-\varepsilon}$* (so $q$ is $N^{1-\varepsilon}$-smooth, prime squares $\ell^2\,\|\,q$ with $\ell\le N^{1-\varepsilon}$ included): (0.1) holds with
  $\kappa=\eta(1-\varepsilon)$ exactly when $k+1>(1-\eta)/(\eta\varepsilon)$, and then $\delta_k(\eta,\eta(1-\varepsilon))$ is much smaller than the bound of (i)
  and tends to $0$ with $\varepsilon$. The best values are:

  | $\eta$ | $\varepsilon$ | best $\delta$ | $k$ | the bound of (i) |
  |---|---|---|---|---|
  | 0.4 | 0.5 | $5.0\cdot10^{-3}$ | 3 | $2.0\cdot10^{-2}$ |
  | 0.4 | 0.1 | $7.2\cdot10^{-8}$ | 15 | $2.0\cdot10^{-2}$ |
  | 0.3 | 0.1 | $1.1\cdot10^{-10}$ | 24 | $6.9\cdot10^{-3}$ |

  So "primes up to $N^{1-\varepsilon}$ and $\delta\ge2^{-1/\eta}\eta^2/(1+\eta)$" is **false**. Corollary 4 gives the explicit form for regime (ii).
- One step ($k=1$): $|S|^2\le 16N\{r+A_1(q)[N(4r/q)^{1/2}+(q/r)^{1/2}]\}$ for any $r\mid q$, $r\le N$; with $r\asymp q^{1/3}$ a saving for
  $N\ge q^{1/3+\varepsilon}y^{1/2}$; two steps ($k=2$) a saving for $N\ge q^{1/4+\varepsilon}y$ (up to the $o(1)$ bookkeeping in Corollary 2).

**Corollary 4 (regime (ii), explicit).** Fix $\eta\in(0,\frac12]$, $\varepsilon\in(0,1)$, put $k=\lceil4/(\eta\varepsilon)\rceil$ and
$\delta^*=\eta\,2^{-k}/(k+2)$. Let $d$ be squarefree with every prime factor $\le P^{1-\varepsilon}$, $P\ge d^{2\eta}$, and for $h\in\mathbb Z$ let
$S(h)=\sum_{n\in(P,2P],(n,d)=1}e(h\,\iota_{d^2}(n)/d^2)$, $q_1=d^2/\gcd(h,d^2)$. Then, uniformly in $h$,
$$|S(h)|\le P\,d^{o(1)}\bigl(q_1^{-1}+q_1^{-\delta^*}\bigr)\qquad(d\to\infty;\ o(1)\text{ depends on }\eta,\varepsilon).$$


**Comparison with the literature (stated at the level of the sources read; see §6).** For squarefree and, more generally, composite cube-free moduli
the result extends Cochrane–Granville–Zheng (arXiv:2601.10927, "Mixed incomplete character sums of rational functions with smooth moduli"), whose
route needs $\ell^2\le N^{1-\varepsilon}$ for every prime square $\ell^2\,\|\,q$, i.e. $\ell\lesssim N^{1/2}$; Theorem 1 allows $\ell\le N^{1-\varepsilon}$, because a shift by $\ell$
alone turns the modulus $\ell^2$ into $\ell$ (Lemma 2(b)(ii)). For $q=\ell^2$ the range it reaches lies just above the range $N\le\sqrt q$ that is open in
the work of Korolev and Korolev–Shparlinski. The exponent in regime (i) is $2^{-1/\eta}$ against about $64^{-1/\eta}$ for that route (same order of shape,
better constant in the exponent).


## 1. Cited results

- **[WB] Weil–Bombieri bound for rational phases.** For a prime $p$ and $G\in\mathbb F_p(X)$ not constant, $G=G_+/G_-$ in lowest terms,
  $\deg G:=\max(\deg G_+,\deg G_-)$: $\bigl|\sum_{x\in\mathbb F_p,\ G_-(x)\ne0}e(G(x)/p)\bigr|\le(2\deg G-1)\sqrt p$.
  Source: Cochrane–Pinner, *Using Stepanov's method for exponential sums involving rational functions*, J. Number Theory 116 (2006)
  270–292, as quoted in Cochrane–Granville–Zheng (arXiv:2601.10927) §3.1 eq. (5) and Prop. 3 (principal character, $f=1$). **Original not read.** The non-degeneracy hypothesis
  ($G\ne A^p-A+c$) is automatic when $\deg G<p$ (as $A^p-A$ has degree $\ge p$ for non-constant $A$); when $\deg G\ge p$ the bound exceeds $p$
  and is trivial. **Robustness:** any bound $C(\deg G)\sqrt p$ (classical: Weil 1948, Bombieri, Amer. J. Math. 88 (1966) 71–105) works;
  only the constant $2^{k+2}$ below changes. Checked numerically for the phases used (Part A of the numerics).
- **[K]** is `../two-cycles/SUBEXP.md`: its Lemma 2 (a pointwise bound for one incomplete sum, from Estermann's Kloosterman bound) is used in Case A of Corollary 4 only.
- Elementary: $|\sum_{n\in J}e(un/q)|\le\min(|J|,\,1/(2\|u/q\|))$; CRT; $\gcd(q,RT)\le R\gcd(q,T)$.
Nothing else is cited for Theorem 1 and Corollaries 2–4.

## 2. Lemmas

### Lemma 1 (iterated q-van der Corput)
Let $a:\mathbb Z\to\mathbb C$, $|a_n|\le1$, supported on an interval with $N$ integers. Let $k\ge1$, $r_j,H_j\ge1$ integers with $H_jr_j\le N$,
$T=\prod_j\bigl((-H_j,H_j)\cap\mathbb Z\bigr)$, $\mathcal M=\prod_j2H_j$. For $t\in T$ let $c_j=t_jr_j$ and $a^{(t)}_n=\prod_{S\subseteq[k]}\mathcal C^{|S|}a_{n+c_S}$
($\mathcal C$ = complex conjugation). Then
$$\Bigl|\sum_na_n\Bigr|^{2^k}\le(4N)^{2^k-1}\,\frac1{\mathcal M}\sum_{t\in T}\Bigl|\sum_na^{(t)}_n\Bigr|.$$
*Proof.* $k=1$ ($r=r_1,H=H_1$): $H\sum_na_n=\sum_m\sum_{j=0}^{H-1}a_{m+jr}$, and the inner sum vanishes unless $m$ lies in a set of at most
$N+(H-1)r\le2N$ integers. Cauchy–Schwarz: $H^2|\sum a|^2\le2N\sum_m|\sum_ja_{m+jr}|^2=2N\sum_{|t|<H}(H-|t|)\sum_na_n\overline{a_{n+tr}}$
(put $n=m+jr$, $t=j'-j$). Hence $|\sum a|^2\le\frac{2N}H\sum_{|t|<H}|\sum_na_n\overline{a_{n+tr}}|=4N\cdot\frac1{2H}\sum_t|\sum_na^{(t)}_n|$.
Induction $k\to k+1$: each $a^{(t)}$ is supported in the support of $a$ and bounded by 1. Square the $k$-case and use
$(\frac1{\mathcal M}\sum_{t\in T}X_t)^2\le\frac{|T|}{\mathcal M^2}\sum X_t^2\le\frac1{\mathcal M}\sum X_t^2$ ($|T|\le\mathcal M$), then apply the case $k=1$ to $a^{(t)}$ with
$(r_{k+1},H_{k+1})$, noting $a^{(t)}_n\overline{a^{(t)}_{n+c_{k+1}}}=a^{(t,t_{k+1})}_n$. Exponent of $4N$: $2(2^k-1)+1=2^{k+1}-1$. $\square$

### Lemma 2 (algebra of differences mod $\ell$ and $\ell^2$)
Let $\ell$ be prime, $e\in\{1,2\}$, $m=\ell^e$, $\iota=\iota_m$.

(a) If $\ell\nmid x$ and $c=\ell c'$: $\iota_{\ell^2}(x+c)\equiv\iota_{\ell^2}(x)-\ell c'\,\iota_{\ell^2}(x)^2\pmod{\ell^2}$.

(b) Let $c_1,\dots,c_k\in\mathbb Z$, $x$ with $\ell\nmid x+c_S$ for all $S$, $\Phi(x)=\sum_S(-1)^{|S|}\iota(x+c_S)\bmod m$, and
$V=\sum_i\min(v_\ell(c_i),e)$. (i) If $V\ge e$ then $\Phi\equiv0\pmod m$. (ii) If $e=2$, $V=1$, $\ell\|c_i$ ($c_i=\ell c_i'$) and the other $c_j$ are
$\ell$-units: $\Phi(x)\equiv\ell c_i'\,\Psi(x)\pmod{\ell^2}$ with $\Psi(x)=\sum_{T\subseteq[k]\setminus\{i\}}(-1)^{|T|}\iota(x+c_T)^2$, whose value mod $\ell$
depends only on $x\bmod\ell$. (iii) If $e=2$: $\Phi(y+\ell z)\equiv\Phi(y)-\ell z\,\Phi_2(y)\pmod{\ell^2}$, $\Phi_2(y)=\sum_S(-1)^{|S|}\iota(y+c_S)^2$.

(c) (Non-degeneracy.) Let $0\le j<\ell$, $b_1,\dots,b_j$ integers prime to $\ell$, $\mu\in\{1,2\}$, and $R(X)=\sum_{T\subseteq[j]}(-1)^{|T|}(X+b_T)^{-\mu}\in\mathbb F_\ell(X)$.
Then $R$ has a pole of exact order $\mu$ at some point of $\mathbb F_\ell$.

*Proof.* (a) $(x+\ell c')(\iota(x)-\ell c'\iota(x)^2)=1+\ell c'\iota(x)(1-x\iota(x))-\ell^2c'^2\iota(x)^2\equiv1$, as $x\iota(x)\equiv1\pmod{\ell^2}$.
(b)(i) $e=1$, $\ell\mid c_i$: the involution $S\leftrightarrow S\triangle\{i\}$ pairs terms that are congruent mod $\ell$ with opposite signs. $e=2$,
$\ell^2\mid c_i$: the same mod $\ell^2$. $e=2$, $\ell\mid c_i$, $\ell\mid c_j$ ($i\ne j$): group by $T\subseteq[k]\setminus\{i,j\}$, $w=x+c_T$; by (a) the bracket
$\iota(w)-\iota(w+c_i)-\iota(w+c_j)+\iota(w+c_i+c_j)\equiv\iota(w)^2(c_i+c_j-(c_i+c_j))=0\pmod{\ell^2}$. (ii) Group by $T=S\setminus\{i\}$: by (a)
$\iota(w)-\iota(w+c_i)\equiv c_i\iota(w)^2=\ell c_i'\iota(w)^2$; and $\ell c_i'X\bmod\ell^2$ depends on $X\bmod\ell$. (iii) (a) with $c=\ell z$ at each $y+c_S$.
(c) In $\mathbb F_\ell(X)$, $R=\sum_{w\in\mathbb F_\ell}\Lambda(w)(X+w)^{-\mu}$ with $\Lambda(w)=\sum_{T:\,b_T\equiv w}(-1)^{|T|}\in\mathbb F_\ell$; distinct $w$ give distinct poles,
so it suffices that $\Lambda\not\equiv0$. In $\mathbb F_\ell[Y]/(Y^\ell-1)$ we have $\sum_w\Lambda(w)Y^w=\prod_{i\le j}(1-Y^{b_i})$. Now $Y^\ell-1=(Y-1)^\ell$ in
$\mathbb F_\ell[Y]$, and for $\ell\nmid b$ (take $1\le b<\ell$) $1-Y^b=(1-Y)(1+Y+\dots+Y^{b-1})$ whose second factor equals $b\ne0$ at $Y=1$, hence is a unit
mod $(Y-1)^\ell$. So the product is $(1-Y)^j\cdot$unit, nonzero mod $(Y-1)^\ell$ since $j<\ell$. $\square$

*Remark.* (c) is the specialisation to $H=X^{-\mu}$ of Proposition 5 of Cochrane–Granville–Zheng; the proof here is self-contained. It shows that at primes $\ell>k$ there are no
degenerate shifts, even when some $c_S=0$ exactly.

### Lemma 3 (local complete sums)
Let $\ell>\max(k,2)$ be prime, $e\in\{1,2\}$, $m=\ell^e$, $\ell\nmid a$, $c_1,\dots,c_k\in\mathbb Z$, $F(x)=\mathbf 1[\ell\nmid\prod_S(x+c_S)]\,e(a\Phi(x)/m)$
(periodic mod $m$), $L(u)=\sum_{x\bmod m}F(x)e(ux/m)$, $V$ as in Lemma 2. Then for all $u$:
- **(T)** $V\ge e$: $|L(u)|\le2^k\gcd(u,m)$;
- **(H)** $e=2$, $V=1$: $L(u)=0$ unless $\ell\mid u$, and $|L(u)|\le2^{k+2}\ell^{3/2}$;
- **(F)** $V=0$: $|L(u)|\le2^{k+2}\ell^{e/2}$ (for $e=2$ even $\le2^{k+1}\ell$).

*Proof.* Let $E\subset\mathbb F_\ell$ be the set of $-c_S\bmod\ell$; $|E|\le2^k$; the indicator depends on $x\bmod\ell$ only.
(T) $\Phi\equiv0$. $e=1$: $L=\sum_{x\notin E}e(ux/\ell)$ has modulus $\le|E|$ if $\ell\nmid u$ and $\le\ell$ if $\ell\mid u$. $e=2$, $x=y+\ell z$:
$L=\sum_{y\notin E}e(uy/\ell^2)\sum_ze(uz/\ell)$ vanishes unless $u=\ell u'$, and then $|L|=\ell|\sum_{y\notin E}e(u'y/\ell)|\le\ell\cdot2^k$ or $\le\ell^2$ (if $\ell\mid u'$).
(H) By Lemma 2(b)(ii) $F(y+\ell z)=\mathbf 1[y\notin E]e(ac_i'\Psi(y)/\ell)$, so as in (T) $L=0$ unless $u=\ell u'$, and then
$L=\ell\sum_{y\in\mathbb F_\ell\setminus E}e(G(y)/\ell)$ with $G=ac_i'R+u'Y$, $R$ as in Lemma 2(c) with $j=k-1<\ell$ (the other shifts), $\mu=2$. $G$ has a double
pole, so is not constant; its denominator divides $\prod_T(Y+c_T)^2$ (degree $2^k$), so $\deg G\le2^k+1$. Poles of $G$ lie in $E$. By [WB]
and $|E|\le2^k$: $|L|\le\ell((2^{k+1}+1)\sqrt\ell+2^k)\le2^{k+2}\ell^{3/2}$.
(F) $e=1$: $L=\sum_{x\notin E}e(G(x)/\ell)$, $G=aR+uX$ with $R$ from Lemma 2(c), $j=k<\ell$, $\mu=1$; $G$ has a simple pole, $\deg G\le2^k+1$; [WB] gives
$|L|\le(2^{k+1}+1)\sqrt\ell+2^k\le2^{k+2}\sqrt\ell$. $e=2$: by Lemma 2(b)(iii),
$L=\sum_{y\notin E}e((a\Phi(y)+uy)/\ell^2)\sum_{z\bmod\ell}e(z(u-a\Phi_2(y))/\ell)=\ell\sum_{y\notin E,\ a\Phi_2(y)\equiv u}e(\cdot)$. Here $\Phi_2(y)=R(y)$ ($\mu=2$, $j=k<\ell$),
so $aR-u$ has a double pole and is a nonzero element of $\mathbb F_\ell(Y)$ whose numerator over $\prod_S(Y+c_S)^2$ has degree $\le2^{k+1}$: at most
$2^{k+1}$ zeros. So $|L|\le2^{k+1}\ell$. $\square$

### Lemma 4 (completion, with prime-square bookkeeping)
Let $q=\prod\ell^{e_\ell}$, $F(n)=\prod_\ell F_\ell(n\bmod\ell^{e_\ell})$, $L_\ell(u)=\sum_{x\bmod\ell^{e_\ell}}F_\ell(x)e(ux/\ell^{e_\ell})$. Partition the primes of $q$ into
classes $\mathcal T,\mathcal H,\mathcal F$ ($e_\ell=2$ on $\mathcal H$) with constants $K_\ell\ge1$ such that for all $u$: $|L_\ell(u)|\le K_\ell\gcd(u,\ell^{e_\ell})$ on $\mathcal T$;
$L_\ell(u)=0$ unless $\ell\mid u$ and $|L_\ell(u)|\le K_\ell\ell^{3/2}$ on $\mathcal H$; $|L_\ell(u)|\le K_\ell\ell^{e_\ell/2}$ on $\mathcal F$. Let $g=\prod_{\mathcal T}\ell^{e_\ell}\prod_{\mathcal H}\ell$. Then for
every interval $J$ with $|J|$ integers
$$\Bigl|\sum_{n\in J}F(n)\Bigr|\le\Bigl(\prod_\ell K_\ell\Bigr)\Bigl[|J|\Bigl(\frac gq\Bigr)^{1/2}+\tau(q)(1+\log q)\Bigl(\frac qg\Bigr)^{1/2}\Bigr].$$
*Proof.* $\sum_{n\in J}F(n)=\sum_{u\bmod q}\hat F(u)\sum_{n\in J}e(un/q)$ with $\hat F(u)=\frac1q\sum_xF(x)e(-ux/q)$. By CRT and
$1/q\equiv\sum_\ell\overline{(q/\ell^{e_\ell})}/\ell^{e_\ell}\pmod1$ (inverse mod $\ell^{e_\ell}$), $q\hat F(u)=\prod_\ell L_\ell(-u\,\overline{(q/\ell^{e_\ell})})$, and the hypotheses depend
only on $\gcd(u,\ell^{e_\ell})$, unchanged by the unit factor. Put $Q_0=\prod_{\mathcal T}\ell^{e}$, $\rho=\prod_{\mathcal H}\ell$, $Q_2=\prod_{\mathcal F}\ell^{e}$, $K=\prod K_\ell$; $q=Q_0\rho^2Q_2$,
$q/g=\rho Q_2$. $u=0$: $|\hat F(0)|\le KQ_0\rho^{3/2}Q_2^{1/2}/q=K(g/q)^{1/2}$. $u\ne0$, $|u|\le q/2$: $\hat F(u)=0$ unless $\rho\mid u$; writing $u=\rho v$,
$\sum_{u\ne0}|\hat F(u)|\frac q{2|u|}\le\frac Kq\rho^{3/2}Q_2^{1/2}\sum_{0<|v|\le q/2\rho}\gcd(v,Q_0)\frac q{2\rho|v|}\le K(\rho Q_2)^{1/2}\sum_{v\le q}\frac{\gcd(v,Q_0)}v$,
and $\sum_{v\le V}\gcd(v,Q_0)/v\le\sum_{f\mid Q_0}f\sum_{v\le V,f\mid v}1/v\le\tau(Q_0)(1+\log V)$. $\square$

## 3. Proof of Theorem 1
Apply Lemma 1 to $a_n=\mathbf 1_I(n)\mathbf 1[(n,q)=1]e(h\iota_q(n)/q)$ with $H_j=\lfloor N/r_j\rfloor\ge N/(2r_j)$ (so $H_jr_j\le N$). Then
$\sum_na^{(t)}_n=\sum_{n\in J_t}F_t(n)$, where $J_t=\bigcap_S(I-c_S)$ is an interval with $\le N$ integers and
$F_t(n)=\mathbf 1[(\prod_S(n+c_S),q)=1]\,e(h\Phi_q(n)/q)$, $\Phi_q(n)=\sum_S(-1)^{|S|}\iota_q(n+c_S)$, periodic mod $q$.

*Tuples with some $t_j=0$:* their proportion of $\mathcal M$ is $\le\sum_j1/(2H_j)$ and each sum is $\le N$: total $\le\sum_jN/(2H_j)\le\sum_jr_j$.

*Tuples with all $t_j\ne0$:* by CRT, $F_t=\prod_\ell F_{t,\ell}$ with $F_{t,\ell}(x)=\mathbf 1[\ell\nmid\prod(x+c_S)]e(a_\ell\Phi(x)/\ell^{e_\ell})$, $a_\ell=h\overline{(q/\ell^{e_\ell})}$, $\ell\nmid a_\ell$
(since $\iota_q(y)\equiv\iota_{\ell^e}(y)\bmod\ell^e$). Classes for Lemma 4: primes $\ell\le\max(k,2)$ go to $\mathcal T$ with $K_\ell=\ell^{e_\ell}$ (trivial bound
$|L_\ell|\le\ell^{e}\le\ell^e\gcd(u,\ell^e)$); primes $\ell>\max(k,2)$ go to $\mathcal T,\mathcal H,\mathcal F$ according to Lemma 3 (T),(H),(F) with $K_\ell\le2^{k+2}$. Hence
$\prod K_\ell\le2^{(k+2)\omega(q)}q_\flat$ and, since $\min(e_\ell,V_\ell)=\min(e_\ell,v_\ell(c_1\cdots c_k))$,
$$g_t=q_\flat\cdot\gcd\bigl(q/q_\flat,\ c_1\cdots c_k\bigr).$$
Bounds: $g_t\ge R$ (for small $\ell$: $\ell^{e_\ell}\ge\ell^{v_\ell(R)}$; for large $\ell$: $v_\ell(R)\le\min(e_\ell,v_\ell(\prod c_i))$ as $r_i\mid c_i$, $R\mid q$), so $(q/g_t)^{1/2}\le(q/R)^{1/2}$;
and $g_t\le q_\flat\gcd(q,R\,t_1\cdots t_k)\le q_\flat R\prod_i\gcd(q,t_i)$. Lemma 4 gives
$|\sum_{J_t}F_t|\le2^{(k+2)\omega}q_\flat[N(q_\flat R/q)^{1/2}\prod_i\gcd(q,t_i)^{1/2}+\tau(q)(1+\log q)(q/R)^{1/2}]$. Average over $t$: since
$\sum_{1\le t<H}\gcd(q,t)^{1/2}\le\sum_{f\mid q}f^{1/2}\cdot H/f\le H\tau(q)$, we get $\frac1{\mathcal M}\sum_{t\ne0}\prod_i\gcd(q,t_i)^{1/2}\le\tau(q)^k$. Collecting,
$\frac1{\mathcal M}\sum_t|\sum_na_n^{(t)}|\le\sum r_j+A_k(q)[N(q_\flat R/q)^{1/2}+(q/R)^{1/2}]$, and Lemma 1 finishes. Finally
$A_k(q)=q^{o(1)}$ for fixed $k$ since $\omega(q)\ll\log q/\log\log q$ and $\tau(q)\le2^{O(\log q/\log\log q)}$. $\blacksquare$

## 4. Proofs of Corollaries 2–4
**Cor. 2.** List the prime factors of $q$ with multiplicity, $p_1,\dots,p_s$ (all $\le y$). For $j=1,\dots,k$ let $P_j$ be the smallest initial-segment
product exceeding $W^j$; since $W^k<W^{k+2}y=q$ these exist, and $W^j<P_j\le yW^j$ (the last factor is $\le y$). Put $r_j=P_j/P_{j-1}$ ($P_0=1$):
consecutive disjoint segments, so $R=P_k\mid q$, $W^k<R$, and $r_j<yW^j/W^{j-1}=yW\le N$. Then $\sum r_j<kyW$; $(q/R)^{1/2}<(q/W^k)^{1/2}=(yW^2)^{1/2}\le yW$;
$N(q_\flat R/q)^{1/2}\le N(q_\flat yW^k/q)^{1/2}=q_\flat^{1/2}N/W$. Insert in Theorem 1: $|S|^{2^k}\le(4N)^{2^k}\,C_k(q)\,(yW/N+1/W)/4$, and take $2^k$-th roots. $\square$

**Cor. 3.** With $y=q^\kappa$: $yW\le q^{\kappa+(1-\kappa)/(k+2)}=q^{(1+(k+1)\kappa)/(k+2)}<q^\eta\le N$ by (0.1), and $1/W=q^{-(1-\kappa)/(k+2)}$; $yW/N\le q^{(1+(k+1)\kappa)/(k+2)-\eta}$.
Cor. 2 gives the claim (the factor $4C_k^{2^{-k}}2^{2^{-k}}$ is $q^{o(1)}$). If the prime factors are smaller than $q^\kappa$ the bound only improves
(apply with the larger $y$; Cor. 2 only needs prime factors $\le y$). The lower bound for $\delta(\eta)$: with $m=\lceil1/\eta\rceil$, $k=m-1$:
$k+2=m+1>1/\eta$, $\eta-\frac1{k+2}\ge\eta-\frac1{1/\eta+1}=\frac{\eta^2}{1+\eta}$, $\frac1{k+2}\ge\frac\eta{1+2\eta}\ge\frac{\eta^2}{1+\eta}$, and $2^{-k}=2^{1-m}\ge2^{-1/\eta}$. (For $\eta>\frac12$, $k=1$.)
Weakest smoothness: with $\kappa=\eta(1-\varepsilon)$, (0.1) reads $\eta-1+(k+1)\eta\varepsilon>0$. $\square$

**Cor. 4.** Write $h=g_0h_1$, $g_0=\gcd(h,d^2)$, $d=d_1d_2$ with $d_1=\mathrm{rad}(q_1)$. As in [K] Lemma 2 (Möbius over $e\mid d_2$):
$S(h)=\sum_{e\mid d_2}\mu(e)T_e$, $T_e=\sum_{n\in J_e,(n,q_1)=1}e(h_1\bar e\,\iota_{q_1}(n)/q_1)$, $J_e=(P/e,2P/e]$, $\gcd(h_1\bar e,q_1)=1$.
*Case A, $q_1\le P^{2-\varepsilon}$:* [K] Lemma 2 gives $|S(h)|\le\tau(d)(P/q_1+q_1^{1/2+o(1)})$ and $q_1^{1/2}\le P^{1-\varepsilon/2}\le Pq_1^{-\varepsilon/4}$ (as $q_1\le P^2$).
*Case B, $q_1>P^{2-\varepsilon}$:* terms with $e>E:=P^{\varepsilon/2}$ contribute $\le\tau(d)(2P^{1-\varepsilon/2})$, and $P^{-\varepsilon/2}\le q_1^{-\eta\varepsilon/2}$ because $q_1\le d^2\le P^{1/\eta}$.
For $e\le E$, $J_e$ has $N_e\ge P^{1-\varepsilon/2}/2$ integers. Apply Cor. 2 to $q_1$ (cube-free, prime factors $\le y:=P^{1-\varepsilon}$) and $N_e$:
$W\le q_1^{1/(k+2)}\le P^{1/(\eta(k+2))}\le P^{\varepsilon/4}$ (choice of $k$), so $yW\le P^{1-3\varepsilon/4}\le N_e$ and $yW/N_e\le2P^{-\varepsilon/4}$ (for $P\ge P_0(\varepsilon)$); and
$1/W=(y/q_1)^{1/(k+2)}\le P^{-1/(k+2)}$. So $|T_e|\le N_e\,d^{o(1)}P^{-2^{-k}\min(\varepsilon/4,1/(k+2))}=N_e d^{o(1)}P^{-2^{-k}/(k+2)}$ (as $\frac1{k+2}\le\frac{\eta\varepsilon}4$),
and $P^{-1}\le q_1^{-\eta}$. Summing over $e\le E$ ($\sum N_e\le2P\tau(d)$) and comparing exponents ($\eta2^{-k}/(k+2)\le\min(\varepsilon/4,\eta\varepsilon/2)$)
gives the claim with $\delta^*$. The $d^{o(1)}$ collects $\tau(d)^2$ and $C_k(q_1)^{2^{-k}}$. $\square$

*Use.* In the $k$-variable count of `../two-cycles/NEAR_ONE.md` (Lemma 3′) the factors $|S_i(h)|$ for $i\ge3$ are bounded by $P_i\,q_1^{-\delta^*}d^{o(1)}$ for every
squarefree $d$ up to $P^{1/(2\eta)}$ whose prime factors are $\le P^{1-\varepsilon}$. Only the existence of a fixed $\delta^*>0$ matters there; since $\delta^*\approx\eta\,2^{-4/(\eta\varepsilon)}$,
the number of variables needed is about $1/\delta^*$, astronomically large, and every consequence is asymptotic only.

## 5. Squarefree and mixed moduli; exactness of the bookkeeping
- Theorem 1 treats every cube-free $q$ uniformly: squarefree $q$ (all $e_\ell=1$; this is Irving's / Heath-Brown's setting, with the classical
  effective-modulus rule $q\to q/\gcd(c,q)$), squares $d^2$, and mixed $q_1\mid d^2$. The local analysis shows a prime square behaves under
  differencing exactly like "two copies" of the prime: after shifts $c_1,\dots,c_k$ the effective modulus is $q/\gcd(q,c_1\cdots c_k)$ up to the
  bounded factor $q_\flat$ (Lemma 3: $\ell^2\to\ell$ when exactly one shift is divisible by $\ell$ once, $\to1$ when two are, or one by $\ell^2$).
- Degenerate shifts occur only at primes $\ell\le k$ (Lemma 2(c)); they are absorbed in $q_\flat\le B_k=O_k(1)$. No counting of degenerate
  shifts is needed; the only averaging is $\frac1{\mathcal M}\sum\prod\gcd(q,t_i)^{1/2}\le\tau(q)^k$.
- One step, written out ($k=1$, $r\mid q$, $r\le N$, $c=tr$): local sums mod $\ell$ ($\ell\nmid c$) of $a(\bar x-\overline{x+c})+ux$: Weil,
  $\le4\sqrt\ell$; mod $\ell^2$, $\ell\nmid c$: stationary phase, the critical-point polynomial $-ac(2y+c)+uy^2(y+c)^2$ is nonzero mod $\ell$
  ($\ell$ odd), $\le4\ell$; mod $\ell^2$, $\ell\|c$: phase $a c'\bar x^2/\ell$, a quadratic Gauss-type sum mod $\ell$ supported on $\ell\mid u$, $\le3\ell^{3/2}$;
  $\ell^e\mid c$: Ramanujan sum. This is the case $k=1$ of Lemma 3 with sharper constants.

## 6. Scope, sources and what is cited

**What is not covered.** Theorem 1 needs $q$ cube-free (higher prime powers would need Lemma 2 extended; not needed for $q_1\mid d^2$). Corollary 4 needs every prime of $d$ to be $\le P^{1-\varepsilon}$.
A prime $\ell>N^{1-\varepsilon}$ with $\ell^2\mid q_1>N^{2-\varepsilon}$ is not covered: for $q=\ell^2$ with $\ell>N$ this is the range open in the literature named below.
The $o(1)$ in Corollaries 3–4 is not made explicit (it is of size $O_k(\log\log\log q/\log\log q)$ from $2^{(k+2)\omega(q)}\tau(q)^k$). $A_k(q)$ is huge at any computable size, so the theorem is
vacuous numerically and asymptotically correct.

**Cited, not proved, and not read in the original.** The Weil-type bound for rational phases, $|\sum e(G(x)/p)|\le(2\deg G-1)\sqrt p$ (Cochrane–Pinner, J. Number Theory 116 (2006) 270–292),
is quoted from a **secondary source**, namely its citation in Cochrane–Granville–Zheng, §3.1; the original was not read. Any bound $C(\deg G)\sqrt p$ would do (Weil 1948, Bombieri 1966), and only the
constant $2^{k+2}$ changes, so this is not a gap. Estermann's bound in [K] Lemma 2 (used in Case A of Corollary 4) is cited as in [K]. The proofs of Cochrane–Granville–Zheng were
read by the author for the comparison (the reviewer read the abstract only) and not verified line by line; one harmless slip was noted (their Corollary 11 states the exponent $\epsilon/2^k$ where the argument gives $2\epsilon/(3\cdot2^k)$; the conclusion is unaffected).

**Novelty.** Plausible, not certified. Sources checked: Korolev; Korolev–Shparlinski; Nunes; Kerr–Shparlinski–Wu–Xi; Liu–Shparlinski–Zhang; Heath-Brown; Graham–Ringrose; Irving; Wu–Xi; Cochrane–Granville–Zheng
(statements and, for the last, the arguments). MathSciNet was not queried. A search of the arXiv listing of the last six months and of the MathOverflow and Mathematics Stack Exchange search interfaces
(2026-11-28) found no statement of the cube-free bound with primes up to $N^{1-\varepsilon}$. The $\ell^2\to\ell$ reduction is the standard $p$-adic device (Postnikov; Heath-Brown; Gallagher–Iwaniec);
Korolev treats short Kloosterman sums to powerful moduli by Postnikov's method, in a different regime, and Nunes treats Kloosterman-type correlations modulo prime powers for smooth moduli. Irving
remarks that non-squarefree moduli would need a prime-power version of his lemma, which supports the view that the cube-free extension is not there.

**Precise statement endorsed by the review.** For cube-free $q$ all of whose prime factors (including those $\ell$ with $\ell^2\,\|\,q$) are $\le N^{1-\varepsilon}$, with $N\ge q^\eta$, $|S|\le N\,q^{-\delta_k(\eta,\eta(1-\varepsilon))+o(1)}$,
uniformly in $h$.
