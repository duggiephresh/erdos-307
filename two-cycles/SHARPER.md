# A sharper density bound for 2-cycles, and a frame bound

Date 2026-11-28. Claims C53 and C54. Status: REFEREED (the sieve and Brun–Titchmarsh citations were checked for form and
hypotheses, not line by line). The review is `../reviews/two-cycles-sharper/REVIEW.md`. Numerical evidence:
`model_conc.py` (output `model_conc.out`) and `keylemma_fine.py` (output `keylemma_fine.out`), run with `python3 -I`, numpy needed.

This note builds on `NOTES.md` (Theorem 1, the density-zero bound of C52). It uses its notation, its Reduction, the anatomy
$b=mp$, the window $J_m$ ((1.1) there), and the facts about $N_p=m'p+m$ (its §2) unchanged. Throughout, $\ell,p,q,r$ are primes,
$\sigma(n)=\sum_{\ell\mid n}1/\ell$, $P^+$ is the largest prime factor, $\log_k$ is the $k$-fold logarithm. The set counted is
conjecturally empty (it is the set of members of prime solutions of Erdős #307), so these are upper bounds for a set believed
to be empty. They do not decide #307.

## 0. Results

**Lemma M (model concentration).** Let $V\ge3$ and let $S$ be any set of primes $\le V$. Let $Z=\sum_{\ell\in S}X_\ell/\ell$ with
independent $X_\ell\sim\mathrm{Bernoulli}(q_\ell)$, $q_\ell=1/(\ell-1)$, and let $Q(Z;\lambda)=\sup_t\Pr[Z\in[t,t+\lambda]]$. Put
$$P_0(S):=\prod_{\ell\in S,\ \ell\ge3}\Bigl(1-\frac1{\ell-1}\Bigr).$$
Then for every $0<\lambda\le 1/V$
$$P_0(S)\ \le\ Q(Z;\lambda)\ \le\ C_M\,P_0(S),$$
with $C_M$ absolute. The lower bound is a statement about the model only (it is the atom $\{X_\ell=0\ \forall\ell\ge3\}$);
nothing is claimed about primes. If $S=\{\ell\le V:\ell\nmid mm'\}$, then $P_0(S)=A(V)\,E_m(V)$, where
$A(V)=\prod_{3\le\ell\le V}\frac{\ell-2}{\ell-1}\sim\frac{2e^{-\gamma}C_2}{\log V}$ ($C_2$ the twin-prime constant; $2e^{-\gamma}C_2\approx0.741$) and
$$1\le E_m(V):=\prod_{\substack{3\le\ell\le V\\ \ell\mid mm'}}\frac{\ell-1}{\ell-2}\ \ll\ \min\bigl(\log_2x,\ \log V\bigr)\qquad(mm'\le x^3).$$
So the concentration of the model at every scale $\le1/V$ is of order $E_m/\log V$. Kolmogorov–Rogozin's
$W^{-1/2}\asymp(\log_2V)^{-1/2}$, used in `NOTES.md`, is lossy by a factor of about $\log V/\sqrt{\log_2V}$. No exponential sums are
needed. The upper bound is the Erdős–Kátai "pinning" argument (§1).

**Lemma 3 (Key Lemma, sharp form).** Let $u(y):=10\log_2y/\log_3y$ and $V^*(y):=y^{1/u(y)}$. Let $x$ be large, $2\le m\le x$ squarefree,
$\exp(\sqrt{\log x})\le y\le x$, $3\le V\le V^*(y)$, and let $I$ be an interval with $|I|\le 1/(3V)$. Then
$$\#\{p\le y:\ p\nmid m,\ \sigma(m'p+m)\in I\}\ \le\ C_4\,\pi(y)\,\frac{E_m(V)}{\log V}.$$
At $V=\exp(\sqrt{\log y})$ this is $\pi(y)\,E_m/\sqrt{\log y}$, compared with $\pi(y)/\sqrt{\log_2x}$ in `NOTES.md`. At $V=V^*(y)$ it is
$\pi(y)\,E_m\,\log_2y/(\log y\,\log_3y)$.

**Theorem 2.** As $x\to\infty$,
$$\#\{n\le x:\ n''=n,\ n'\ne n\}\ \ll\ x\,\frac{(\log_2x)^2}{\log x}.$$
One factor $\log_2x$ comes from the worst-case excluded-prime factor $E_m$. The other comes from the window width $1/P^+(m)$
summed over $P^+(m)$ (§4). This improves Theorem 1 ($x\log_4x/\sqrt{\log_2x}$) by almost a full factor $\log x$.

**Proposition 4 (frame bound).** For $0<\alpha,\beta<1$, the number of 2-cycles $\{a,b\}$ with $b<a$, $b\le x$,
$P^+(b)>x^\alpha$ and $P^+(a)>x^\beta$ is at most $(\log_3x+C)\,x^{2-\alpha-\beta}$.

## 1. Proof of Lemma M

*Reduction to a deterministic sum.* Let $S'=S\setminus\{2\}$ and $c_2=\tfrac12\cdot\mathbf 1_{2\in S}$ (recall $q_2=1$). For
$F\subseteq S'$,
$$\Pr[\{\ell\in S':X_\ell=1\}=F]=\prod_{\ell\in F}q_\ell\prod_{\ell\in S'\setminus F}(1-q_\ell)=P_0(S)\,g(F),\qquad g(F):=\prod_{\ell\in F}\frac{q_\ell}{1-q_\ell}=\prod_{\ell\in F}\frac1{\ell-2}.$$
Write $d=\prod_{\ell\in F}\ell$, $f(d)=\sum_{\ell\mid d}1/\ell$ and $g(d)=g(F)$. Then
$\Pr[Z\in I]=P_0(S)\sum_{d\mid\prod S'} g(d)\,\mathbf 1[f(d)\in I-c_2]$. Since all terms are $\ge0$,
$$\Pr[Z\in I]\le P_0(S)\,G(I-c_2),\qquad G(J):=\sum_{\substack{d\ \text{odd squarefree}\\ P^+(d)\le V,\ f(d)\in J}}g(d).$$
The lower bound $Q(Z;\lambda)\ge\Pr[Z=c_2]=P_0(S)$ is immediate. So it suffices to prove the following.

**Claim.** $G(J)\le C_M$ for every interval $J$ of length $\lambda\le1/V$.

*Proof (pinning the largest prime).* The term $d=1$ contributes at most $1$. Every $d>1$ is $d=d_1\ell$ with
$\ell=P^+(d)>P^+(d_1)$ (put $P^+(1)=1$). Fix $d_1$. The admissible $\ell$ satisfy $1/\ell\in J-f(d_1)$, an interval of length
$\lambda$. Let $\ell_0$ be the least admissible prime, if there is one, so that $\ell_0>P^+(d_1)$. All admissible $\ell$ lie in
$[\ell_0,V]$ and satisfy $1/\ell\ge1/\ell_0-\lambda$. Their total weight is $M(d_1):=\sum 1/(\ell-2)\le 3\sum1/\ell$.

* Case A: $\ell_0\ge1/(2\lambda)$. Then $\ell_0\ge V/2$ and, by Chebyshev, $M(d_1)\le3\sum_{V/2\le\ell\le V}1/\ell\le C/\log V$.
* Case B: $\ell_0<1/(2\lambda)$. Put $w:=\lambda\ell_0<1/2$. Then every admissible $\ell$ satisfies
  $\ell\le\ell_0/(1-w)\le\ell_0+H$ with $H:=2\lambda\ell_0^2$. The number of primes in $[\ell_0,\ell_0+H]$ is at most
  $2+4H/\log(2+H)$. For $H<4$ count odd integers. For $H\ge4$ use Brun–Titchmarsh in the Montgomery–Vaughan form
  $\pi(X+H)-\pi(X)\le2H/\log H$. Hence $M(d_1)\le 6/\ell_0+24w/\log(2+2w\ell_0)$. Since $\lambda\le1/V$ we have $w\le\ell_0/V$.
  - If $w\le V^{-1/4}$, the second term is $\le 24V^{-1/4}/\log2$.
  - Otherwise $\ell_0\ge wV>V^{3/4}$, so $w\ell_0>V^{1/2}$ and the second term is $\le 24/\log V$.

  In both sub-cases $M(d_1)\le 6/\ell_0+C/\log V$.

So $M(d_1)\le 6/P^+(d_1)+C/\log V$ for $d_1>1$, and $M(1)\le2+C/\log V$. Summing,
$$G(J)\le 3+\sum_{d_1}g(d_1)\frac{C}{\log V}+6\sum_{d_1>1}\frac{g(d_1)}{P^+(d_1)}.$$
By Mertens, $\sum_{P^+(d_1)\le V}g(d_1)\le\prod_{3\le\ell\le V}\frac{\ell-1}{\ell-2}\ll\log V$. Also
$\sum_{d_1>1}g(d_1)/P^+(d_1)=\sum_q\frac1{q(q-2)}\prod_{3\le\ell<q}\frac{\ell-1}{\ell-2}\ll\sum_q\frac{\log q}{q^2}<\infty$.
So $G(J)\le C_M$. $\square$

*The factor $P_0$.* We have $\frac{\ell-2}{\ell-1}=(1-\frac1\ell)(1-\frac1{(\ell-1)^2})$, which gives the asymptotics of $A(V)$. For
$E_m$: $\frac{\ell-1}{\ell-2}=\frac{\ell}{\ell-1}\bigl(1+\frac1{\ell(\ell-2)}\bigr)$, so $E_m\ll\prod_{\ell\mid mm'}\frac{\ell}{\ell-1}\ll\log_2(mm')\ll\log_2x$.
Also $E_m\le\prod_{3\le\ell\le V}\frac{\ell-1}{\ell-2}\ll\log V$.

*Remarks.*
1. The bound is uniform in $S$ because $S$ enters only through $P_0$. The sum $G$ was extended over all $V$-smooth odd $d$.
2. The bound does not depend on $\lambda\in(0,1/V]$. Below scale $1/V$ the law of $Z$ is dominated by its atoms
   $c_2+f(F)$, of mass $P_0\,g(F)$.
3. This is the Kubilius-model form of the Erdős–Kátai theorem (prior art, §6).

## 2. Proof of Lemma 3

The proof is that of Lemma 2 in `NOTES.md` with $V$ now a free parameter, $3\le V\le V^*(y)$, and $z:=y^{1/10}$ as before. Note
$u(y)>10$ for large $y$, so $V<z$. The sieve level does not rise: in step (c) the pattern sieve is applied exactly as in `NOTES.md`,
with sifting range $\ell<z$ and $X=y/d_E\ge y^{3/4}$. The choice $V\le y^{1/u}$ only caps the primes $\ell\le V$ that enter the
model. The only property of $V$ used in steps (c) and (d) is $V<z$, together with $d_E\le y^{1/4}$, and their constants do not
depend on $V$ or $m$. So steps (c) (the pattern sieve, $A(E)\le C_1\pi(y)\mu(E)$ for $d_E\le y^{1/4}$) and (d) (assembly into
$C_1\pi(y)\Pr_\mu[Z\in I^*]$ with $|I^*|\le 2/(3V)$) are unchanged.

The steps that change are exactly the following; the list is complete.

* *(a) Tail.* The estimate is unchanged in form: $\sum_p\sigma^{(V,\sqrt y]}(N_p)\le\frac{4y}{\log y}\sum_{\ell>V}\frac1{\ell(\ell-1)}\le\frac{C\pi(y)}{V\log V}$.
  The primes $>\sqrt y$ contribute $<\frac{6\log x}{\log y}y^{-1/2}$ per $p$. Markov at threshold $1/(3V)$ leaves at most
  $\pi(y)\bigl(C/\log V+18V\frac{\log x}{\log y}y^{-1/2}\bigr)\le C'\pi(y)/\log V$ exceptional $p$, using $V\le y^{1/10}$ and
  $\log x\le(\log y)^2$. What changes is the endpoint comparison: the exceptional count is compared with $\pi(y)/\log V$ rather than
  with $\pi(y)(\log x)^{-1/5}$.
* *(b) Large smooth part.* The count is $\le3\pi(y)\sum_{d>y^{1/4},\,P^+(d)\le V,\,\mu^2(d)=1}1/\phi(d)$ (as in `NOTES.md`; $d\le Vy^{1/4}\le y^{1/3}$).
  The sum increases with $V$, so take $V=V^*$, $\log y/\log V=u:=u(y)$. Rankin with $\alpha=\log u/\log V$ gives
  $\ell^\alpha\le u$ for $\ell\le V$ and $y^{-\alpha/4}=e^{-(u\log u)/4}$, and
  $$\prod_{\ell\le V}\Bigl(1+\frac{\ell^\alpha}{\ell-1}\Bigr)\le\exp\Bigl(\log_2V+O(1)+2\sum_{\ell\le V}\frac{\ell^\alpha-1}{\ell}\Bigr)\ll\log V\cdot e^{Cu/\log u}.$$
  The last step uses Chebyshev on the ranges $e^k<\ell\le e^{k+1}$:
  $\sum_{\ell\le V}(\ell^\alpha-1)/\ell\ll\sum_{k\le\log V}(e^{\alpha(k+1)}-1)/\max(k,1)\ll\int_0^{\log u}\frac{e^s-1}{s}ds+1\ll u/\log u$
  (the standard Rankin computation, cf. Tenenbaum III.5). With $u=10\log_2y/\log_3y$ we get
  $\frac u4\log u\ge2.4\log_2y$ (asymptotically) and $Cu/\log u=o(\log_2y)$. So the exceptional count is $\ll\pi(y)\log V(\log y)^{-2.3}\le\pi(y)/\log V$.
* *Small primes.* The primes $p\le z$ number $\pi(y^{1/10})\le\pi(y)/\log V$, again compared with $\pi(y)/\log V$.
* *(e) replaced by Lemma M.* $\Pr_\mu[Z\in I^*]\le Q(Z;2/(3V))\le C_MP_0(S)=C_MA(V)E_m(V)\le C\,E_m(V)/\log V$.
* *(f) dropped.* The lower bound for $W_m(V)$ is no longer needed, since $P_0$ is evaluated directly.

Since $E_m\ge1$, all exceptional sets are absorbed:
$\#\{\dots\}\le\pi(y)\bigl(C_1C\,E_m/\log V+C''/\log V\bigr)\le C_4\pi(y)E_m(V)/\log V$. $\square$

## 3. Two summation lemmas

Here $\pi(t)\le2t/\log t$ for $t\ge2$, and $\Psi(X,Y)\ll Xe^{-v/2}$ with $v=\log X/\log Y$, uniformly for $X\ge Y\ge2$
(Tenenbaum III.5 Thm 1, as in `NOTES.md`).

**Lemma S1.** $\displaystyle S_1:=\sum_{\substack{m:\ 23\le P^+(m)<x/m}}\frac{\pi(x/m)}{\log P^+(m)}\ll\frac{x\log_2x}{\log x}.$

*Proof.* Write $m=kr$ with $r=P^+(m)$ and $P^+(k)<r$. The condition $x/m>r$ gives $k<x/r^2$, so $r<\sqrt x$. Then
$S_1\le\sum_{23\le r<\sqrt x}\frac{2x}{r\log r}T(r)$ with $T(r):=\sum_{k<x/r^2,\,P^+(k)<r}\frac1{k\log(x/(kr))}$. We show $T(r)\ll\log r/\log x$.
This gives $S_1\ll\frac{x}{\log x}\sum_{r<\sqrt x}\frac1r\ll\frac{x\log_2x}{\log x}$.

* If $r>x^{1/4}$: $\log(x/(kr))>\log r\ge\frac14\log x$ and $\sum_{k<x}1/k\le1+\log x$, so $T(r)\ll1\ll\log r/\log x$.
* If $r\le x^{1/4}$, split $k$ at $K:=\sqrt x/r\ge x^{1/4}$.
  - For $k\le K$: $\log(x/(kr))\ge\frac12\log x$ and $\sum_{P^+(k)<r}1/k\ll\log r$.
  - For $k>K$: $\log(x/(kr))>\log r$. Rankin with $\beta=1/\log r$ gives
    $\sum_{k>K,P^+(k)<r}1/k\le K^{-\beta}\prod_{\ell<r}(1-\ell^{\beta-1})^{-1}\ll e^{-\log x/(4\log r)}\log r$, because
    $\sum_{\ell<r}(\ell^\beta-1)/\ell\le(e-1)\sum_{\ell<r}\frac{\log\ell}{\ell\log r}\ll1$. So this part of $T(r)$ is $\ll e^{-v/4}\le C/v$ with $v=\log x/\log r$.

  Both parts are $\ll\log r/\log x$. $\square$

**Lemma S2.** $\displaystyle S_2:=\sum_{m:\ P^+(m)<x/m}\frac{\pi(x/m)}{\log(x/m)}\ll\frac{x}{\log x}.$

*Proof.* The terms with $m\le\sqrt x$ contribute $\le\frac{8x}{\log^2x}(1+\frac12\log x)$. For $m>\sqrt x$ put $Y=x/m\in(2^{j-1},2^j]$, $j\ge2$.
Then $P^+(m)<2^j$, and $\sum1/m$ over this block is $\le\frac{2^j}{x}\Psi(x/2^{j-1},2^j)\ll e^{-v_j/2}$ with $v_j\ge\frac{\log x}{2j\log2}$.
The block contributes $\ll x\,e^{-L/(4j)}/j^2$ with $L=\log x/\log 2$. Since $\sum_{j\ge1}e^{-L/(4j)}j^{-2}\le\int_0^\infty e^{-L/(4t)}t^{-2}dt+2\max_t(\cdot)\ll1/L$,
the total is $\ll x/\log x$. $\square$

## 4. Proof of Theorem 2

By the Reduction in `NOTES.md` it suffices to bound $\#\mathcal B(x)$. Write $b=mp$ with $p=P^+(b)$, $r=P^+(m)<p$ and $y=x/m$, so that
$r<p\le y$. The cases below cover $\mathcal B(x)$.

1. *$p\le\exp(\sqrt{\log x})$.* Then $b$ is smooth, and there are $\le\Psi(x,e^{\sqrt{\log x}})\ll xe^{-\sqrt{\log x}/2}$ such $b$.
2. *$r\le19$.* At most $\sum_{P^+(m)\le19}\pi(x/m)\le\frac{4x}{\log x}\prod_{\ell\le19}(1-\frac1\ell)^{-1}+\sqrt x(\log x)^{8}\ll x/\log x$.
   The first term covers $m\le\sqrt x$. For $m>\sqrt x$ each term is $\le\sqrt x$, and there are $\le(\log x)^8$ such $m$.
3. *$p>\exp(\sqrt{\log x})$ and $r\ge23$.* Fix $m$ and put $V_m:=\min(r/7,\,V^*(y))\ge3$.
   - Then $y\ge p>\exp(\sqrt{\log x})$, and by (1.1) in `NOTES.md`, $|J_m|<\frac9{4r}<\frac7{3r}\le\frac1{3V_m}$.
   - Every such $b=mp$ gives a prime $p\le y$, $p\nmid m$, with $\sigma(m'p+m)\in J_m$. Lemma 3 with $I=J_m$ bounds their
     number by $C_4\pi(y)E_m/\log V_m$, where $E_m\ll\log_2x$.
   - Since $\log(r/7)\ge\frac13\log r$ for $r\ge23$, and $u(y)\le u(x)$, we have
     $1/\log V_m\le3/\log r+u(x)/\log(x/m)$.
   - Summing over the $m$ with $r<x/m$ (only these have admissible $p$), Lemmas S1 and S2 give
   $$\#\text{case 3}\ll\log_2x\,\Bigl(S_1+u(x)S_2\Bigr)\ll\frac{x(\log_2x)^2}{\log x}+\frac{x\,(\log_2x)^2}{\log x\,\log_3x}.$$

Altogether $\#\mathcal B(x)\ll x(\log_2x)^2/\log x$. $\blacksquare$

## 5. Proof of Proposition 4, and how it combines with Theorem 2

**Proof.** Let $b=mp$ and $a=kr$ with $p=P^+(b)$ and $r=P^+(a)$.
- Both $b,a$ are squarefree and neither is prime: a prime $a$ would give $b=a'=1$. So $m'=m\sigma(m)$ and $k'=k\sigma(k)$.
- The cycle equations $a=b'$ and $b=a'$ read
  $$kr-m'p=m,\qquad mp-k'r=k.$$
- If $mk\ne m'k'$, this linear system determines $(p,r)$ from $(m,k)$.
- If $mk=m'k'$, then $\sigma(m)\sigma(k)=1$. Multiplying the first equation by $\sigma(k)$ gives $k'r=mp+\sigma(k)m$, while the
  second gives $k'r=mp-k$. Hence $\sigma(k)m=-k<0$, which is impossible.
- So $\{a,b\}\mapsto(m,k)$ is injective. Moreover $m=b/p<x^{1-\alpha}$, and $k=a/r<a\,x^{-\beta}\le(\log_3x+C)x^{1-\beta}$
  because $a=b\sigma(b)$ and $\sigma(b)\le\log_3x+C$. $\square$

**Combined bound by range (commentary; Theorem 2 does not use it).** Write $P^+(b)=x^{\alpha}$ and $P^+(a)=x^{\beta}$.

| range | bound | tool |
|---|---|---|
| $\alpha+\beta\ge1+\varepsilon$ | $x^{1-\varepsilon+o(1)}$ | Prop. 4 (power saving) |
| $\alpha+\beta\ge1+\frac{2\log_2x}{\log x}$ | $\ll x/\log x$ | Prop. 4 |
| $\alpha\le1/u_0$, $u_0=\log_2x/\log_3x$ | $\Psi(x,x^{1/u_0})=x(\log x)^{-1+o(1)}$ | smooth numbers |
| everything else, in particular $\alpha+\beta\le1$ | $x(\log_2x)^2/\log x$ | Theorem 2 |

The bottleneck is $\alpha+\beta\le1$, for example $\alpha\approx\beta\approx\frac12$, or $\alpha$ large with $\beta$ small. That
range contains a positive proportion of the integers if $b$ and $b'$ behave independently, so it has no trivial saving. Prop. 4
says nothing there: the number of pairs $(m,k)$ is about $x^{2-\alpha-\beta}\ge x$. There is one condition beyond $a=b'$ (namely
$a'=b$). Theorem 2 uses it at resolution $1/P^+(m)$, and Prop. 4 uses its exactness only when the two largest primes together
exceed $x$.

## 6. Prior art (checked 2026-11-28; primary texts read where noted)

* **Model step: classical.** Erdős–Kátai, *On the concentration of distribution of additive functions*, Acta Sci. Math.
  (Szeged) 41 (1979) 295–305. Their theorem, as quoted in Koukoulopoulos, Acta Arith. 162 (2014), Thm 1.1 (primary text
  read): if $\sum_{p>t}|f(p)|/p\ll t^{-1/A}$ and $|f(p_1)-f(p_2)|\gg p_2^{-B}$, then $Q_F(\epsilon)\asymp1/\log(1/\epsilon)$.
  For $f(p)=1/p$ both hypotheses hold ($A=1$, $B=2$). So the integer law of $\sum_{p\mid n}1/p$ has concentration
  $\asymp1/\log(1/\epsilon)$. It builds on Erdős (Ann. Math. 1946; Pacific J. Math. 1974) and Tjan (Litovsk. Mat. Sb. 1966).
  - Diamond–Rhoads (1984) and Toulmonde (Acta Arith. 121 (2006) 367–402) give finer moduli of continuity for $\log(n/\phi(n))$.
  - Tenenbaum, Proc. Steklov 276 (2012) (primary text read) uses for shifted primes the model weights $k(p^\nu)=(p-2)p^\nu/(p-1)$.
    This is our $g$, i.e. $\mathrm{Bernoulli}(1/(p-1))$.
  - Lemma M is the finite-$V$, arbitrary-excluded-set version, proved self-contained in §1 because uniformity in $S$ is needed.
* **Shifted primes.** Elliott, Bull. AMS 27 (1992) 273–278 (primary text read; full version Acta Math. 173 (1994) 1–35),
  Theorem 1: $Q_h\ll W(x)^{-1/2}$ for $f(p+a)$, with Ruzsa's $W$. Applied to $f/\epsilon$ with $f(p)=1/p$, this gives only
  $(\log_2(1/\epsilon))^{-1/2}$, the same as the Kolmogorov–Rogozin bound of `NOTES.md`. The shift is a fixed integer $a$, not
  $m'p+m$ with coefficients up to $x$, and the proof uses Bombieri–Vinogradov-type mean values for multiplicative
  functions. Timofeev's earlier bound is weaker. No published theorem was found that gives $1/\log$-type concentration for
  additive functions on $\ell p+c$ uniformly in large coefficients. So the pattern sieve of `NOTES.md` plus Lemma M is still needed.
* **Not read:** the Erdős–Kátai 1979 paper itself (statement taken from Koukoulopoulos), Elliott's Acta paper, Toulmonde's text,
  de la Bretèche–Tenenbaum 2012, and S. Wong, Acta Arith. 84 (1998) (shifted twin primes; related, of Elliott type, not read).
  Erdős 1955 and Pomerance 1981 (amicable numbers) use divisor-sum structure, a different method.
* **Credit.** The technique is the Erdős–Kátai argument in model form (Erdős–Kátai 1979; Koukoulopoulos 2014), combined with the
  one-sided pattern sieve of `NOTES.md`. The theorem is new as far as checked.

## 7. Where the method stops

1. **The atom floor per $m$.** For fixed $m$ the pattern method can never beat $\pi(y)\,P_0\asymp\pi(y)E_m/\log V\ge\pi(y)/\log y$.
   The model attains it: $Q=P_0$ exactly, and numerically on primes $Q(\sigma^{\le V}(N_p);1/V)/P_0\in[0.997,1.013]$. With
   $V\le y^{1/u}$ the floor is $\pi(y)u/\log y$.
2. **Window resolution.** The window $J_m$ has width $\asymp1/r$, $r=P^+(m)$, so $V\le r/7$ is forced. Summing $1/\log r$ over
   $m$ gives the bound $S_1\ll x\log_2x/\log x$ (only $\ll$ is proved or needed). This loss comes from the window width, not from the sieve.
3. **$E_m$.** Worst case $\log_2x$ (when $mm'$ is divisible by many small primes). To remove it on average one would need
   $\sum_m\pi(x/m)E_m/\log V_m\ll$ the same sum without $E_m$, i.e. equidistribution of $m'=\sum_{q\mid m}m/q$ modulo
   small primes over $m$. This is plausible but not proved here.
4. **The level $V$ is not the bottleneck.**
   - The pattern sieve works for any $V<y^{1/10}$: moduli $d_E\le y^{1-\delta}$ need only Brun–Titchmarsh, since only upper bounds are used.
   - What limits $V$ is step (b). The $p$ whose $V$-smooth part of $N_p$ exceeds $y^{1-\delta}$ have proportion
     $\approx\rho(u)$, a Dickman-type quantity. That is a smooth-number phenomenon, not a distribution-of-primes one.
   - So Bombieri–Vinogradov (averaged over $m$) does not help. At $V=y^c$ the exceptional set has positive proportion.
   - The $u$-loss ($\log_2/\log_3$) is anyway dominated by items 2–3.
5. **Beyond $1/\log x$.** No parity barrier applies: every sieve input is an upper bound. The floor in item 1 is reached only
   when $J_m$ (near $1/\sigma(m)$) contains an atom $c_2+f(F)$ with $F$ a small set of small primes. For example
   $1/\sigma(m)\approx\tfrac12$ allows $N_p=2\cdot(\text{rough})$. $J_m$ never contains the atom at $0$, because
   $1/\sigma(m)\ge1/(\log_3x+C)$.
   - Beating $x/\log x$ would need to average, over $m$, the distance from $1/\sigma(m)$ to the heavy atoms at scale $1/r$. That
     is itself an Erdős–Kátai concentration problem for $\sigma(m)$ on integers, so a second-level saving looks plausible.
   - Alternatively, a joint use of the second-largest primes of both members, choosing for each cycle the parametrisation with the
     larger second prime, would attack item 2.
   - Neither is proved here.
6. **Model numerics agree with Lemma M.** In `model_conc.out` (Monte Carlo, $10^7$–$2\cdot10^7$ samples, $V=10^3$ to $10^6$),
   $Q(Z;1/V)/P_0=1.000$–$1.002$ in every case. $P_0\log V\approx0.74$, and $W^{-1/2}$ lies between 0.61 and 1.33.
   `keylemma_fine.out` (24 squarefree $m\le10^4$, $p\le10^6$, $V=10^3$) gives $Q/P_0\in[0.997,1.013]$ on primes. These are small
   scales: they confirm $Q\approx P_0$, not the asymptotics.

## References

* [NOTES] `NOTES.md` in this folder (C52), with its references: [UÅ], [HR], Montgomery–Vaughan, Tenenbaum, Kolmogorov–Rogozin.
* P. Erdős, J. Kátai, Acta Sci. Math. (Szeged) 41 (1979) 295–305 (not read).
* D. Koukoulopoulos, Acta Arith. 162 (2014) 223–241, Thm 1.1 (read).
* P. D. T. A. Elliott, Bull. AMS 27 (1992) 273–278 (read); Acta Math. 173 (1994) 1–35 (not read).
* G. Tenenbaum, Proc. Steklov Inst. Math. 276 (2012) (read); Introduction to Analytic and Probabilistic Number Theory, III.5.
