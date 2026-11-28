# Log-power bounds for 2-cycles of the arithmetic derivative

Date 2026-11-28. Claims C58 and C59. Status: REFEREED (Theorem 2 after a one-line fix to Lemma D2, now incorporated; the
sieve and Brun–Titchmarsh citations were checked for form and hypotheses, not line by line). The review is
`../reviews/two-cycles-logpowers/REVIEW.md`; its independent numerics are `ref_rough.py` and `ref_rough.out` there.

This note builds on `SHARPER.md` (Lemma M, Lemma 3 = the Key Lemma, Proposition 4 = the frame bound) and on `NOTES.md` (the
Reduction to $\mathcal B(x)$ and the pattern sieve, its Lemmas 1 and 2). The set counted is conjecturally empty (it is the
set of members of prime solutions of Erdős #307), so these are upper bounds for a set believed to be empty. They do not decide #307.
Notation as there: $b=mp$, $p=P^+(b)$, $N_p=m'p+m$, $\sigma(n)=\sum_{\ell\mid n}1/\ell$, $f(E)=\sigma(E)$ for a pattern $E$,
$g(E)=\prod_{\ell\mid E}(\ell-2)^{-1}$, $E_m(\cdot)$ and $P_0$ as in `SHARPER.md`. $L=\log x$, $\ell_2=\log_2x$,
$X_m:=\log_3x+C_0$ (so $\sigma(n)+\frac12\le X_m$ for $n\le x^3$).

## 0. Results

| item | statement | status |
|---|---|---|
| **Theorem 1** | $\#\{n\le x:n''=n\ne n'\}\ll x\,(\log_3x)^2(\log_2x)^{9}/(\log x)^2$ | **proved, unconditional** (§6, $k=2$). With Prop. E: $(\log_3x)^3(\log_2x)^8/(\log x)^2$ |
| **Theorem 2** | $\#\{n\le x:n''=n\ne n'\}\ll x\,(\log_3x)^2(\log_2x)^{14}/(\log x)^3$ | **proved** (§6, $k=3$), via Lemma D2 ($\delta\in\frac1{2de}\mathbb Z$, the target-1 recursion). Theorem 1 does not depend on D2 |
| no extra hypothesis | the large-prime cap $P^+(m)<2P$ is dropped (§4); only $\Phi(X,z)\ll X/\log z$ is used. **Hypothesis T**, a distribution estimate that an earlier version of the argument would have needed, is not needed and is not claimed | §7 |
| Prop. E | $E_m$ is $O(\log_3x)$ on average jointly with the shell (pinning $r=P^+$ of the rough part mod $d$) | proved (§5); saves $\log_2x/\log_3x$ only |
| ceiling | HEURISTIC: this assembly (pattern sieve + pinning + Brun–Titchmarsh + denominator integrality) stops at $x(\log x)^{-3+o(1)}$; $k$ pins do **not** give $(\log x)^{-k}$ | §8 (partly heuristic, labelled) |

Exponents of $\log_2x$ are not optimised.

## 1. Cited inputs (exact forms used)

1. **Brun–Titchmarsh** (Montgomery–Vaughan 1973): $\pi(X;q,a)\le 2X/(\phi(q)\log(X/q))$ for $(a,q)=1$, $q<X$; and
   $\pi(X+H)-\pi(X)\le 2H/\log H$ for $H\ge2$.
2. **Upper-bound sieve** (Halberstam–Richert, *Sieve Methods*, Thm 2.2; fixed dimension $\kappa$, valid for $2\le z\le X$):
   used (i) as in Lemma 2(c) of `NOTES.md`, and (ii) with $\kappa=1$: $\Phi(X,z):=\#\{n\le X:P^-(n)>z\}\le C\,X/\log z$ for $2\le z\le X$.
3. **Smooth numbers** (Tenenbaum, *Introduction…*, III.5 Thm 1): $\Psi(X,Y)\ll Xe^{-v/2}$, $v=\log X/\log Y$, uniformly $X\ge Y\ge2$.
4. **Rosser–Schoenfeld** (1962): $\vartheta(t)=\sum_{\ell\le t}\log\ell<1.01624\,t$ for $t>0$.
5. **Mertens / Chebyshev** in the usual forms; $\sum_{\ell>t}\ell^{-2}\le 2/(t\log t)$ for large $t$.
6. From the earlier notes: `NOTES.md` Lemma 1 and the Reduction ($\#\{\dots\}\le2\#\mathcal B(x)$; $b\in\mathcal B$ squarefree, $\sigma(m)>2/3$); `NOTES.md`
   Lemma 2, steps (a)–(d) (the pattern sieve); the Claim in the proof of Lemma M of `SHARPER.md`; the bound $E_m(Q)\ll\min(\log_2x,\log Q)$ of `SHARPER.md`;
   Proposition 4 of `SHARPER.md` (frame bound). The dyadic window: for $p\in(P,2P]$ the cycle condition gives
   $\sigma(N_p)=1/(\sigma(m)+1/p)\in J_{m,P}:=[\,1/(\sigma(m)+1/P),\,1/(\sigma(m)+1/(2P))\,]$, and $|J_{m,P}|\le 1/(2P\sigma(m)^2)<9/(8P)$ for $\sigma(m)>2/3$.

No Friedlander/Saias/Hildebrand input is used (§7).

## 2. Parameters and the per-$(m,P)$ pattern bound

Fix $k\in\{2,3\}$. Put $w_0=2k\ell_2$, $\mu=1/((4k+1)\ell_2)$, $u_1=3k(4k+1)\ell_2^2$. For dyadic $P\ge\frac12x^{1/w_0}$ set
$$y=2P,\qquad V=y^{1/u_1},\qquad Q=V(\log V)^{k-1},\qquad \kappa=2+X_m .$$
Then $\log V\ge L/(w_0u_1)=L/(6k^2(4k+1)\ell_2^3)$ (that is, $L/(216\ell_2^3)$ for $k=2$ and $L/(702\ell_2^3)$ for $k=3$), $V\le V^*(y)$ (`SHARPER.md`), $Q<y^{1/10}$, and $X_m\kappa\le(\log V)^{1/8}$.

**Lemma K.** For squarefree $m\le x$ with $\sigma(m)>2/3$,
$$\#\{p\in(P,2P]:p\nmid m,\ \sigma(N_p)\in J_{m,P}\}\le C\pi(2P)\Bigl[\frac{E_m(Q)}{\log Q}\,\Gamma(m)+(\log V)^{-k}\Bigr],$$
$$\Gamma(m):=\sum_{c\in\{0,\frac12\}}\ \sum_{E\in\mathcal E_m}g(E)\,\mathbf 1\bigl[0<1-\sigma(m)(c+f(E))\le\kappa/V\bigr],$$
$\mathcal E_m$ = odd squarefree $Q$-smooth $E$ with $(E,m)=1$, $f(E)\le X_m-\frac12$.

*Proof.* Lemma 2 of `NOTES.md` at sieve level $Q$ (the proof of Lemma 3 of `SHARPER.md` with $V$ replaced by $Q$), counting $p\le y$:
(a) Brun–Titchmarsh gives $\sum_p\sigma^{(Q,\sqrt y]}(N_p)\le C\pi(y)/(Q\log Q)$; primes $>\sqrt y$ add $\le(6L/\log y)y^{-1/2}$ per $p$.
Markov at threshold $1/(3V)$ leaves $\le C\pi(y)V/(Q\log Q)+o(\pi(y)L^{-3})\le C\pi(y)(\log V)^{-k}$ exceptional $p$.
(b) $d_p>y^{1/4}$: Rankin at level $Q$ with $u_Q=\log y/\log Q\ge u_1/1.01$ gives $\ll\pi(y)\log Q\,e^{-(u_Q/4)\log u_Q+Cu_Q/\log u_Q}\le\pi(y)L^{-10}$.
(c),(d) unchanged ($Q<y^{1/10}$; $p>P>y^{1/10}$, so no small-$p$ term). A non-exceptional $p$ has pattern $E\subseteq S'_m(Q)$,
$d_E\le y^{1/4}$ (so $f(E)\le X_m-\frac12$), and $c_m+f(E)\in I^*=J_{m,P}-[0,\frac1{3V}]$; the count is $\le C_1\pi(y)P_0(S_m(Q))\sum_E g(E)$
with $P_0=A(Q)E_m(Q)\le CE_m(Q)/\log Q$. Finally, writing $\tau=c_m+f(E)\in I^*$ and $\sigma=\sigma(m)$:
$\tau\le1/(\sigma+\frac1{2P})$ gives $\delta:=1-\sigma\tau>0$, and $\tau\ge1/(\sigma+\frac1P)-\frac1{3V}$ gives $\delta\le\frac3{2P}+\frac\sigma{3V}\le\kappa/V$
(as $P\ge V$). Summing over both values of $c$ only enlarges the sum. $\square$

On the shell, $\sigma(m)>2/3$ and $\sigma(m)(c+f(E))<1$ give $c+f(E)<3/2$.

## 3. Model lemmas (two-variable shells at target 1)

**Setting.** An *instance* is $(V',T,\kappa',c)$ with $c\in\{0,\frac12\}$, $V'\ge V_0(\kappa',X_m)$, $\kappa'X_m\le V'^{1/8}$ and
$T\le V'(\log V')^2$. Pairs $\pi=(d,e)$: coprime squarefree, $e$ odd, $P^+(de)\le T$, $X:=\sigma(d)\le X_m$, $Y:=c+\sigma(e)\le X_m$.
Weight $w(\pi)=a(d)b(e)$, multiplicative, $0\le a_\ell,b_\ell\le3/\ell$, $b_2=0$, $\prod_{\ell<t}(1+a_\ell)\le K\log t$ and the same for $b$
($3\le t\le T$, $K$ absolute). $\delta(\pi)=1-XY$. The shell mass is
$$\mathrm{Sh}=\mathrm{Sh}(V',T,\kappa',c):=\sum_{\pi:\ 0<\delta(\pi)\le\kappa'/V'}w(\pi).$$
On a shell $XY\ge\frac12$, hence $X,Y\ge1/(2X_m)$. Write $\pi=\pi_r\cup\{s\}$ with $s=P^+(de)$ and $t=P^+(\pi_r)$ ($t<s$).

