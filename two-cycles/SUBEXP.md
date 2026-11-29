# A sub-exponential density bound for 2-cycles: $x\exp(-(1/\sqrt6+o(1))\sqrt{\log x\log\log x})$

Date 2026-11-28. Claim C61. Status: REFEREED (two independent passes; the review is `../reviews/two-cycles-subexp/REVIEW.md`).
The first pass found a gap in the case analysis (now rewritten with the L/M/S partition of §4), two minor gaps in Lemma 2 and
a citation to repair, all incorporated below; the second pass found no gap that affects the result. Numerical sanity
checks are `check_lemmas.py`, `check_weil.py` (first pass), `check3.py` (second pass) in the review directory and `kloost_check.py`,
`lemma2_check.py` here. No step of the proof depends on them.

The set counted, $\{n : n''=n\ne n'\}$, is conjecturally empty (it is the set of members of prime solutions of Erdős #307),
so this is an upper bound for a set believed to be empty. It does not decide #307. It builds on `WINDOW.md` (cited as [W]).

Notation as in [W]: $\ell,p,q,r$ primes; for squarefree $n$, $\sigma(n)=\sum_{\ell\mid n}1/\ell$, so $n'=n\sigma(n)$;
$L=\log x$, $\log_2=\log\log$, $\log_3=\log\log\log$, $\lg$ the logarithm to base 2; $P^+(n)$ the largest prime factor; $\omega(n)$ the number of prime
factors; $\tau$ the divisor function; $e(t)=e^{2\pi it}$; $\Psi(y,z)=\#\{n\le y:P^+(n)\le z\}$;
$N(x)=\#\{n\le x:n''=n\ne n'\}$. For $q\ge1$ and $\gcd(n,q)=1$, $\bar n$ denotes the inverse of $n$ mod $q$ (the
modulus is always stated).

## 0. Result

**Theorem.** $N(x)\le x\exp\bigl(-(\tfrac1{\sqrt6}+o(1))\sqrt{\log x\,\log_2x}\bigr)$ as $x\to\infty$.

$1/\sqrt6\approx0.408$, against $1/(2\sqrt2)\approx0.354$ in Corollary 1 of [W]. Same shape; only the constant improves.
Precisely, we prove: for every fixed $\varepsilon\in(0,\frac1{12}]$,
$$N(x)\le x\exp\Bigl(-\bigl(\tfrac{1-2\varepsilon}{\sqrt6}+o_\varepsilon(1)\bigr)\sqrt{L\log_2x}\Bigr),\tag{0.1}$$
and letting $\varepsilon\downarrow0$ gives the theorem (for each $\eta>0$ pick $\varepsilon$ with $2\varepsilon/\sqrt6<\eta/2$).

**Where the gain comes from.** In [W] the count of primes $p$ in one class mod $d^2$ costs "$P/d^2+1$"; the $+1$, summed over
$d\le D_2$, is the term $xD_2/P$ that forces $\theta=\frac14$. Here, when a cycle member has many ($k$) primes in $(z,Z]$, we
count $k$-tuples of such primes satisfying one congruence $\sum\bar p_i\equiv C\pmod{d^2}$, and the $+1$ is replaced by a
Kloosterman (Estermann) error that becomes negligible as $k$ grows, as long as $d<z^{1-o(1)}$. That lifts $\theta$ to
$\frac13$, and $c=\sqrt{\theta/2}=1/\sqrt6$.

## 1. What is used from [W], and cited results

**From [W] (refereed):**
- **[W] Lemma 1.1** (from Ufnarovski–Åhlander, Theorems 4 and 5): in a 2-cycle $\{a,b\}$ both members are squarefree,
  $\gcd(a,b)=1$, $\sigma(a)\sigma(b)=1$, and the smaller member $b$ has $\sigma(b)>1>\sigma(a)$.
- **[W] Lemma 1.2**: $(\ell M)'\equiv M\pmod\ell$; hence $a\equiv\ell b\pmod{\ell^2}$ for $\ell\mid a$ and $b\equiv\ell a\pmod{\ell^2}$
  for $\ell\mid b$.
- **[W] Theorem 2** (from [W] Lemma 2.1 + Prop. 3.1): if $\{a,b\}$ is a 2-cycle, $b<a$, $\Delta\ge1$ an integer, $\Delta<a$,
  $K=\max(1,\log a/\log(2\Delta^2))$, then $a$ has a divisor in $(\Delta,2\sigma(b)K\Delta^3]$ or $b$ has a divisor in $(\Delta,2K\Delta^3]$.
- **[W] Lemmas 4.1, 4.2** (Counts 1, 2): with $\mathcal C(x)$ the set of 2-cycles $\{a,b\}$, $b<a$, $b\le x$, $p=P^+(b)$,
  $r=P^+(a)$: for $P,R\ge1$, integers $1\le D_1<D_2$ (real $D_2$ allowed), the number of cycles in $\mathcal C(x)$ with
  $p\in(P,2P]$ and a divisor of $a$ in $(D_1,D_2]$ is $\le x/D_1+x(D_2-D_1)/P$; with $r\in(R,2R]$ and a divisor of $b$ in
  $(D_1,D_2]$ it is $\le Xx/D_1+Xx(D_2-D_1)/R$.
- **[W] §4/§6.1 setup**: $N(x)\le2\#\mathcal C(x)$; for $\{a,b\}\in\mathcal C(x)$, $\sigma(b)\le X=X(x)$ and $a=b\sigma(b)\le Xx$,
  where $X(x)=\sum_{i\le k(x)}1/p_i$, $k(x)=\max\{k:p_1\cdots p_k\le x\}$. By Mertens, $X\ll\log_3x$ (no closed form for $X$ is used).
- [W] Lemma 1.3 is re-derived (in $k$-prime form) as Lemma 1 below; it is not used separately.

**Cited results (not proved here).**
- **[E] Estermann (1961).** T. Estermann, *On Kloosterman's sum*, Mathematika 8 (1961) 83–86. For every $q\ge1$ and integers
  $u,v$, the Kloosterman sum $K(u,v;q)=\sum_{x\bmod q,\ (x,q)=1}e((u\bar x+vx)/q)$ satisfies
  $|K(u,v;q)|\le\tau(q)\,q^{1/2}\gcd(u,v,q)^{1/2}$, for all moduli $q$, prime powers included (Weil's bound for prime $q$
  and Salié/elementary evaluation for higher prime powers, glued by twisted multiplicativity). We use only the case
  $\gcd(u,q)=1$: $|K(u,v;q)|\le c_E\,\tau(q)\,q^{1/2}$ with $c_E=1$. *Verification status:* bibliographic data confirmed (Mathematika 8 (1961) 83–86). The primary paper was not reached; the
  statement is confirmed through secondary quotations of Iwaniec–Kowalski, *Analytic Number Theory* (AMS 2004), Cor. 11.12,
  valid for every modulus $q\ge1$ (Korolev, arXiv 1612.05905, quotes it in the form $\sqrt{\gcd(m,n,q)}\,q^{o(1)}$; Wikipedia's
  "Kloosterman sum" page states the form with $\gcd(a,b,m)$ in place of its square root, which agrees with ours when the gcd is 1).
  Numerically checked for **all** $q\le300$ and all $u,v$ (`kloost_check.py`, `kloost_check.out`: the maximum of
  $|K|/(\tau(q)q^{1/2}\gcd(u,v,q)^{1/2})$ is $1$, attained only at $q=1$). The review extended the check: for $\gcd(u,q)=1$, moduli
  $2^9,\dots,2^{12}$ give $\max|K|/\sqrt q=2\sqrt2<\tau(q)$; odd prime powers up to $3^8,5^5,7^4,11^3,13^3$ give $2.000$; and for mixed
  moduli up to $44100=(2\cdot3\cdot5\cdot7)^2$ the worst ratio $|K|/(\tau(q)\sqrt q)$ is $0.50$. **Robustness:** the proof below works verbatim with any constant $c_E$, or even with
  $c_E=\tau(q)^{O(1)}$; only the $o(1)$ changes. So the exact form of the constant is not load-bearing.
  (Weil, *On some exponential sums*, PNAS 34 (1948) 204–207, is the prime-modulus case.)
- **[Ψ] Smooth numbers** (the same input as [W] §5): $\Psi(w,z)\le w\exp(-(1+o(1))u\log u)$, $u=\log w/\log z$, uniformly as
  $u\to\infty$ in $z\ge(\log w)^2$. Canfield–Erdős–Pomerance, J. Number Theory 17 (1983) 1–28 (asymptotic form); the upper
  bound alone follows from Rankin's method (de Bruijn; Tenenbaum, *Introduction to analytic and probabilistic number theory*,
  III.5). Not re-read.
- **Mertens**: $\sum_{p\le t}1/p=\log_2t+B+O(1/\log t)$.
- Elementary facts: $|\sum_{n\in J}e(n\alpha)|\le1/(2\|\alpha\|)$ for an interval $J$ and $\alpha\notin\mathbb Z$;
  the Ramanujan sum $c_q(u)=\sum_{(x,q)=1}e(ux/q)=\mu(q)$ for $\gcd(u,q)=1$; $p_1\cdots p_j\ge j!$.

## 2. New lemmas

### Lemma 1 (the cycle congruence for several primes)