**Lemma G (one side, a window).** For weights $b$ as above, primes $\le T$, and an interval $J$ of length $\le\eta/V'$ ($\eta\ge1$):
$\sum_{e:\ \sigma(e)\in J}b(e)\le C\eta\,(1+\mathbf 1_{T>V'}\log_2V')$. Same for $a$.
*Proof.* Split $J$ into $\lceil\eta\rceil$ pieces of length $\le1/V'$ and run the proof of the Claim of `SHARPER.md` (pinning the largest prime). Case A now
sums $1/\ell$ over $[V'/2,T]$, which is $\le C(1+\log(\log T/\log V')\log V')/\log V'\le C\log_2V'/\log V'$ when $T>V'$, and $\le C/\log V'$
when $T\le V'$; Case B is unchanged. Multiply by $\sum_{P^+(e)\le T}b(e)\le K\log T\le 2K\log V'$ and add the convergent
$\sum b(e_1)/P^+(e_1)$. $\square$

**Lemma S (pinned prime).** Let $W$ be an interval of length $\lambda'\le\eta/V'$, $1\le\eta\le V'^{1/8}$, and $s_0$ the least prime $s$ with
$t<s\le T$, $1/s\in W$. Then $\sum_{t<s\le T,\,1/s\in W}1/s\le 2/s_0+\varepsilon$, with $\varepsilon:=C(1+\log_2V'+\log\eta)/\log V'$.
*Proof.* Lemma M of `SHARPER.md`, Cases A/B. A: $s_0\ge1/(2\lambda')\ge V'/(2\eta)$, and $\sum_{V'/(2\eta)\le s\le T}1/s\le\varepsilon$.
B: all $s\in[s_0,s_0+H]$, $H=2\lambda's_0^2$; Montgomery–Vaughan gives weight $\le 2/s_0+8w/\log(2+2ws_0)$, $w=\lambda's_0<\frac12$.
If $w\le V'^{-1/4}$ the second term is $\le12V'^{-1/4}$; otherwise $s_0>V'^{3/4}/\eta$, $2ws_0>V'^{1/2}/\eta$, and it is $\le 16/\log V'$. $\square$

**Pinning step (used twice).** Fix $\pi_r$ and a side. If $s\mid d$: $1/s\in\bigl((1-\kappa'/V')/Y-X_r,\ 1/Y-X_r\bigr]$, length $\kappa'/(V'Y)\le2X_m\kappa'/V'$.
If $s\mid e$: $1/s$ lies in an interval of length $\kappa'/(V'X)\le 2X_m\kappa'/V'$. So Lemma S applies with $\eta=2X_m\kappa'$, and the
$s$-weight (at most $3/s$ per prime) is $\le 3(2/s_0+\varepsilon)$. Moreover, since $\delta(\pi)=\delta(\pi_r)-Z/s$ with $Z\in\{Y,X_r\}\le X_m$,
$$0<\delta(\pi_r)\le\kappa'/V'+X_m/t\le\theta/t',\qquad \theta:=\kappa'+X_m,\ t':=\min(t,V').\tag{3.1}$$
Write $\pi_r=\pi^0\cup\{t\}$. The prime $t$ may lie on either side, which gives a factor $2$ below. Then $w(\pi_r)\le\frac3t w(\pi^0)$ and, as $1-X^0Y^0=\delta(\pi_r)+Z^0/t$ with $Z^0\le X_m$,
$$0<1-X^0Y^0\le(\kappa'+2X_m)/t'.\tag{3.2}$$
So $\pi^0$ lies in the target-1 shell of the instance $(t',\,t,\,\kappa'+2X_m,\,c)$, with all primes $<t$. Let $NM(t)$ be the total weight
of the $\pi_r$ satisfying (3.1) with $P^+(\pi_r)=t$, and $t_*:=4(\kappa'+2X_m)$.

*Range of D1.* D1 is stated for instances with $V'\ge V_0(\kappa',X_m)$, $\kappa'X_m\le V'^{1/8}$ (used only through Lemma S, where $\eta=2X_m\kappa'\le V'^{1/8}$); one may take $V_0(\kappa',X_m):=(2X_m\kappa')^8$.

**Lemma D1 (level 1).** $\mathrm{Sh}(V',T,\kappa',c)\le B_1(\kappa'):=C\,X_m(\kappa'+X_m)\,\log_2V'\,(1+\log_2V'+\log(X_m\kappa'))$.
*Proof.* For $t\ge t_*$ (and $t'\ge t_*$, true once $V'\ge t_*$): in (3.2) fix the side not containing $t$; the other variable lies in a
window of length $\le2X_m(\kappa'+2X_m)/t'$ (dividing by $X^0$ or $Y^0\ge1/(2X_m)$, valid since $1-X^0Y^0\le\frac12$). Lemma G at resolution
$t'$ with primes $<t\le t'(\log t')^2$ bounds the free sum by $CX_m(\kappa'+X_m)\log_2V'$; the fixed side contributes $\le K\log t$. Hence
$NM(t)\le CX_m(\kappa'+X_m)\log_2V'\,\log t/t$ (the factor $2$ for the side of $t$ is absorbed in $C$). For $t<t_*$ use $NM(t)\le 6K^2\log^2t_*/t$. By the pinning step, summed over both sides of $s$ (each side has $s$-weight $\le3(2/s_0+\varepsilon)$),
$$\mathrm{Sh}\le 6\sum_{t\le T}NM(t)\Bigl(\frac2t+\varepsilon\Bigr)\le C t_*\log^2t_*+CX_m(\kappa'+X_m)\log_2V'\Bigl(\sum_t\frac{\log t}{t^2}+\varepsilon\log T\Bigr),$$
and $\varepsilon\log T\le C(1+\log_2V'+\log(X_m\kappa'))$. $\square$
(A two-variable shell bound with explicit dependence on $T>V'$, $\kappa'$, $X_m$.)

**Lemma D2 (level 2: integrality).** $\mathrm{Sh}(V',T,\kappa',c)\le B_2:=C\,B_1(\kappa'+2X_m)\,\log_2V'\,(1+\log_2V'+\log(X_m\kappa'))/\log V'$.
*Proof.* (i) *Integrality.* $\delta(\pi)=\bigl(2de-d'(2e'+2ce)\bigr)/(2de)\in\frac1{2de}\mathbb Z$ (for $c\in\{0,\frac12\}$). So $0<\delta\le\kappa'/V'$ forces
$de\ge V'/(2\kappa')$. As $(d,e)=1$, $de\mid\prod_{\ell\le s}\ell$, so $e^{1.01624s}>V'/(2\kappa')$ and $s\ge\frac12\log V'$. Hence $s_0\ge\max(t,\frac12\log V')$.
(ii) *Recursion.* By (3.2), the pair $\pi^0$ lies in the target-1 shell of the instance $(t',t,\kappa'+2X_m,c)$, and $t\le t'(\log t')^2$.
Put $V_0:=(2X_m(\kappa'+2X_m))^8$. For $t\ge V_0$ the instance satisfies the hypotheses of Lemma D1 (this needs $t'\ge V_0$, i.e. $\kappa''X_m\le t'^{1/8}$ with
$\kappa''=\kappa'+2X_m$), so, with the factor 2 for the side of $t$,
$NM(t)\le\frac6tB_1(\kappa'+2X_m)$. **The fix:** on the whole range $t<V_0$ (that is, on $t_*\le t<V_0$ as well as on $t<t_*$) use the trivial bound
$NM(t)\le6K^2\log^2V_0/t$; the outer $s$-weight is still $\le3(4/\log V'+\varepsilon)$ per side of $s$, because the outer Lemma S has the outer $V'$. Summing over both sides of $s$,
$$\mathrm{Sh}\le 36B_1\sum_{V_0\le t\le T}\frac1t\Bigl(\frac2{\max(t,\frac12\log V')}+\varepsilon\Bigr)+6\sum_{t<V_0}\frac{6K^2\log^2V_0}{t}\Bigl(\frac4{\log V'}+\varepsilon\Bigr)$$
$$\le CB_1\Bigl(\frac{\log_3V'}{\log V'}+\frac1{\log V'\log_2V'}+\varepsilon\log_2T\Bigr)+C\log^3V_0\,\varepsilon,$$
and $\varepsilon\log_2T\le C\log_2V'(1+\log_2V'+\log(X_m\kappa'))/\log V'$. The added term $C\log^3V_0\,\varepsilon$ costs
$\ll(\log(\kappa'X_m))^3\,\varepsilon$, which is $\ll(\log_4x)^3\ell_2/\log V$ in the application: it is smaller than the main term $B_2\asymp X_m^2\ell_2^4/\log V$
by about $X_m^2\ell_2^3/(\log_4x)^3$, so it is lower order and no exponent changes. The same treatment of $t<V_0$ applies inside D1 and is absorbed there, because
$B_1\ge X_m^2\gg\log^3V_0$. $\square$

*Why D2 beats D1.* In D1 the sum $\sum_t\frac{\log t}{t}\cdot\frac2t$ is dominated by bounded $t$ (a small near-miss plus one prime in a short
interval), and $\varepsilon\sum_t\frac{\log t}t$ by the one-sided loss $\log t$. Integrality removes the first ($s\ge\frac12\log V'$: a pair with only
small primes has $\delta\ge1/(2de)$, too large), and the recursion (Lemma D1 on $\pi^0$, which is again a target-1 shell by (3.2)) removes
the second. This uses that the target is exactly $1$, a rational of height 1: at a target $\tau_0+1/V$ next to a heavy atom of the model (an atom of mass
$\asymp1/\log^2V$ in the normalised measure) the shell contains that atom, so a bound of the quality of D2 cannot hold at general targets, and D2 is not a
general concentration statement.

## 4. Integer transfer

**Lemma T.** Let $M\ge2$ with $\log M/\log Q\ge2k\ell_2$. Then
$$\sum_{\substack{m\le M,\ \mu^2(m)=1\\ \sigma(m)>2/3}}\Gamma(m)\le C M\Bigl[\frac{\mathrm{Sh}_*}{\log Q}+\frac{\kappa\log_2V}{L^k}+\frac{\kappa\log_2V}{(\log V)^k}\Bigr],$$
where $\mathrm{Sh}_*=\max_c\mathrm{Sh}(V,Q,\kappa+2,c)$ for the weights $a_\ell=1/\ell$, $b_\ell=1/(\ell-2)$ ($K$ absolute by Mertens).

*Proof.* By Lemma G, $\Gamma(m)\le C\kappa\log_2V$ for every $m$. Write $m=d_1n$, $d_1$ the $Q$-smooth part, $P^-(n)>Q$.
(i) $n=1$: at most $\Psi(M,Q)\ll Me^{-k\ell_2}=ML^{-k}$ such $m$, each contributing $\le C\kappa\log_2V$; hence the middle term.
(ii) $\sigma(n)>1/V$: since $\sum_{m\le M}\sigma(n_m)\le\sum_{q>Q}\frac1q\cdot\frac Mq\le\frac{2M}{Q\log Q}$, Markov leaves $\le\frac{2MV}{Q\log Q}\le\frac{2M}{(\log V)^k}$ such $m$.
(iii) Otherwise $\sigma(d_1)=\sigma(m)-\sigma(n)\in[\sigma(m)-\frac1V,\sigma(m)]$, and with $c+f(E)<\frac32$ the shell condition for $m$ implies
$0<1-\sigma(d_1)(c+f(E))\le(\kappa+2)/V$ (target 1 is kept, and $\delta$ only grows). Also $(E,d_1)=1$, $\sigma(d_1)\le X_m$. So
$\Gamma(m)\le\Gamma'(d_1)$, the same sum for the pair $(d_1,E)$. Since $n>Q$ forces $d_1\le M/Q$,
$$\sum_{(iii)}\Gamma(m)\le\sum_{d_1\le M/Q}\Gamma'(d_1)\,\Phi(M/d_1,Q)\le\frac{CM}{\log Q}\sum_{d_1}\frac{\Gamma'(d_1)}{d_1}\le\frac{CM}{\log Q}\,2\,\mathrm{Sh}_*. \ \square$$

**No extra hypothesis.** A version of the argument normalised by $\Psi(M,2P)$ would need $\#\{n\le X:\ p\mid n\Rightarrow z<p<2P\}$ of the right order (see §7). Here
the upper cap $p<2P$ is simply dropped and only the lower cut is used, via $\Phi(X,Q)\ll X/\log Q$ (§1.2). This is affordable
because §6 only uses $P\ge x^{1/w_0}$, $w_0=2k\ell_2$ (smaller $P$ give $x^{1/w_0}$-smooth $b$, at most $xL^{-k}$ of them), where
$\log P\asymp\log x$ up to $\ell_2$; the price is the factor $w_0^k$ in the final rate.

## 5. Proposition E (averaging $E_m$)

**Prop. E.** Under the hypotheses of Lemma T, $\sum_m E_m(Q)\Gamma(m)\le CM\bigl[\log_3x\cdot\mathrm{Sh}^E_*/\log Q+\kappa\ell_2\log_2V(L^{-k}+(\log V)^{-k})\bigr]$,
where $\mathrm{Sh}^E_*$ is $\mathrm{Sh}_*$ with $a_\ell=\frac1\ell\cdot\frac{\ell-1}{\ell-2}$ ($\le3/\ell$; $\ell\ge3$) and $a_2=\frac12$.

*Proof.* On parts (i),(ii) of Lemma T use $E_m\le C\ell_2$ (`SHARPER.md`). On part (iii): $E_m(Q)=\prod_{3\le\ell\le Q,\ \ell\mid d_1}\frac{\ell-1}{\ell-2}\cdot F_m$, where
$F_m=\prod_{3\le\ell\le Q,\ \ell\mid m',\ \ell\nmid m}\frac{\ell-1}{\ell-2}$ (primes of $n$ exceed $Q$). The first factor goes into $a(d_1)$. For $F_m$: the primes $\ell>L$
give $\le\exp(2\omega(m')/L)\le e$ (as $m'\le x\log x$, $\omega(m')\le 2L/\ell_2$). For $\ell\le L$, $\prod(1+\frac1{\ell-2})=\sum_{d\mid(m',P_L),\ (d,2m)=1}h(d)$, $h(d)=\prod_{\ell\mid d}\frac1{\ell-2}$.
*Pinning.* Write $n=k'r$, $r=P^+(n)>Q>L$, $P^+(k')<r$. Then $m'=(d_1k')'r+d_1k'$. For $\ell\mid d$ (so $\ell\nmid d_1k'r$): if $\ell\mid(d_1k')'$
then $\ell\nmid m'$; otherwise $\ell\mid m'\iff r\equiv-d_1k'\,\overline{(d_1k')'}\pmod\ell$, a nonzero class. So, given $(d_1,k')$, $d\mid m'$ puts $r$ in at most
one reduced class mod $d$. The shell condition (after step (iii)) depends on $d_1$ only, and $r\ne p$ ($r\mid m$, $p>P^+(m)$).
For $d\le Q^{1/2}$, $Y:=M/(d_1k')\ge r>Q\ge d^2$, so Brun–Titchmarsh gives $\le4Y/(\phi(d)\log Y)$ choices of $r$. Summing over $Q$-rough $k'\le X/Q$
($X=M/d_1$) by partial summation with $\Phi(t,Q)\ll t/\log Q$:
$\#\{n\}\ll\frac{X}{\phi(d)\log Q}\bigl(1+\log\frac{\log X}{\log Q}\bigr)\ll\frac{X\log_3x}{\phi(d)\log Q}$ (since $\log X/\log Q\le 1.01u_1w_0$).
For $d>Q^{1/2}$ drop the congruence and use Rankin: $\sum_{d>Q^{1/2},P^+(d)\le L}h(d)\le Q^{-1/(2\log L)}(C\log L)^{e}\le L^{-10}$ (as $\log Q\ge\log V\ge L/(702\ell_2^3)$).
Since $\sum_dh(d)/\phi(d)=\prod_\ell(1+\frac1{(\ell-1)(\ell-2)})<\infty$, part (iii) is $\ll\frac{M\log_3x}{\log Q}\mathrm{Sh}^E_*$. $\square$

For $m$ with $n=1$ (no rough prime to pin, e.g. few prime factors) nothing is averaged; they are the $\Psi(M,Q)$ term.

## 6. Assembly

**Lemma P$'$ (small $m$).** Cycles with $b\in(xL^{-k},x]$ and $m=b/P^+(b)\le x^\mu$ number $\ll xL^{-k}$.
*Proof.* $p=b/m>x^{\alpha}$ with $\alpha=1-\mu-(k+1)\ell_2/L$. Proposition 4 of `SHARPER.md` with $\beta=2\mu$ bounds those with $P^+(a)>x^{2\mu}$ by
$(\log_3x+C)x^{1-\mu}L^{k+1}$. The rest have $a=b'\le x(\log_3x+C)$ and $P^+(a)\le x^{2\mu}$, so (map $b\mapsto a$ injective) at most
$\Psi(Cx\log_3x,x^{2\mu})\ll x\log_3x\,e^{-1/(4\mu)}=x\log_3x\,L^{-(4k+1)/4}$. $\square$

**Theorems 1 and 2 ($k=2$ and $k=3$).** $\#\{n\le x:n''=n\ne n'\}\ll x\,X_m^2\ell_2^{\,5k-1}/L^k$.
*Proof.* By the Reduction of `NOTES.md` count $b\in\mathcal B(x)$. Remove $b\le xL^{-k}$; $b$ with $P^+(b)\le x^{1/w_0}$ ($\ll xe^{-w_0/2}=xL^{-k}$); and $m\le x^\mu$
(Lemma P$'$). The rest have $p=P^+(b)\in(P,2P]$, $P\ge\frac12x^{1/w_0}$, and $x^\mu<m\le M:=x/P$. Then $\log M/\log Q\ge\mu u_1/1.01\ge2k\ell_2$, so
Lemma T applies. By Lemma K, Lemma T and $E_m\le C\ell_2$,
$$\#\le C\sum_P\pi(2P)\frac xP\Bigl[\frac{\ell_2}{\log Q}\Bigl(\frac{\mathrm{Sh}_*}{\log Q}+\frac{\kappa\log_2V}{L^k}+\frac{\kappa\log_2V}{(\log V)^k}\Bigr)+\frac1{(\log V)^k}\Bigr].$$
Here $\pi(2P)x/P\le4x/\log P$ and $\log V\ge\log P/u_1$. With $\mathrm{Sh}_*\le B_1\ll X_m^2\ell_2^2$ ($k=2$, Lemma D1) or $\mathrm{Sh}_*\le B_2\ll X_m^2\ell_2^4/\log V$
($k=3$, Lemma D2), each $P$ contributes $\ll x\,\ell_2X_m^2\ell_2^{2k-2}u_1^k/(\log P)^{k+1}$, and $\sum_{P\ge x^{1/w_0}/2}(\log P)^{-k-1}\ll(w_0/L)^k$. Total
$\ll x\,X_m^2\ell_2^{2k-1}(u_1w_0)^k/L^k\ll x\,X_m^2\ell_2^{5k-1}/L^k$. $\square$

$k=2$: $x(\log_3x)^2(\log_2x)^9/(\log x)^2$. $k=3$: $x(\log_3x)^2(\log_2x)^{14}/(\log x)^3$. Prop. E replaces one $\ell_2$ by $\log_3x$.

**Checklist of uniformities.** Lemma K needs $y\ge e^{\sqrt L}$, $V\le V^*(y)$, $Q<y^{1/10}$: all hold for $P\ge x^{1/w_0}/2$. Lemmas D1/D2 need
$V\ge V_0(\kappa,X_m)$ and $\kappa X_m\le V^{1/8}$: $\log V\ge L/(702\ell_2^3)$ and $\kappa,X_m\ll\log_3x$. Lemma T needs $\log M\ge2k\ell_2\log Q$: from $m>x^\mu$.
Brun–Titchmarsh in Lemma S/Case B is applied to primes $s\le T$, in Prop. E to $r>Q$ modulo $d\le Q^{1/2}$.

## 7. Hypothesis T is not needed

The stronger estimate that a version of this argument normalised by $\Psi(M,2P)$ would require (call it Hypothesis T) is an upper bound for
$\Theta(X,y,z)=\#\{n\le X:$ every prime factor in $(z,y]\}$ of the order of the Dickman-type prediction, uniformly for $X\le M=x/P$,
$z=P^{1/u}\log P^{1/u}$, $y=2P$, $e^{\sqrt L}\le P\le x^{1-8/u}$. **It is not needed and it is not claimed here.** The argument uses only the lower cut,
$\Phi(X,z)\ll X/\log z$ for $X\ge z$, which is Brun's sieve (§1.2); the cap $P^+(m)<2P$ is dropped and $\Theta$ never appears.
Friedlander (1976) and Saias (I–III) were not read, so no citation is given for $\Theta$. Numerics (§9) are consistent with both the bound used and the Dickman shape.

## 8. The ceiling of the method

**Where the logs come from.** One $1/\log$ is the sieve atom $P_0\asymp E_m/\log Q$ for the pattern of $N_p$; one is the roughness density
$\Phi(X,Q)/X\asymp1/\log Q$ for $m$ (the pattern of $m$, averaged); the third (Theorem 2) is not a third pattern but the integrality of
$\delta=1-\sigma(d_1)(c+f(E))\in\frac1{2d_1E}\mathbb Z$ plus the recursion of D2. At resolution $1/V$ only two independent patterns exist: the $V$-smooth
parts of $m$ and of $N_p$. The primes of $m$ above $Q$ move $\sigma(m)$ by $<1/V$ (after Markov) and are invisible to the shell; the primes of $N_p$ above $Q$
are the Markov tail. So **$k$ pins do not give $(\log x)^{-k}$**: there is no third random pattern to pin, and pinning further primes inside one pattern
only reproduces Lemma D1 (the large-$s$ part gains $\log_2V/\log V$, the small-$s$ part does not).

**Level 3 fails (rigorous part).** Inserting D2 instead of D1 into (3.2) (the inner shells are target-1 shells, so D2 applies to them) gives
$\mathrm{Sh}\le 9\sum_t\frac{B_2(t')}{t}\bigl(\frac2{\max(t,\frac12\log V)}+\varepsilon\bigr)$. Since $\sum_t B_2(t)/t$ converges, this is $\ll\varepsilon\asymp\log_2V/\log V$: the same order
as D2 up to $\log_2V$. Two terms are stuck at $1/\log V$:
(F1) a pinned prime $s\ge V^{3/4}$ costs $\asymp1/\log V$ (density of primes in a window; Brun–Titchmarsh is sharp here);
(F2) a pinned prime $s<V^{1/2}$ lies in a window of length $\lambda's^2\le2X_m\kappa s^2/V<1$, which Brun–Titchmarsh counts as $O(1)$ primes; integrality
only gives $s\ge\max(t,\,V/(2\kappa R))$, $R$ = product of the remainder, i.e. $s\ge V^{1/2}$ unless $t\gtrsim\frac12\log V$, leaving $\sum_{t\gtrsim\log V}\mathrm{Sh}(t)/t^2$.
HEURISTIC: refining (F1) (the remainder then lies in a resolution-$V^{-1/2}$ shell, giving $\varepsilon\,\mathrm{Sh}(V^{1/2})$) is lower order, but (F2) gives
$\mathrm{Sh}(V)\gtrsim\mathrm{Sh}(\log V)/(\log V\log_2V)$, which is consistent only with $\mathrm{Sh}(V)\approx(\log V)^{-1+o(1)}$. So the ceiling of
pattern sieve + pinning + Brun–Titchmarsh + denominator integrality is **$x(\log x)^{-3+o(1)}$** (Theorem 2 attains it up to $\log_2$ powers).

**The next obstruction (precise).** In (F2) the true chance that a window of length $\eta<1$ contains a prime is $\approx\eta/\log$, not $O(1)$. Exploiting it
needs equidistribution modulo 1 of $Z(\rho)/\delta(\rho)$ ($Z\in\{X,Y\}$) over near-miss pairs $\rho=(d,e)$ of small primes with $0<\delta(\rho)\le\theta/P^+(\rho)$,
uniformly at scale $V^{-1/2}$, i.e. a count of solutions of $|2de\,s-Z'(\rho)/\delta'(\rho)|<\eta$ in primes $s$: a Diophantine statement about the rationals
$\sigma(d)(c+\sigma(e))$ near 1. Any bound $\mathrm{Sh}(V)\ll(\log V)^{-j}$ for the model shell at target 1 gives $x(\log x)^{-2-j+o(1)}$ by §§4–6 verbatim
(with $Q=V(\log V)^{1+j}$, $w_0,\mu,u_1$ scaled by $j$). The Dickman cap $V\le p^{1/u}$ only costs $\ell_2^{O(k)}$ per $k$, so it is not what stops the method;
if every $j$ were available the optimisation over $k\asymp L/\ell_2^{O(1)}$ would reach $x^{1-o(1)}$. The heuristic truth
at target 1 is $\mathrm{Sh}(V)\le V^{-c}$ (HEURISTIC: the generic shell mass is $\asymp1/V$; and exact atoms never occur at target 1: if $\gcd(d,e)=1$ and $\sigma(d)\sigma(e)=1$ then $d\mid e'$ and $e\mid d'$, which forces $e=d'$ and $d=e'$, a 2-cycle. Neither is used.)

## 9. Numerics

`theta.c` (in this directory; linear sieve to $10^8$, $\approx3$ s) and `theta_table.py` → `theta.out`: $\Theta(X;z,y)$ and $\Phi(X,z)$ for $X\in\{10^6,10^7,10^8\}$,
$z\in\{10,30,100,10^3,10^4\}$, $y\in\{10^3,\dots,10^8\}$. Against $A=X\prod_{p\le z}(1-1/p)$ (the bound used, §1.2): $\Phi/A\in[0.95,1.27]$ in every cell (largest at
$X=10^6$, $z=10^4$, i.e. Buchstab $e^\gamma\omega(1.5)$). $\Theta\le\Phi$ always. Against the Dickman shape $A\rho(\log X/\log y)$: ratio $\le1.27$ in all 90 cells,
typically $0.2$–$0.9$, and $\to0$ when $y$ is close to $z$ (the interval $(z,y]$ is then short; $A\rho$ is not a lower bound there). So the bound used holds
with constant $\le1.3$ in the tested ranges, and the Dickman shape is also numerically consistent there. The numerics only illustrate the constant of a classical bound; no proof relies on them.

## 10. Errata and corrections incorporated

- The constant in §2 and in the uniformity checklist is $6k^2(4k+1)$, that is $216$ for $k=2$ and $702$ for $k=3$ (not $200$); it is used only qualitatively.
- Lemma T's middle error term carries a factor $\kappa$ (it comes from $\Gamma(m)\le C\kappa\log_2V$), as does the corresponding term in Prop. E and in the assembly; lower order.
- $NM(t)$ carries a factor $2$ (the top prime $t$ may lie on either side); constants in D1 and D2 double and are absorbed in $C$.
- Lemma D2: the trivial bound is applied on the whole range $t<V_0$, as described in its proof; the cost $(\log(\kappa'X_m))^3\varepsilon$ is of lower order.