Let $\{a,b\}$ be a 2-cycle. Then, for every prime $\ell\mid a$, $\sigma(b)\equiv\ell\pmod{\ell^2}$, and for every prime
$\ell\mid b$, $\sigma(a)\equiv\ell\pmod{\ell^2}$. (Here $\sigma(b)=b'/b$ is read in $\mathbb Z/\ell^2$, where $b$ is a unit.)

Consequently: for squarefree $m\ge1$ and squarefree $d$ with $\gcd(d,m)=1$ let $C_d(m)\in\mathbb Z/d^2$ be the unique class with
$C_d(m)\equiv\ell-\sigma(m)\pmod{\ell^2}$ for all $\ell\mid d$ (CRT; $\sigma(m)=m'\bar m$). If $b=m\,p_1\cdots p_k$ with distinct
primes $p_i\nmid m$, and $d\mid a$ is squarefree, then $\gcd(d,m p_1\cdots p_k)=1$ and
$$\sum_{i=1}^k\bar p_i\equiv C_d(m)\pmod{d^2}.$$
Symmetrically, if $a=m_a r_1\cdots r_k$ and $d\mid b$ squarefree, then $\sum\bar r_i\equiv C_d(m_a)\pmod{d^2}$ (same function $C_d$).

*Proof.* Let $\ell\mid a$. By [W] Lemma 1.1, $\gcd(a,b)=1$, so $\ell\nmid b$ and $b$ is a unit mod $\ell^2$. By [W] Lemma 1.2,
$a\equiv\ell b\pmod{\ell^2}$. Since $b$ is squarefree and $a=b'$, $a=b\sigma(b)$ as integers ($b'=\sum_{q\mid b}b/q$). So
$b\sigma(b)\equiv\ell b$, and multiplying by $\bar b$ gives $\sigma(b)\equiv\ell\pmod{\ell^2}$. The case $\ell\mid b$ is the same
with the roles exchanged ($b\equiv\ell a$, $b=a\sigma(a)$, $\ell\nmid a$). For the consequence: $\gcd(d,b)=1$ because $d\mid a$;
$\sigma$ is additive over coprime squarefree factors, $\sigma(b)=\sigma(m)+\sum_i 1/p_i$, and in $\mathbb Z/\ell^2$
$1/p_i=\bar p_i$, $\sigma(m)=m'\bar m$. So $\sum\bar p_i\equiv\ell-\sigma(m)\pmod{\ell^2}$ for each $\ell\mid d$; the moduli
$\ell^2$ are pairwise coprime and CRT gives the class mod $d^2$. $\square$

*Remarks.* (i) For $k=1$ this is [W] Lemma 1.3 ($\bar p\equiv C_d(m)\iff p\equiv\overline{C_d(m)}=c_d(m)$; this is the congruence
$m'p+m\equiv\ell mp\pmod{\ell^2}$ of [W] Lemma 1.3, divided by $mp$). (ii) Nothing assumes $\ell\ne2$ or $\ell\ne P^+(a)$. (iii) The algebra was checked
numerically (0 mismatches in 138,689 random cases; `check_lemmas.py` in the review). (iv) The mod-$\ell$ content (with $\ell\nmid a$ replaced
by $\ell\mid a'$) is Bonfioli's lem:anatomy; see §7.

### Lemma 2 (pointwise bound for one incomplete sum)

Let $d\ge1$ be squarefree, $q=d^2$, $P\ge1$, $I=(P,2P]$, and for $h\in\mathbb Z$
$$S(h)=\sum_{n\in I,\ (n,d)=1}e\bigl(h\bar n/q\bigr)\qquad(\bar n\text{ mod }q).$$
Put $q_1=q/\gcd(h,q)$ and $W_q(t)=2c_E\,\tau(q)\,t^{1/2}(1+\log t)$ for $t\ge1$. Then
$$|S(h)|\le\tau(d)\Bigl(\frac{P}{q_1}+W_q(q_1)\Bigr).$$

*Proof.* Write $h=gh_1$ with $g=\gcd(h,q)$, so $\gcd(h_1,q_1)=1$ and $e(h\bar n/q)=e(h_1\bar n/q_1)$, where now $\bar n$ may be
taken mod $q_1$. Let $d_1=\mathrm{rad}(q_1)$ (so $d_1\mid d$) and $d=d_1d_2$, $\gcd(d_1,d_2)=1$. Then $(n,d)=1$ iff $(n,q_1)=1$
and $(n,d_2)=1$. (The condition $(n,d)=1$ need not be periodic mod $q_1$, so it is handled by Möbius inversion.) By Möbius over
$e\mid d_2$, writing $n=en'$ (and $\bar n=\bar e\,\bar{n'}$ mod $q_1$, as $(e,q_1)=1$):
$$S(h)=\sum_{e\mid d_2}\mu(e)\,T\bigl(J_e;\,h_1\bar e,\,q_1\bigr),\qquad T(J;c,q_1):=\sum_{n\in J,\ (n,q_1)=1}e(c\bar n/q_1),$$
with $J_e=(P/e,2P/e]$, containing at most $P/e+1$ integers, and $\gcd(h_1\bar e,q_1)=1$.

*Completion.* For an interval $J$ and $\gcd(c,q_1)=1$, with $|J|$ the number of integers in $J$:
$$T(J;c,q_1)=\frac1{q_1}\sum_{t\bmod q_1}\Bigl(\sum_{n\in J}e(-tn/q_1)\Bigr)K(c,t;q_1),$$
(expand: $\frac1{q_1}\sum_te(t(x-n)/q_1)=\mathbf 1[x\equiv n]$). The term $t=0$ is $|J|\,c_{q_1}(c)/q_1=|J|\mu(q_1)/q_1$, of modulus
$\le|J|/q_1$. For $t\not\equiv0$, $|\sum_{n\in J}e(-tn/q_1)|\le1/(2\|t/q_1\|)$ and $|K(c,t;q_1)|\le c_E\tau(q_1)q_1^{1/2}$ by [E]
(as $\gcd(c,t,q_1)=1$). Since $\sum_{t=1}^{q_1-1}\frac1{2\|t/q_1\|}\le q_1\sum_{s\le q_1/2}\frac1s\le q_1(1+\log q_1)$,
$$|T(J;c,q_1)|\le\frac{|J|}{q_1}+c_E\tau(q_1)q_1^{1/2}(1+\log q_1).$$
(For $q_1=1$ the sum is $|J|$ and the bound holds trivially.)

*Assembly.* $|S(h)|\le\sum_{e\mid d_2}\bigl[\frac{P/e+1}{q_1}+c_E\tau(q_1)q_1^{1/2}(1+\log q_1)\bigr]$. Use $\sum_{e\mid d_2}1/e\le\tau(d_2)$,
$\#\{e\mid d_2\}=\tau(d_2)\le\tau(d)$, $1/q_1\le c_E\tau(q_1)q_1^{1/2}(1+\log q_1)$ (as $c_E\ge1$) and $\tau(q_1)\le\tau(q)$ (as $q_1\mid q$). $\square$

### Lemma 3 (the $k$-variable count)

Let $k\ge2$, $d\ge1$ squarefree, $q=d^2$, $C\in\mathbb Z/q$, integers $P_1,\dots,P_k\ge1$, $I_i=(P_i,2P_i]$, and
$$M=M_d(C;P_1,\dots,P_k)=\#\bigl\{(n_1,\dots,n_k):n_i\in I_i,\ (n_i,d)=1,\ \textstyle\sum_i\bar n_i\equiv C\pmod q\bigr\}.$$
Let $Y\ge1$ satisfy $Y\,W_q(Y)\le\min_iP_i$. Then
$$M\le c_k(d)\,(2\tau(d))^k\,\frac{P_1\cdots P_k}{d^2}\;+\;\tau(d)^{k-2}\prod_{i=3}^k\Bigl(\frac{P_i}{Y}+W_q(q)\Bigr)\cdot
\Bigl(\sqrt{P_1}+\frac{P_1}{d}\Bigr)\Bigl(\sqrt{P_2}+\frac{P_2}{d}\Bigr),$$
where $c_k(d)=\sum_{t\mid d^2}t^{1-k}$; $c_k(d)\le\zeta(2)<1.65$ for $k\ge3$ and $c_2(d)=\tau(d^2)$. (Empty product $=1$.)
The integers $n_i$ need not be prime.

*Proof.* Orthogonality mod $q$: $M=\frac1q\sum_{h\bmod q}e(-hC/q)\prod_{i=1}^kS_i(h)$, $S_i$ as in Lemma 2 for $I_i$. Split
the $h$ according to $q_1(h)=q/\gcd(h,q)\le Y$ ("small") or $>Y$ ("large"); for each $t\mid q$ exactly $\varphi(t)$ residues $h$
have $q_1(h)=t$.

*Small $q_1$.* For $q_1\le Y$: $W_q(q_1)\le W_q(Y)\le P_i/Y\le P_i/q_1$ ($W_q$ is increasing), so by Lemma 2
$|S_i(h)|\le2\tau(d)P_i/q_1$ for every $i$. Hence the small part is at most
$\frac1q\sum_{t\mid q}\varphi(t)\prod_i\frac{2\tau(d)P_i}{t}\le(2\tau(d))^k\frac{\prod P_i}{q}\sum_{t\mid q}t^{1-k}$.
For $k\ge3$, $\sum_{t\mid q}t^{1-k}\le\sum_{t\ge1}t^{-2}=\zeta(2)$.

*Large $q_1$.* For $q_1>Y$ and $i\ge3$: $|S_i(h)|\le\tau(d)(P_i/Y+W_q(q))$ (Lemma 2, $q_1\le q$). For $i=1,2$ extend to all
$h$ and use Cauchy–Schwarz: $\frac1q\sum_h|S_1S_2|\le\prod_{i=1,2}\bigl(\frac1q\sum_h|S_i(h)|^2\bigr)^{1/2}$. Write
$S_i(h)=\sum_{c\bmod q}N_c\,e(hc/q)$ with $N_c=\#\{n\in I_i:(n,d)=1,\bar n\equiv c\}\le\#\{n\in I_i:n\equiv\bar c\pmod q\}\le P_i/q+1$
and $\sum_cN_c\le P_i$. Parseval: $\frac1q\sum_h|S_i(h)|^2=\sum_cN_c^2\le(P_i/q+1)P_i$, and
$\sqrt{P_i(1+P_i/q)}\le\sqrt{P_i}+P_i/d$. $\square$

*Remarks.* (i) The branch $P_i>d^2$ is visible here as the terms $P_i/d$; in the application
they produce a contribution $\le$ (main term) (see (4.4)). (ii) Every constant is explicit: the dependence on $d$ is through
$\tau(d)$ and $\tau(d^2)=3^{\omega(d)}$ only, the dependence on $k$ through the exponents.

**Numerical sanity check** (`d2_work/lemma2_check.py` → `lemma2_check.out`, 64 s). Squarefree $d\in\{6,10,15,21,30,35,42,66,105\}$
($d^2\le11025$), $k=2$ with $(P_1,P_2)\in\{(200,300),(1000,1500),(3000,2000)\}$ and $k=3$ with
$(P_i)\in\{(200,300,250),(800,1000,1200),(2000,2500,3000)\}$: exact $\max_CM$ by cyclic convolution of the histograms of $\bar n$
mod $d^2$; $Y$ the largest value allowed. Lemma 2 checked at every $h$: max $|S(h)|/\text{bound}=0.20$. Lemma 3: max
$M/\text{bound}=0.014$ (54 cases, no violation). At these tiny sizes the bound is very lossy (the constants $\tau(d)^k$,
$3^{\omega(d)}$ dominate); the check confirms validity, not sharpness.

### Lemma 4 (the $S$-type count)

Let $2\le z<Z$, $k\ge1$, $y\ge2$, and let $\Psi_S(y)$ be the number of squarefree $n\le y$ with $P^+(n)\le Z$ and fewer than $k$
prime factors in $(z,Z]$. If $\eta>0$ is such that $\Psi(w,z)\le w\,\eta$ for all $w\in[y/Z^{k-1},y]$, then
$$\Psi_S(y)\le y\,\eta\sum_{j=0}^{k-1}\frac1{j!}\Bigl(\sum_{z<q\le Z}\frac1q\Bigr)^j\le y\,\eta\,\exp\Bigl(\sum_{z<q\le Z}\frac1q\Bigr).$$

*Proof.* Write $n=s\,q_1\cdots q_j$ with $s$ $z$-smooth, $z<q_1<\dots<q_j\le Z$, $j<k$. For fixed $(q_i)$ there are at most
$\Psi(y/(q_1\cdots q_j),z)\le\eta\,y/(q_1\cdots q_j)$ choices of $s$ (the argument is $\ge y/Z^{k-1}$). Sum:
$\sum_{q_1<\dots<q_j}1/(q_1\cdots q_j)\le(\sum1/q)^j/j!$, and $\sum_j(\cdot)^j/j!\le\exp(\cdot)$. $\square$

## 3. Parameters

Fix $\varepsilon\in(0,\frac1{12}]$ and put
$$k=\Bigl\lceil\frac1{6\varepsilon}\Bigr\rceil+1\ (\ge3),\quad\text{so }2\varepsilon(k-1)\ge\tfrac13;\qquad
\log z=\sqrt{\tfrac32\,L\log_2x},\qquad Z=z^{4/3};$$
$$\Delta=\bigl\lfloor z^{(1-2\varepsilon)/3}/L\bigr\rfloor,\qquad K_0=\frac{\log(Xx)}{\log(2\Delta^2)},\qquad D_2=2XK_0\Delta^3,\qquad Y=Z/D_2.$$
All statements below are for $x\ge x_0(\varepsilon)$. Then: $\Delta\ge1$; $1\le K_0\le\log(Xx)/\log2\le2L$; $X\ll\log_3x$; hence
$$2\Delta^3\le D_2\le4XL\,z^{1-2\varepsilon}L^{-3}\le z^{1-2\varepsilon},\qquad D_2\ge\tfrac12z^{1-2\varepsilon}L^{-3},\qquad 1\le Y\le2L^3z^{1/3+2\varepsilon}.\tag{3.1}$$
Let $\omega^*=\max\{\omega(d):d\le D_2\}$, $\tau^*=2^{\omega^*}$. Since $p_1\cdots p_j\ge j!\ge(j/e)^j$,
$\omega^*\le2\log D_2/\log_2D_2$, so $\tau^*,\,3^{\omega^*}\le\exp(O(\log z/\log_2z))=z^{o(1)}$. For squarefree $d\le D_2$,
$\tau(d)\le\tau^*$ and $\tau(d^2)=3^{\omega(d)}\le3^{\omega^*}$, so $W_{d^2}(d^2)\le W^*:=2c_E3^{\omega^*}D_2(1+2\log D_2)=D_2z^{o(1)}$.
Also $L=\exp(\log_2x)=z^{o(1)}$ and $(\log z)^k=z^{o(1)}$ (for fixed $k$).

*Condition of Lemma 3.* For $d\le D_2$, $q=d^2$: $YW_q(Y)\le2c_E3^{\omega^*}Y^{3/2}(1+\log Y)\le z^{1/2+3\varepsilon+o(1)}\le z^{3/4+o(1)}<z/2$
(using $\varepsilon\le\frac1{12}$). (With $Z=z^{4/3}$ any $\varepsilon<\frac16$ would do here; $\frac1{12}$ keeps $k\ge3$ and a margin.)

## 4. Classification and the case analysis

Let $\{a,b\}\in\mathcal C(x)$ ($b<a$, $b\le x$, $a\le Xx$). Each member $n\in\{a,b\}$ gets a **type**:
- **L** if $n$ has a prime factor $>Z$;
- **M** if not L and $n$ has $\ge k$ prime factors in $(z,Z]$;
- **S** otherwise ($P^+(n)\le Z$ and fewer than $k$ prime factors in $(z,Z]$).

The types are exhaustive and exclusive. A member determines the cycle ($a=b'$, $b=a'$).

**Covering.** Define six sets of cycles:
- $\mathcal S_b$: $b$ is S. $\quad\mathcal S_a$: $a$ is S.
- $\mathcal A_L$: $b$ is L and $a$ has a divisor in $(\Delta,D_2]$. $\quad\mathcal A_M$: $b$ is M and $a$ has a divisor in $(\Delta,D_2]$.
- $\mathcal B_L$: $a$ is L and $b$ has a divisor in $(\Delta,D_2]$. $\quad\mathcal B_M$: $a$ is M and $b$ has a divisor in $(\Delta,D_2]$.

**Claim.** $\mathcal C(x)=\mathcal S_b\cup\mathcal S_a\cup\mathcal A_L\cup\mathcal A_M\cup\mathcal B_L\cup\mathcal B_M$.
*Proof.* If either member is S, the cycle is in $\mathcal S_b\cup\mathcal S_a$. Otherwise both are L or M; then $a$ has a prime
$>z>\Delta$, so $\Delta<a$, and [W] Theorem 2 applies with this $\Delta$. Its $K=\max(1,\log a/\log(2\Delta^2))\le K_0$ (as $a\le Xx$,
$K_0\ge1$), and $\sigma(b)\le X$; so $a$ has a divisor in $(\Delta,2XK_0\Delta^3]=(\Delta,D_2]$ or $b$ has a divisor in
$(\Delta,2K_0\Delta^3]\subset(\Delta,D_2]$. In the first outcome the counting variables come from $b$ (the member that does not
carry the divisor): the cycle is in $\mathcal A_L$ or $\mathcal A_M$ according to the type of $b$. In the second, from $a$:
$\mathcal B_L$ or $\mathcal B_M$. $\square$

All nine type pairs and both outcomes (rows: type of $b$; columns: type of $a$; entry: sets covering the cycle):

| $b\backslash a$ | L | M | S |
|---|---|---|---|
| **L** | $\mathcal A_L$ (div. of $a$) / $\mathcal B_L$ (div. of $b$) | $\mathcal A_L$ / $\mathcal B_M$ | $\mathcal S_a$ |
| **M** | $\mathcal A_M$ / $\mathcal B_L$ | $\mathcal A_M$ / $\mathcal B_M$ | $\mathcal S_a$ |
| **S** | $\mathcal S_b$ | $\mathcal S_b$ | $\mathcal S_b$ (and $\mathcal S_a$) |

**Union bound.** $\#\mathcal C(x)\le\#\mathcal S_b+\#\mathcal S_a+\#\mathcal A_L+\#\mathcal A_M+\#\mathcal B_L+\#\mathcal B_M$. Each set is bounded
below by counting objects that each cycle in it determines, so overlaps only over-count. (The parameters $z,Z,k,\Delta,D_2$
depend on $x$ and $\varepsilon$ only, never on the cycle.)

**4.1 $\mathcal S_b,\mathcal S_a$.** $b\le x$ (resp. $a\le Xx$) is squarefree, $Z$-smooth, with fewer than $k$ primes in $(z,Z]$.
By Lemma 4 with [Ψ]: for $w\in[y/Z^{k-1},y]$, $y\in\{x,Xx\}$, $u_w=\log w/\log z\ge u-\frac43(k-1)$ where $u:=L/\log z\to\infty$,
and $z\ge(\log w)^2$; so $\Psi(w,z)\le w\exp(-(1+o(1))u\log u)$ uniformly (the shift by $O(k)$ and the factor $\log(Xx)/L=1+o(1)$
are absorbed in $o(1)$). By Mertens, $\sum_{z<q\le Z}1/q=\log\frac43+o(1)$. Hence
$$\#\mathcal S_b+\#\mathcal S_a\le\tfrac43(1+o(1))(1+X)\,x\,e^{-(1+o(1))u\log u}.\tag{4.1}$$

**4.2 $\mathcal A_L,\mathcal B_L$** ([W] Counts 1/2). If $b$ is L then $p=P^+(b)>Z$, so $p\in(P,2P]$ for a unique $P=2^i$ with
$Z/2\le P<x$. [W] Lemma 4.1 with $(D_1,D_2)=(\Delta,D_2)$ (integer $\Delta<D_2$) bounds the cycles of $\mathcal A_L$ with this $P$ by
$x/\Delta+xD_2/P$. Summing over the $\le\lg x+2$ values of $i$ and using $\sum_{P\ge Z/2}1/P\le4/Z$:
$\#\mathcal A_L\le(\lg x+2)\,x/\Delta+4xD_2/Z$. Likewise by [W] Lemma 4.2 (with $r=P^+(a)>Z$, $R=2^j$, $Z/2\le R<Xx$):
$$\#\mathcal A_L+\#\mathcal B_L\le(1+X)\Bigl[(\lg(Xx)+2)\frac x\Delta+\frac{4xD_2}Z\Bigr].\tag{4.2}$$

**4.3 $\mathcal A_M$** (the new count). Let $b$ be M. Let $p_1<\dots<p_k$ be the $k$ smallest prime factors of $b$ in $(z,Z]$ (a
canonical choice), $m=b/(p_1\cdots p_k)$, and let $P_i=2^{j_i}$ with $p_i\in(P_i,2P_i]$; then $z/2\le P_i<Z$, so the vector
$\mathbf P=(P_1,\dots,P_k)$ takes at most $B_k:=(\lg(Z/z)+2)^k\le(\log z)^k$ values. The map
cycle $\mapsto(\mathbf P,m,(p_1,\dots,p_k))$ is injective, and $m\le x/\prod p_i<x/\prod P_i$. If $a$ has a divisor $d\in(\Delta,D_2]$,
then $d$ is squarefree, $\gcd(d,b)=1$ (so $(d,m)=1$, $(p_i,d)=1$), and by Lemma 1 $\sum\bar p_i\equiv C_d(m)\pmod{d^2}$. So the
number of cycles in $\mathcal A_M$ with a given $\mathbf P$ is at most
$$\sum_{m<x/\prod P_i}\ \sum_{\substack{\Delta<d\le D_2\\ \mu^2(d)=1,\ (d,m)=1}}M_d\bigl(C_d(m);\mathbf P\bigr)\le\frac{x}{\prod P_i}\sum_{\Delta<d\le D_2}\max_CM_d(C;\mathbf P).\tag{4.3}$$
Apply Lemma 3 (its condition holds by §3) with $\tau(d)\le\tau^*$, $c_k(d)\le\zeta(2)$, $W_{d^2}(d^2)\le W^*$:
- *Main terms:* $\frac{x}{\prod P_i}\sum_{d>\Delta}\zeta(2)(2\tau^*)^k\frac{\prod P_i}{d^2}\le\zeta(2)(2\tau^*)^k\,\frac x\Delta$ (as $\sum_{d>\Delta}d^{-2}<1/\Delta$).
- *Error terms:* $\frac{x}{\prod P_i}\sum_{d\le D_2}\tau^{*\,k-2}\prod_{i\ge3}\bigl(\frac{P_i}Y+W^*\bigr)(\sqrt{P_1}+\frac{P_1}d)(\sqrt{P_2}+\frac{P_2}d)$
  $=x\,\tau^{*\,k-2}\prod_{i\ge3}\bigl(\frac1Y+\frac{W^*}{P_i}\bigr)\sum_{\Delta<d\le D_2}\bigl(P_1^{-1/2}+\frac1d\bigr)\bigl(P_2^{-1/2}+\frac1d\bigr)$.
  Now $\frac1Y=\frac{D_2}{Z}\le\frac{W^*}{P_i}$ (as $D_2\le W^*$, $P_i<Z$) and $P_i\ge z/2$, so each factor of the product is $\le4W^*/z$.
  And $(P_1^{-1/2}+\frac1d)(P_2^{-1/2}+\frac1d)\le2(\frac2z+\frac1{d^2})$, whose sum over $\Delta<d\le D_2$ is $\le\frac{4D_2}z+\frac2\Delta$.

So, multiplying by $B_k$ and adding the symmetric count:

**4.4 $\mathcal B_M$.** Identical with $a=m_a r_1\cdots r_k$ ($r_i$ the $k$ smallest primes of $a$ in $(z,Z]$), $d\mid b$,
$d\in(\Delta,D_2]$, Lemma 1's second congruence $\sum\bar r_i\equiv C_d(m_a)\pmod{d^2}$, and $m_a<Xx/\prod R_i$: the same bound times $X$.
Hence
$$\#\mathcal A_M+\#\mathcal B_M\le(1+X)\,B_k\Bigl[\zeta(2)(2\tau^*)^k\frac x\Delta+x\Bigl(\frac{4\tau^*W^*}{z}\Bigr)^{k-2}\Bigl(\frac{4D_2}z+\frac2\Delta\Bigr)\Bigr].\tag{4.4}$$
By (3.1) and §3, $4\tau^*W^*/z\le z^{-2\varepsilon+o(1)}\le1$, so the term with $2/\Delta$ is at most the main term's order
(this is where the $P_i>d^2$ branch lands), and
$$x\Bigl(\frac{4\tau^*W^*}z\Bigr)^{k-2}\frac{4D_2}z\le x\,z^{-2\varepsilon(k-2)-2\varepsilon+o(1)}=x\,z^{-2\varepsilon(k-1)+o(1)}\le x\,z^{-1/3+o(1)}.$$

## 5. Optimisation and proof of the theorem

Collect (4.1), (4.2), (4.4), with $1/\Delta\le2L\,z^{-(1-2\varepsilon)/3}$ (for $x\ge x_0$), $D_2/Z\le z^{-1/3-2\varepsilon}$, and all of
$X,\ L,\ B_k,\ \tau^{*k},\ 3^{\omega^*}$ equal to $z^{o(1)}$ for fixed $\varepsilon$ (so $\exp(o(\sqrt{L\log_2x}))$, since
$\log z\asymp\sqrt{L\log_2x}$):
$$\#\mathcal C(x)\le x\,e^{-(1+o(1))u\log u}+x\,z^{-(1-2\varepsilon)/3+o(1)}+x\,z^{-1/3-2\varepsilon+o(1)}+x\,z^{-1/3+o(1)}.$$
With $\log z=\lambda\sqrt{L\log_2x}$, $\lambda=\sqrt{3/2}$: $u=L/\log z=\lambda^{-1}\sqrt{L/\log_2x}$, $\log u=(\frac12+o(1))\log_2x$,
so $u\log u=(\frac1{2\lambda}+o(1))\sqrt{L\log_2x}=(\frac1{\sqrt6}+o(1))\sqrt{L\log_2x}$; and
$z^{-(1-2\varepsilon)/3}=\exp(-\frac{(1-2\varepsilon)\lambda}3\sqrt{L\log_2x})=\exp(-\frac{1-2\varepsilon}{\sqrt6}\sqrt{L\log_2x})$ since
$\lambda/3=1/\sqrt6$. The last two terms are smaller. With $N(x)\le2\#\mathcal C(x)$ this is (0.1), and the theorem follows by
letting $\varepsilon\downarrow0$. $\blacksquare$

**Why $\theta=\frac13$ and $c=1/\sqrt6$ are the ceiling of this method** (explanation, not a theorem). Write the non-smooth
saving as $z^{-\theta}$; balancing against $e^{-u\log u}$ gives $\lambda^2=1/(2\theta)$ and $c=\sqrt{\theta/2}$ ([W] §5). The
saving is $\min(1/\Delta,\ \text{error terms})$. (i) [W] Theorem 2 (Prop. 3.1) yields windows $(\Delta,\asymp K\Delta^3]$; with
$D_1E_1\approx\Delta^2$ it cannot do better than a factor $\Delta^2$ between the ends (the optimality remark of [W] §5), so
$1/\Delta\ge D_2^{-1/3}$. (ii) In Lemma 3 each extra variable gains the factor $\approx W^*/P_i\approx d/P_i$, which is a
gain only if $d<P_i$; the variables live above the smoothness parameter $z$ (below it the $S$-count takes over), so $D_2<z^{1-o(1)}$
is necessary. (iii) The L-type error $D_2/Z$ is harmless for $Z\ge z^{4/3}$. Hence $\theta\le\frac13$ and $c\le1/\sqrt6$ for
this combination (Prop. 3.1 windows + completion of each variable separately + one smoothness bound). The review reached the same conclusion.

## 6. Residual points (stated exactly)

- **[E]: the primary paper was not reached.** Estermann's bound is used only for $\gcd(u,q)=1$, is checked numerically for all
  $q\le300$, and any constant (even $\tau(q)^{O(1)}$) would do. Alternatively, [E] can be replaced by the classical chain:
  twisted multiplicativity + Weil for $q=\ell$ + the explicit evaluation for $q=\ell^j$, $j\ge2$ (Salié; IK §11.7). Not
  written out here.
- **[Ψ] not re-read** (same input as [W]). Uniformity is needed for $w\in[x/Z^{k-1},Xx]$, i.e.
  $u_w=u-O(k)$; this is within the CEP range since $z=\exp(\sqrt{1.5L\log_2x})\gg L^2$.
- **Cycle input** ([W] Lemma 1.1) rests on Ufnarovski–Åhlander Thms 4–5, as in [W].
- Everything else is proved above. The $o(1)$ in (0.1) is not made explicit.

**A conditional strengthening is not claimed.** A version that assumed a power saving for very short incomplete Kloosterman sums
to smooth moduli dividing squares would need a count of smooth $b$ with $k$ primes in a range against moduli $d^2\gg z^2$;
that count is not written down, and the hypothesis is open.

**Effective analogue: not done.** Rough estimate only (**not** a theorem): at $x=10^{1000}$, $\log z\approx164$,
$\omega^*\approx37$, so $\tau^*\,3^{\omega^*}\approx e^{66}$ and the factor $4\tau^*W^*/z\approx e^{75}z^{-2\varepsilon}$ is $<1$ only
for $\varepsilon\gtrsim0.23>\frac1{12}$. So with the worst-case divisor bounds used here, the M-type count gives nothing at
$x\le10^{1000}$, and [W] Theorem E remains the effective bound. An effective version would need $\tau(d)^k$ on average over $d$
(and the gcd form of [E]) instead of $\max_d$.

## 7. Relation to Bonfioli's work

- **His (by topic: congruences mod $\ell$ and $\ell^2$, counting, Kloosterman sums):** the per-prime congruence mod $\ell$
  ($N'-2N\equiv N/\ell\pmod\ell$, inside prop:close59); lem:anatomy (Lean, `anatomy_iff`: $q\mid a'\iff\sum_{p\mid a}\bar p\equiv0\pmod q$); and the
  mod-$\ell^2$ coset structure, which is observed in prose.
- **Not there:** no result applies Kloosterman or Estermann bounds to counting cycles. Kloosterman-type phases occur only in
  prop:routeclosed, which works with inverse-phase sums $e_r(t\,u^{-1})$ and Salié sums mod $r$ for a different problem (the
  minus-layer density), is heuristic/computational, and has squarefree moduli $r$; it does no cycle count. His rem:a9ceiling sets the
  Kloosterman literature aside only for moduli up to a power of $\log X$, whereas here the moduli are powers of $z$.
- **New here (beyond [W]):** the $k$-prime counting use of the mod-$d^2$ cycle congruence (Lemma 1 is [W] Lemma 1.3 restated for
  $k$ primes), via completion, Estermann's bound and Parseval (Lemmas 2 and 3), and the L/M/S case analysis.

## 8. Comparison with the amicable-number bounds

The shape $\sqrt{\log x\,\log_2x}$ is stronger than Pomerance's 2015 bound for amicable numbers,
$x/\exp\bigl((\tfrac12+o(1))\sqrt{\log x\,\log_3x}\bigr)$ (*On amicable numbers*, Theorem 1.1). This compares two different problems and is not an
improvement of his theorem. Pollack (arXiv 2610.05661, 2026) has the much stronger amicable bound
$x\exp\{-(\tfrac12+o(1))\log x\,\log_3x/\log_2x\}$, whose method does not transfer to 2-cycles, because the logarithmic derivative n′/n is additive (Leibniz rule), not multiplicative like σ(n)/n. Nothing here beats the amicable state of the art.

## References
- T. Estermann, *On Kloosterman's sum*, Mathematika 8 (1961) 83–86.
- A. Weil, *On some exponential sums*, Proc. Nat. Acad. Sci. USA 34 (1948) 204–207.
- H. Iwaniec, E. Kowalski, *Analytic Number Theory*, AMS Colloq. Publ. 53 (2004), §11.7, Cor. 11.12 (not re-read; see [E]).
- [W] `WINDOW.md` (C62, C63).
- E. R. Canfield, P. Erdős, C. Pomerance, J. Number Theory 17 (1983) 1–28.
- V. Ufnarovski, B. Åhlander, J. Integer Seq. 6 (2003), Art. 03.3.4.
