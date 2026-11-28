# The local congruence at the primes of $n'$ as a sieve in $p$ modulo $\ell^2$

Date 2026-11-28. Claim C64. Status: REFEREED (the review is `../reviews/two-cycles-local-classes/REVIEW.md`; exponents recomputed, numerics
re-run). Superseded asymptotically by C61 (`SUBEXP.md`), whose bound is $x\exp(-(1/\sqrt6+o(1))\sqrt{\log x\log_2x})$; the
sieve here is recorded because it is a different, polylogarithmic method with explicit powers of the iterated logarithms.

The set counted is conjecturally empty (it is the set of members of prime solutions of Erdős #307), so these are upper bounds for a set
believed to be empty. They do not decide #307. The note builds on `NOTES.md` (Lemma 1, the Reduction, the pattern sieve of Lemma 2),
`SHARPER.md` (the Claim of §1, Lemma S2) and `LOG_POWERS.md` (Theorem 2, Lemmas D1, D2, G, T, Proposition E). Notation as there: $\ell,p,q,r,s,t$ primes;
$\sigma(n)=\sum_{\ell\mid n}1/\ell$; $n=b=mp$ with $p=P^+(b)$; $N=N_p=m'p+m$; $L=\log x$, $\ell_2=\log_2x$; $X_m:=\log_3x+C_0\ge\sigma(m)$ for $m\le x$.
Heuristic steps are marked **HEURISTIC**.

## 0. Results

| item | statement | status |
|---|---|---|
| Lemma 1–3 | for a 2-cycle and $\ell\mid N$: $n\equiv N/\ell\pmod\ell$; over all $\ell\mid N$ this is $N\mid N'-n$; for fixed $m$ it is one reduced class of $p$ mod $\ell^2$ (exact degenerate cases) | proved (§1) |
| Cor. 6 | no shell at all: $\#\{n\le x:n''=n\ne n'\}\ll x\log_2x/\log x$ | proved (§3) |
| **Theorem L** | $\#\{n\le x:n''=n\ne n'\}\ll x\,(\log_2x)^3(\log_3x)^4\log_4x\,/(\log x)^3$ | proved (§§2–7); Theorem 2 of `LOG_POWERS.md` had $(\log_2x)^{14}(\log_3x)^2$ |
| extra power of log? | **no**: the congruence replaces the shell's concentration of the $N$-pattern; exponent stays 3 | §8 (accounting rigorous; ceiling HEURISTIC, = `LOG_POWERS.md` §8) |
| Legendre only | $c=\tfrac12$ relative to the trivial count, $c=0$ relative to `SHARPER.md` and `LOG_POWERS.md` | §8 (upper bound proved; $c=0$ optimality HEURISTIC) |
| primes $\ell>y^{1/2}$ | Brun–Titchmarsh mod $\ell^2$ fails; a Kloosterman (modular hyperbola) route over $m=dq$ exists for $\ell\le(P\,P^+(m))^{1/3-\epsilon}$; even an oracle for all $\ell\le x^{1/2}$ gains $O(1)$ | §9 |

## 1. The local congruence

**Lemma 1.** Let $N$ be squarefree, $\ell\mid N$. Then $N'\equiv N/\ell\pmod\ell$. Hence if $(a,b)$ is a 2-cycle
($a'=b$, $b'=a$; both squarefree and coprime by `NOTES.md` Lemma 1), then $b\equiv a/\ell\pmod\ell$ for every $\ell\mid a$, and
$a\equiv b/\ell\pmod\ell$ for every $\ell\mid b$.
*Proof.* $N=\ell M$, $\ell\nmid M$, $N'=M+\ell M'$. Apply with $N=a$, $N'=b$ (and symmetrically). $\square$

*Legendre form.* $\ell\nmid b$ and $b\equiv a/\ell$ give $b\cdot a/\ell\equiv b^2$, so $(b\,a/\ell\mid\ell)=1$ (with $ab/\ell=N/\ell$, $N=ab$):
The Legendre condition on $(b\,a/\ell\mid\ell)$ is the square of Lemma 1. In the count "$n=b$ given, $a:=b'$ computed", the conditions at $\ell\mid b$ are
identities (Lemma 1 applied to $N=b$, whose derivative is $a$ by definition); only those at $\ell\mid a$ constrain.

**Lemma 2 (CRT).** Let $b\ge2$, $a=b'$ squarefree. Then $a'=b$ iff ($a\mid a'-b$, i.e. $b\equiv a/\ell\pmod\ell$ for every $\ell\mid a$) and
$|\sigma(a)-b/a|<1$.
*Proof.* $a'\equiv a/\ell\pmod\ell$ always (Lemma 1), so the family of congruences is $a\mid a'-b$ by CRT ($a$ squarefree). Since
$a'=a\sigma(a)$, $a\mid a'-b$ iff $\sigma(a)-b/a\in\mathbb Z$. With $|\sigma(a)-b/a|<1$ this forces $a'=b$. $\square$
So integrality is exactly the family of Lemma 1, the archimedean ("shell") condition being the rest.

**Lemma 3 (classes mod $\ell^2$).** Let $m\ge2$ be squarefree, $p\nmid m$ prime, $N=m'p+m$, $n=mp$, and $\ell\ne p$ a prime.
"$\ell\mid N$ and $n\equiv N/\ell\pmod\ell$" holds iff
$$(m'-\ell m)\,p\equiv-m\pmod{\ell^2}.\tag{1.1}$$
(i) If $\ell\nmid mm'$: (1.1) is exactly one class $c'_\ell(m)$ of $p$ mod $\ell^2$; it lifts $c_\ell=-m\overline{m'}$ (`NOTES.md` §2) and is coprime to $\ell$.
So among the $p$ with $\ell\mid N$ (density $1/(\ell-1)$ in the primes) the condition has relative density $1/\ell$; joint density $1/(\ell(\ell-1))$.
This includes $\ell=2$ ($2\nmid mm'$): every odd $p$ has $2\mid N$, and (1.1) is one odd class mod 4 (density $1/2$).
(ii) If $\ell\mid m$: $\ell\nmid N$ (`NOTES.md` §2), and (1.1) has no prime solution $p\ne\ell$. (iii) If $\ell\mid m'$ (this includes every case
$\ell\mid m'-\ell m$, since $m'-\ell m\equiv m'$): $N\equiv m\not\equiv0$, and (1.1) has no solution. (iv) $\ell=p$: $p\nmid N$.
(v) (1.1) implies $\ell^2\nmid N$ (as $N/\ell\equiv n\not\equiv0$).
For squarefree $d$ coprime to $mm'$, CRT gives: every prime of $d$ satisfies (1.1) iff $p\equiv c'_d\pmod{d^2}$, one reduced class.
*Proof.* Given $\ell\mid N$, "$N/\ell\equiv n\ (\ell)$" is $N\equiv\ell n\pmod{\ell^2}$, which already implies $\ell\mid N$; it is (1.1). In (i)
$m'-\ell m$ is a unit mod $\ell^2$ and $-m(m'-\ell m)^{-1}\equiv c_\ell\not\equiv0\pmod\ell$. In (ii) $m'$ is a unit ($\gcd(m,m')=1$), so (1.1)
gives $p\equiv0\pmod\ell$. In (iii) the left side is $\equiv0$, the right side is not, mod $\ell$. $\square$

Numerics (§11): exact agreement of (1.1) with the class $c'_\ell$ in $1.8\cdot10^7$ cases, valid fractions $1/\ell$ to 4 digits.

**The existing proofs do not use it.** The sieve of `NOTES.md` Lemma 2 and the arguments of `SHARPER.md` and `LOG_POWERS.md` use only "$\ell\mid N_p\iff p\equiv c_\ell\pmod\ell$" (`NOTES.md` §2) plus the real
number $\sigma(N_p)$. `LOG_POWERS.md` Lemma D2's "integrality" is $\delta=1-\sigma(d)(c+\sigma(e))\in\frac1{2de}\mathbb Z$ inside the model shell (a denominator
bound for a rational deficit), not a congruence on $p$. No modulus $\ell^2$ appears in `NOTES.md`, `SHARPER.md` or `LOG_POWERS.md`.

## 2. Inputs

As `LOG_POWERS.md` §1: Brun–Titchmarsh $\pi(X;q,a)\le2X/(\phi(q)\log(X/q))$ ($q<X$, $(a,q)=1$) and in short intervals; the upper-bound sieve
[HR Thm 2.2] in fixed dimension, and $\Phi(X,z)\le CX/\log z$; $\Psi(X,Y)\ll Xe^{-v/2}$, $v=\log X/\log Y$ [Tenenbaum III.5 Thm 1];
Rosser–Schoenfeld $\vartheta(t)<1.01624t$; Mertens. `SHARPER.md` §1 Claim in the form of `LOG_POWERS.md` Lemma G: for multiplicative weights
$a$ on squarefree integers with
$$0\le a_\ell\le3/\ell,\qquad \textstyle\prod_{\ell<t}(1+a_\ell)\le K\log t\ (t\ge3),\tag{2.1}$$
**(W1)** for $t\ge3$, $\theta\ge1$ and an interval $J$ of length $\le\theta/t$: $\sum_{P^+(d)\le t,\ \sigma(d)\in J}a(d)\le C_K\lceil\theta\rceil$.
(Split $J$ into $\lceil\theta\rceil$ pieces of length $\le1/t$; the pinning proof of `SHARPER.md` uses only $a_\ell\le3/\ell$ and (2.1).) The weights used are
$a_\ell=1/\ell$ and $a_\ell=\ell^{\beta-1}$ with $\beta=1/\log Q$, $\ell\le Q$ (then $a_\ell\le e/\ell$ and (2.1) holds with absolute $K$).

**(W2)** For $3\le U\le T\le U^{3/2}$ and $|J|\le1/U$: $\sum_{P^+(d)\le T,\ \sigma(d)\in J}a(d)\le C'_K$.
*Proof.* $d=d^\flat d^\sharp$, $d^\sharp$ the part with primes in $(U,T]$, $k=\omega(d^\sharp)$, so $0\le\sigma(d^\sharp)\le k/U$ and $\sigma(d^\flat)\in J-[0,k/U]$,
of length $\le(1+k)/U$: by (W1) at most $C_K(2+k)$. And $\sum_{\omega(d^\sharp)=k}a(d^\sharp)\le H^k/k!$, $H=\sum_{U<\ell\le T}a_\ell\le3\log\frac32+o(1)<1.3$.
Sum over $k$. $\square$

Pattern weights: $\tilde w$ multiplicative on squarefree $E$, $\tilde w_2=\frac12$, $\tilde w_\ell=\frac1{\ell(\ell-2)}$ ($\ell\ge3$). Then
$\sum_E\tilde w(E)\le C$ and $\sum_E\tilde w(E)E^{1/2}\le C$, so $\sum_{E>Y}\tilde w(E)\le CY^{-1/2}$.

## 3. The per-$(m,P)$ sieve with classes mod $\ell^2$

Let $\mathcal B^*(x)$ be the set of smaller members $b\le x$ of 2-cycles; $\#\{n\le x:n''=n\ne n'\}\le2\#\mathcal B^*(x)$ (`NOTES.md` Reduction). For
$b=mp\in\mathcal B^*$: $m$ squarefree, $\sigma(m)>2/3$, $P^+(m)<p$, and $(N_p,mp)$ is a 2-cycle.

Fix $P\ge\exp(3\sqrt L)$, $y=2P$, $V_N=y^{1/5}$, $z=y^{1/10}$, and squarefree $m\le x/P$. Put $S=\{\ell\le V_N:\ell\nmid mm'\}$,
$$P_0(m)=\prod_{3\le\ell\le V_N,\ \ell\nmid mm'}\Bigl(1-\frac1{\ell-1}\Bigr)\le C\frac{E_m(V_N)}{\log V_N}\le C\frac{\ell_2}{\log P},\qquad
\Gamma(m)=\sum_{E}\tilde w(E)\,\mathbf 1\bigl[0<1-\sigma(m)\sigma(E)\le1/V_N\bigr],$$
$E$ over all squarefree integers ($E_m$ as in `SHARPER.md`, $\ll\ell_2$).

**Lemma 4.** $\#\{p\in(P,2P]:p>P^+(m),\ mp\in\mathcal B^*(x)\}\le C\pi(y)\bigl[P_0(m)\Gamma(m)+y^{-1/5}\bigr]$.

*Proof.* Every prime of $N=N_p$ satisfies (1.1) (Lemma 1), so by Lemma 3 every prime $\ell\mid N$ has $\ell\nmid mm'$.
(a) *Tail.* If some $\ell\in(V_N,y^{0.45}]$ divides $N$, then $p\equiv c'_\ell\pmod{\ell^2}$; Brun–Titchmarsh ($y/\ell^2\ge y^{0.1}$) gives at most
$\sum_{\ell>V_N}\frac{20y}{\ell(\ell-1)\log y}\le C\pi(y)y^{-1/5}$ such $p$.
(b) *Large smooth part.* If $\prod_{\ell\mid N,\ell\le V_N}\ell>y^{1/4}$, the greedy partial product gives squarefree $d\mid N$, $d\in(y^{1/4},y^{0.45}]$, with
$p\equiv c'_d\pmod{d^2}$, $d^2\le y^{0.9}$: at most $\sum_{d>y^{1/4}}\frac{20\pi(y)}{d\phi(d)}\le C\pi(y)y^{-1/4}$ such $p$ (as $\sum_{d>Y}\frac1{d\phi(d)}\ll\frac1Y$).
**No Rankin/Dickman step is needed** (compare `SHARPER.md` §2): the moduli are squares.
(c) *Pattern sieve.* Otherwise $E_p:=\{\ell\le V_N:\ell\mid N\}\subseteq S$, $d_E:=\prod E\le y^{1/4}$, and $p$ lies in
$\mathcal A_E=\{n\le y:n\equiv c'_{d_E}\pmod{d_E^2}\}$, $X=y/d_E^2\ge y^{1/2}$, with $n\not\equiv0\pmod\ell$ for $\ell<z$, $\ell\nmid d_E$, and
$n\not\equiv c_\ell\pmod\ell$ for $\ell\in S\setminus E$. If $2\in S\setminus E$ the set is empty (every odd $p$ has $2\mid N$). Sieve of dimension 2
($\omega(\ell)=2$ for $\ell<z$, $\ell\in S\setminus E$, $\ell\ge3$; $\omega(\ell)=1$ for $z\le\ell\le V_N$, where only the class $c_\ell$ is sifted, because the primality of $p$ sifts only $\ell<z$; the products over $z\le\ell\le V_N$ of $1-1/\ell$ and of $1-1/(\ell-1)$ are both $\asymp1$), as in `NOTES.md` Lemma 2(c):
$$A'(E)\ll\frac y{d_E^2}\cdot\frac{d_E}{\phi(d_E)\log y}\prod_{\ell\in S\setminus E,\ \ell\ge3}\Bigl(1-\frac1{\ell-1}\Bigr)
=C\pi(y)P_0(m)\prod_{\ell\in E}\frac{1}{\ell(\ell-1)}\prod_{\ell\in E,\ell\ge3}\frac{\ell-1}{\ell-2}=C\pi(y)P_0(m)\tilde w(E).$$
(d) *Shell.* $N\le x^3$ has at most $7L/\log y\le\log y$ primes $>y^{0.45}$ (as $L\le(\log y)^2/9$), so $\sigma(N)=\sigma(E_p)+\theta$,
$0\le\theta\le y^{-0.4}$. The cycle gives $\sigma(N)=1/(\sigma(m)+1/p)$. Hence $\sigma(E_p)<1/\sigma(m)$ and
$1-\sigma(m)\sigma(E_p)\le\frac{1/p}{\sigma(m)+1/p}+X_my^{-0.4}\le\frac{3}{y}+X_my^{-0.4}\le\frac1{V_N}$. Summing (c) over admissible $E$ gives $P_0\Gamma$. $\square$

**Corollary 5 (small $m$).** If $m\le P^{1/20}$ then $\Gamma(m)\le CP^{-0.075}$.
*Proof.* $1-\sigma(m)\sigma(E)=(mE-m'E')/(mE)$ is a positive element of $\frac1{mE}\mathbb Z$, so $\le1/V_N$ forces $E\ge V_N/m\ge P^{0.15}$; use
$\sum_{E>Y}\tilde w(E)\le CY^{-1/2}$. $\square$

**Corollary 6 (no shell).** $\#\{n\le x:n''=n\ne n'\}\ll x\log_2x/\log x$.
*Proof.* Drop the shell: $\Gamma(m)\le\sum_E\tilde w(E)\le C$. Lemma 4 summed over dyadic $P\le y=x/m$ gives $\ll\ell_2\pi(y)/\log y$ per $m$;
$p\le\exp(3\sqrt L)$ gives $b$ that are $2e^{3\sqrt L}$-smooth, $\ll xe^{-\sqrt L/7}$; then `SHARPER.md` Lemma S2. $\square$
(Integrality at small primes alone yields the first $1/\log$ of `SHARPER.md`; the shell is not used. Compare Theorem 2 of `SHARPER.md`: $(\log_2x)^2/\log x$.)

## 4. The one-variable shell with integrality

**Lemma 7.** Let $a$ satisfy (2.1), supported on primes $\le V$, $V\ge V_0(K)$. Let $E\le V^{1/10}$ be squarefree, $f=\sigma(E)>0$, $\eta>0$,
$\rho:=\eta/f\le V^{1/20}$. Then
$$G:=\sum_{d:\ 0<1-f\sigma(d)\le\eta/V}a(d)\ \le\ C_K\,(1+\rho)\bigl(1+\log(1+\rho)\bigr)/\log V .$$
*Proof.* (0) *Integrality.* $\delta(d):=1-f\sigma(d)=(dE-d'E')/(dE)\in\frac1{dE}\mathbb Z_{>0}$, so $d\ge V/(\eta E)\ge V^{0.84}$ (as $f\le\omega(E)\le\log V$).
Write $d=d_rs$, $s=P^+(d)$, $t=P^+(d_r)$. If $d_r=1$ then $s\ge V^{0.84}$ and $\delta=1-f/s>\frac12$: impossible. So $t\ge2$.
(1) *Pinning.* Fix $d_r$, $\delta_r=\delta(d_r)$. Then $\delta(d)=\delta_r-f/s$, so $1/s\in W=[(\delta_r-\eta/V)/f,\ \delta_r/f)$, $|W|=\lambda:=\rho/V$, and
admissible $s$ satisfy $t<s\le V$, $s\ge V^{0.84}/d_r$; necessarily $0<\delta_r\le\eta/V+f/t$. Let $s_0$ be the least admissible $s$, $M(d_r)=\sum a_s$.
*Case A* ($s_0\ge1/(2\lambda)=V/(2\rho)$): $M\le3\sum_{V/2\rho\le s\le V}\frac1s\le C(1+\log(1+\rho))/\log V$, and $\delta_r=\delta+f/s\le3\eta/V$.
*Case B* ($s_0<V/(2\rho)$, $w=\lambda s_0<\frac12$): admissible $s\in[s_0,s_0+2\lambda s_0^2]$, so (`SHARPER.md` §1 Case B) $M\le6/s_0+24w/\log(2+2ws_0)$.
Case B(i): $w\le V^{-1/4}$: $M\le6/s_0+35V^{-1/4}$. Case B(ii): $w>V^{-1/4}$: $s_0>V^{3/4}/\rho$, $ws_0>V^{1/2}/\rho$, $M\le6/s_0+60/\log V$, and $\delta_r<\eta/V+f/s_0\le2\eta V^{-3/4}$.
(2) *Summation.* $G\le\sum_{d_r}a(d_r)M(d_r)$.
- Case A part: $\le\frac{C(1+\log(1+\rho))}{\log V}\sum_{0<\delta_r\le3\eta/V}a(d_r)\le\frac{C(1+\log(1+\rho))(1+3\rho)}{\log V}$ by (W1) ($J$ of length $3\rho/V$, $t=V$).
- Case B(i) tail: $35V^{-1/4}\sum a(d_r)\le35KV^{-1/4}\log V$.
- Case B(ii) part: $\frac{60}{\log V}\sum_{0<\delta_r\le2\eta V^{-3/4}}a(d_r)\le\frac{C}{\log V}$ by (W2) with $U=V^{2/3}$, $T=V$ ($J$ of length $2\rho V^{-3/4}\le V^{-2/3}$).
- The $6/s_0$ part. If $t\le0.4\log V$: $d_r\le e^{\vartheta(t)}\le V^{0.41}$, so $s_0\ge V^{0.43}$ and the part is $\le6V^{-0.43}K\log V$. If $t>0.4\log V$: $6/s_0\le6/t$;
  write $d_r=d_0t$; $\delta(d_0)=\delta_r+f/t\in(f/t,\eta/V+2f/t]$, so $\sigma(d_0)$ lies in an interval of length $\le(1+\rho)/t$ and, by (W1) with primes $<t$,
  $\sum_{d_0}a(d_0)\le C(2+\rho)$. The part is $\le\sum_{t>0.4\log V}\frac3t\cdot\frac6t\,C(2+\rho)\le\frac{C(2+\rho)}{\log V\log_2V}$. $\square$

**Corollary 8 (primes up to $Q$).** Let $Q\ge3$, $V=Q/(\log Q)^3$, and $a$ satisfy (2.1) on primes $\le Q$. Under the hypotheses on $E,f,\eta$ of
Lemma 7 with $\rho\le V^{1/30}$: $G_Q:=\sum_{P^+(d)\le Q,\ 0<1-f\sigma(d)\le\eta/V}a(d)\le C(1+\rho)(1+\log(1+\rho))/\log V$.
*Proof.* $d=d^\flat d^\sharp$, $d^\sharp$ with primes in $(V,Q]$, $k=\omega(d^\sharp)$: $\delta(d^\flat)=\delta(d)+f\sigma(d^\sharp)\in(0,(\eta+kf)/V]$. Apply Lemma 7 with
$\rho+k$ for $k\le V^{1/30}$ (trivial bound $K\log V$ beyond); $\sum_{\omega=k}a(d^\sharp)\le H'^k/k!$, $H'=\sum_{V<\ell\le Q}a_\ell\le12\log_2V/\log V$. $\square$

**Corollary 9 (pairs).** For $Q,V$ as in Cor. 8, $\eta\le3$ and weights $a$ as in Cor. 8,
$$\mathrm{Sh}^{(a)}:=\sum_{\substack{P^+(d)\le Q\\ \sigma(d)\le X_m}}a(d)\sum_E\tilde w(E)\mathbf 1\bigl[0<1-\sigma(d)\sigma(E)\le\eta/V\bigr]\le C\frac{X_m\log(X_m+1)}{\log V}.$$
*Proof.* On the shell $\sigma(d)\sigma(E)\ge\frac12$, so $f=\sigma(E)\ge1/(2X_m)$ and $\rho\le6X_m$. $E\le V^{1/10}$: Cor. 8 and $\sum\tilde w\le C$.
$E>V^{1/10}$: $\sum_d a(d)\le K\log Q$ times $CV^{-1/20}$. $\square$

## 5. Rough numbers with a cap

**Lemma 10.** For $X\ge1$, $2\le z<y$, $v=\log X/\log y$, $H=\sum_{z<q\le y}1/q$, $T_H(j)=\sum_{k\ge\max(j,1)}H^{k-1}/(k-1)!$:
$\#\{1<n\le X\text{ squarefree},\ p\mid n\Rightarrow z<p\le y\}\le X/y+\frac{2X}{\log z}T_H(\lfloor v\rfloor)$, and also $\le CX/\log z$.
*Proof.* $n$ with $k\le\lfloor v\rfloor-1$ primes is $\le y^{\lfloor v\rfloor-1}\le X/y$. For $k\ge\lfloor v\rfloor$: $n=n'q$, $q=P^+(n)\in(z,y]$, $q\le X/n'$, so $\le2X/(n'\log z)$
choices of $q$, and $\sum_{\omega(n')=k-1}1/n'\le H^{k-1}/(k-1)!$. The second bound is $\Phi(X,z)$. $\square$
Put $D(v):=\min(1,T_H(\lfloor v\rfloor))$, nonincreasing; $\int_0^\infty s^2D(s)\,ds\ll(1+H)^3$ (for $\lfloor s\rfloor-1\ge e^2H$, $T_H\le2e^{-(\lfloor s\rfloor-1)}$).

## 6. The $m$-side (replaces `LOG_POWERS.md` Lemma T)

Fix $P\ge\exp(3\sqrt L)$, $M=x/P$, $u:=100\log_2x$, $Q:=(2P)^{1/u}$, $V:=Q/(\log Q)^3$, $v_0:=\log M/\log2P$, $u_M:=\log M/\log Q=uv_0$.
Let $\mathcal M_P=\{m:\ P^{1/20}<m\le M,\ \mu^2(m)=1,\ \sigma(m)>\frac23,\ P^+(m)<2P\}$, $H=\sum_{Q<q\le2P}\frac1q\le\log u+1$.

**Lemma 11.** $\displaystyle\sum_{m\in\mathcal M_P}\Gamma(m)\le CM\Bigl[e^{-u_M/2}+\frac{e^{-v_0/2}}{(\log Q)^4}+\frac{X_m\log(X_m+1)}{\log Q\,\log V}\Bigl(D(\tfrac{v_0}2)+e^{-u_M/2}+\frac{\log Q}P\Bigr)\Bigr].$

*Proof.* $m=d_1n$, $d_1$ the $Q$-smooth part. $\Gamma\le C$ always.
(i) $n=1$: at most $\Psi(M,Q)\le CMe^{-u_M/2}$ such $m$.
(ii) $n\ne1$, $\sigma(n)>1/V$: $\sum_m\sigma(n_m)\le\sum_{Q<q<2P}\frac1q\Psi(\frac Mq,2P)\le CMe^{-v_0/2}\sum_{q>Q}q^{-2}$ (using $\Psi(M/q,2P)\le C\frac Mqe^{-(v_0-1)/2}$ in both
cases $M/q\gtrless2P$), so by Markov at most $CMe^{-v_0/2}V/(Q\log Q)=CMe^{-v_0/2}(\log Q)^{-4}$ such $m$.
(iii) Otherwise, with $f=\sigma(E)<1/\sigma(m)<\frac32$: $1-\sigma(d_1)f=(1-\sigma(m)f)+f\sigma(n)\in(0,1/V_N+1.5/V]\subset(0,3/V]$. So $\Gamma(m)\le\Gamma'(d_1)$, the
same sum for $d_1$ with $\eta=3$, $V$. Given $d_1$ ($\le M/Q$, $\sigma(d_1)\le X_m$), Lemma 10 ($X=M/d_1$, $z=Q$, $y=2P$) bounds the number of $n$ by
$C\frac{M}{d_1\log Q}(D(v(d_1))+\frac{\log Q}P)$. For $d_1\le M^{1/2}$, $v(d_1)\ge v_0/2$; for $d_1>M^{1/2}$ use $D\le1$ and $\frac1{d_1}\le M^{-\beta/2}d_1^{\beta-1}$, $\beta=\frac1{\log Q}$
($M^{-\beta/2}=e^{-u_M/2}$). Cor. 9 with $a_\ell=1/\ell$ and with $a_\ell=\ell^{\beta-1}$. $\square$

## 7. Assembly: Theorem L

**Theorem L.** $\#\{n\le x:n''=n\ne n'\}\ll x\,(\log_2x)^3(\log_3x)^4\log_4x\,/(\log x)^3$.

*Proof.* Count $b=mp\in\mathcal B^*(x)$, $p\in(P,2P]$ dyadic.
- $P<\exp(3\sqrt L)$: $b$ is $2e^{3\sqrt L}$-smooth: $\ll xe^{-\sqrt L/7}$.
- $m\le P^{1/20}$: Lemma 4 + Cor. 5: $\le\sum_P\sum_{m\le P^{1/20}}C\pi(2P)(P^{-0.075}+P^{-1/5})\ll x^{0.98}$.
- Otherwise $m\in\mathcal M_P$ ($m<x/P$, $P^+(m)<p\le2P$). Lemma 4: count $\le\sum_P\sum_{m\in\mathcal M_P}C\pi(2P)[P_0(m)\Gamma(m)+(2P)^{-1/5}]$.
  The second term: $\le\sum_P\pi(2P)\Psi(M,2P)P^{-1/5}\ll xe^{-\sqrt L/2}$. The first, by $P_0\le C\ell_2/\log P$, $\pi(2P)M\le4x/\log2P$ and Lemma 11, is
  $\le\sum_PC\frac{x\ell_2}{(\log P)^2}\bigl[e^{-uv_0/2}+\frac{u^4e^{-v_0/2}}{(\log P)^4}+\frac{2u^2X_m\log(X_m+1)}{(\log P)^2}\bigl(D(\tfrac{v_0}2)+e^{-v_0/2}+\tfrac{\log P}P\bigr)\bigr]$
  (using $\log V\ge\frac12\log Q=\frac{\log2P}{2u}$ and $u_M=uv_0\ge v_0$).
  * Since $M>P^{1/20}$, $v_0\ge\frac1{21}$, so $e^{-uv_0/2}\le e^{-v_0}e^{-(u/2-1)/21}\le e^{-v_0}L^{-2}$.
  * **Sum over $P$.** For nonincreasing $F\le1$: $\sum_{P=2^j\le x}F(v_0)(\log2P)^{-4}\ll L^{-3}\bigl(1+\int_0^\infty r^2F(r)dr\bigr)$ (for $j\le J/2$, $J=\log_2x$:
    $v_0\ge J/(2(j+1))$, compare with $16\int_1^\infty F(J/2s)s^{-4}ds=\frac8{J^3}\int r^2F$; the $j>J/2$ give $\le16/J^3$). Likewise
    $\sum_PF(v_0)(\log P)^{-2}\ll L^{-1}(1+\int F)$ and $\sum_Pe^{-v_0/2}(\log P)^{-6}\ll L^{-5}$.
  * Hence the three pieces are $\ll x\ell_2L^{-3}$, $\ll x\ell_2u^4L^{-5}$, and $\ll x\ell_2u^2X_m\log X_m(1+H)^3L^{-3}$ (by §5, $\int r^2D(r/2)dr\ll(1+H)^3$).
With $u=100\ell_2$, $H\le\log_3x+6$, $X_m=\log_3x+C_0$: $\ll x\ell_2^3(\log_3x)^4\log_4x/L^3$. $\square$

**Where the $\log_2$ powers went** (Theorem 2 of `LOG_POWERS.md`: $\ell_2^{14}(\log_3)^2$). $N$-side: $V_N=y^{1/5}$ instead of $y^{1/u_1}$, $u_1\asymp\ell_2^2$, because the
exceptional "large smooth part" has square moduli (Lemma 4(b)) and the tail is a count, not a Markov bound: saves $u_1$. Shell: one-variable, so
Lemma 7 has no $\log_2V$ (Lemmas D1 and D2 of `LOG_POWERS.md` carry $\ell_2^{4}$). $P$-range: Lemma 10's cap gives decay in $v_0$, so the $w_0^k$ cut of `LOG_POWERS.md` is gone. Remaining:
$E_m\ll\ell_2$ (worst case) and $u^2$ from the $m$-side resolution $Q=(2P)^{1/u}$, forced only by the $Q$-smooth $m$ (Lemma 11(i)).
*Not done (HEURISTIC that it works):* `LOG_POWERS.md` Proposition E's pinning should replace $E_m$ by $\log_3x$, and Hildebrand's $\Psi\approx X\rho(u)$ allows $u\asymp\ell_2/\log_3x$,
giving $x\ell_2^2(\log_3x)^{C}/L^3$. Getting $x(\log_3x)^C/L^3$ needs an integer-level (not weighted) shell bound for $Q$-smooth $m$ with $v_0\asymp1$.

## 8. Why no extra power of $\log$ and the Legendre exponent

**Accounting (rigorous for the bounds above).** Per dyadic $P$, the trivial count is $\pi(2P)M\asymp x/\log P$. `LOG_POWERS.md`: the sieve gives $P_0\,g(E)$ with
$\sum_Eg(E)\asymp\log V$ (so $P_0$ is a normalisation), the $m$-side gives $\frac M{\log Q}\sum_{d_1}\frac1{d_1}$ with $\sum\frac1{d_1}\asymp\log Q$ (normalisation), and the
two-variable shell has mass $O(1)$ (Lemma D1) or $O(\ell_2^4/\log V)$ (Lemma D2) out of $\log^2$: three savings. Here: $\sum_E\tilde w(E)=O(1)$, so $P_0\asymp1/\log P$ **is** a
saving (Cor. 6: the congruence alone); the shell, restricted to $E$ of bounded weight, is one-variable, mass $O(1)$ by (W1) out of $\log V$, and
$O(1/\log V)$ by Lemma 7: two savings. Total three again. The congruence and the shell's concentration act on the **same** object (the $V$-smooth pattern
of $N_p$, forced to an atom of bounded weight), so they do not multiply.

**Ceiling (HEURISTIC, = `LOG_POWERS.md` §8).** After the pattern of $N_p$ is bounded, Lemma 7 is the only remaining saving, and it is stuck at $1/\log V$ for the
reasons of `LOG_POWERS.md` §8: Cases A and B(ii) (a pinned prime $s\ge V^{3/4}$: density of primes in a window, Brun–Titchmarsh sharp) and the $6/s_0$ term (a window of
length $<1$ counted as $O(1)$ primes). Iterating Lemma 7 inside itself improves the Case A and B(ii) parts to $O(1/\log^2V)$, but the $6/s_0$ part stays
$\gg\sum_{t>\log V}N(t)/t\approx1/(\log V(\log_2V)^{2})$. So this toolkit stops at $x(\log x)^{-3+o(1)}$, with or without the congruence. **Verdict 2(a):
no extra power of $\log$; $\log_2$ powers drop from 14 to 3.**

**Legendre condition only.** For $\ell\in S$, $\ell\ge3$, writing $p=c_\ell+\ell t$, $N/\ell\equiv A+m't\pmod\ell$ is a bijection in $t$, so "$\ell\mid N$ and
$(mp\cdot N/\ell\mid\ell)=1$" is $(\ell-1)/2$ classes mod $\ell^2$: joint density $\frac1{2\ell}$ (numerics §11: relative frequencies $(\ell-1)/(2\ell)$).
Lemma 4(c) with these classes gives $A'(E)\le C\pi(y)P_0\,w^L(E)$, $w^L_\ell=\frac{\ell-1}{2\ell(\ell-2)}$, and $\sum_{E\subseteq S}w^L(E)\le\prod_{\ell\le V}(1+w^L_\ell)\ll(\log V)^{1/2}$, so the count is $\ll\pi(y)E_m(\log V)^{-1/2}$.
(The tail/large-smooth steps (a),(b) are lost: a class set of size $(\ell-1)/2$ mod $\ell^2$ has density $\approx\frac1{2\ell}$ and $\sum_{\ell>V}\frac1{2\ell}$ diverges.)
- Relative to the trivial count (no shell): saving $(\log V)^{-1/2}$, i.e. **$c=\frac12$** (upper bound proved by the same sieve, with $V$ any fixed
  power-small level; the matching lower order is HEURISTIC). This is $\mathbb E\,2^{-\omega_V(N_p)}$; the primes of $n$ contribute nothing.
- Relative to `SHARPER.md` and `LOG_POWERS.md` (with shell): **$c=0$** (HEURISTIC). The shell already forces the pattern to an atom of bounded $g$-weight, and halving each
  prime's weight changes constants only: the atom of `SHARPER.md` ($E\subseteq\{2\}$) has no odd prime at all.
- Full congruence: $c=1$ relative to trivial (Cor. 6, proved), $c=0$ relative to `LOG_POWERS.md` (Theorem L here against its Theorem 2).

## 9. Primes $\ell\in(y^{1/2},x^{1/2})$ of $N_p$

(a) *Fixed $m$, sum over $p$.* For $\ell^2>y$ the class $c'_\ell(m)$ holds at most one integer $\le y$; Brun–Titchmarsh/large sieve give
$\#\le\sum_\ell1$, useless. The condition is "$N_p$ has a divisor $\ell$ whose cofactor is $\equiv mp\pmod\ell$", i.e. $\ell^2k+\ell mp=N_p$; for fixed $m$
no equidistribution of $c'_\ell(m)=-m(m'-\ell m)^{-1}\bmod\ell^2$ in $[0,y)$ over $\ell$ is known to me.
(b) *Averaging over $m$: available in part.* $m'$ is not multiplicative, but it is linear in the largest prime: $m=dq$, $q=P^+(m)$, $m'=d'q+d$. Then
(1.1) reads, with $\alpha=d'-\ell d$ (a unit if $\ell\nmid d'$), $\alpha\cdot[\text{(1.1)}]=(\alpha p+d)(\alpha q+d)-d^2$, i.e.
$$(\alpha p+d)(\alpha q+d)\equiv d^2\pmod{\ell^2}:$$
prime points on a modular hyperbola in the box $p\le2P$, $q\le P^+(m)$. Integer points: $\frac{PQ'}{\ell^2}(1+o(1))+O(\ell^{1+o(1)})$ by Kloosterman sums mod
$\ell^2$ (explicitly bounded by $2\ell$); an upper-bound sieve for prime points needs exactly this level. Nontrivial for $\ell\le(P\,P^+(m))^{1/3-\epsilon}$;
beyond $y^{1/2}$ only when $P^+(m)>P^{1/2+3\epsilon}$. Not carried out.
(c) *Payoff even with an oracle (model computation, HEURISTIC).* The probability that $(m,p)$ passes (1.1) at every $\ell\le T$ dividing $N_p$ is
$\prod_{\ell\le T}(1-\frac1{\ell-1}+\frac1{\ell(\ell-1)})\asymp\frac1{\log T}$. Here $P_0\asymp1/\log P$; raising $T$ from $P^{1/5}$ to $x^{1/2}$ gains
$\log P/\log x$, bounded on the main range $P=x^{\alpha}$. **No power of $\log$ is available from primes $\ell<x^{1/2}$.** What is left is the divisibility by
the one or two prime factors of $N_p$ above $x^{1/2}$: that is the full integrality $\Delta\mid mk'+k^2$ of `LOG_POWERS.md` and `BARRIER.md`, not a sieve condition.
(d) *Switching roles* ($a=kr$, conditions at $\ell\mid b=k'r+k$ on $r$ mod $\ell^2$) is the mirror image and gives the same theorem. Using both
parametrisations adds no conditions: in each, the conditions at the primes of the computed member are the integrality, and at the other member's
primes they are identities (Lemma 1).
**Precise obstruction:** for fixed $m$, one residue class mod $\ell^2>y$ per $\ell$ and no averaging variable; averaging over $m$ through $q=P^+(m)$ is a
modular-hyperbola count, effective only up to $(P\,P^+(m))^{1/3}$, and in any case worth $O(1)$, not $\log$.

## 10. Relation to the barrier of `BARRIER.md`

Theorem B of `BARRIER.md` lower-bounds *admissible frames*: real-number conditions only, "left out is only integrality ($\Delta\mid mk'+k^2$) and its
consequences", and explicitly not covering "sieving" or "primality of $p^*$". The sieve here uses (i) primality of $p$ (sieve), and (ii) the part of integrality
coming from primes $\ell\le y^{0.45}$ of $a=N_p$. So the barrier does not apply here, and there is no contradiction (the bound here is far below the
$x^{2-3t}$ frames of `BARRIER.md` because frames need not be cycles). How much of $1/n'$ is used: integrality has "probability" $1/a$ (Lemma 2); the sieve uses the
factor $\prod_{\ell\mid a,\ \ell\le y^{0.45}}\ell^{-1}$, whose average is $\asymp1/\log y$ (model, §9(c)); for survivors the $y^{0.45}$-smooth part of $a$ is $E$,
of bounded weight (typically $E\in\{1,2,6,\dots\}$). So the sieve captures $\log E/\log a=O(1/\log x)$ of $\log(1/a)$: one $\log$ out of a power.
HEURISTIC: adding small-prime integrality ($\ell\le T$) to a frame count costs about $1/\log T$ (frames' $\Delta$ have no prime $\le T$, or the
congruence holds), so the barrier $x^{2-3t-o(1)}$ should persist up to a $\log$ for arguments that use integrality only at primes $\le x^{c}$. Not proved:
it needs the construction of `BARRIER.md` to be equidistributed modulo small primes.

## 11. Numerics

`classcheck.py` → `classcheck.out` (17 s). (A) 300 random squarefree $m<3000$ ($\omega\ge2$), primes $p\le10^6$, $p>P^+(m)$:

| $\ell$ | #($\ell\mid N$) | valid frac. | $1/\ell$ | Legendre $+1$ frac. | $(\ell-1)/2\ell$ | class mismatches |
|---|---|---|---|---|---|---|
| 2 | 3217840 | 0.50007 | 0.5 | (trivial) | | 0 |
| 3 | 4354523 | 0.33334 | 0.33333 | 0.33334 | 0.33333 | 0 |
| 5 | 3783566 | 0.20001 | 0.2 | 0.39997 | 0.4 | 0 |
| 7 | 2915361 | 0.14292 | 0.14286 | 0.42852 | 0.42857 | 0 |
| 11 | 1851302 | 0.09077 | 0.09091 | 0.45444 | 0.45455 | 0 |
| 13 | 1620977 | 0.07706 | 0.07692 | 0.46179 | 0.46154 | 0 |

"Class mismatch" = validity $\ne$ [$p\equiv c'_\ell\pmod{\ell^2}$], the exact formula of Lemma 3: zero in $1.8\cdot10^7$ cases.
(B) For squarefree $n\le10^6$, $N=n'$, every $\ell\,\|\,N$: [$n\equiv N/\ell\pmod\ell$] $\iff$ [$\ell\mid N'-n$], $1{,}136{,}207$ checks, 0 mismatches
(so "near-cycles" $n''\equiv n\pmod\ell$ respect Lemma 1 exactly; true cycles do not exist in range).
(C) Among the $10{,}331$ squarefree $n\le10^6$ with $\sigma(n)>1$, $n'$ squarefree, $(n,n')=1$: $59.97\%$ pass Lemma 1 at every $\ell\le50$ dividing $n'$;
crude per-$n$ model $\prod_{\ell\le50,\ \ell\nmid n}(1-\frac1\ell(1-\frac1\ell))$ averages $56.9\%$.

## 12. Prior work

- **Bonfioli** (`paper_erdos307.tex`). The mod-$\ell$ congruence itself, not just the symbol, is there: $N'-2N\equiv N/\ell\pmod\ell$ ("the CRT
  combination of the residues $N/\ell\bmod\ell$"); Prop. `splitsieve` / Cor. `splitexact`: for a fixed support $S$ and split $T$, the
  cycle forces $\sum_{p\in S\setminus T}p^{-1}\equiv0\pmod r$ for each $r\in T$ ("each odd $r$ costs $1/r$") and $\alpha^2+\partial(\alpha)\beta/r\equiv0\pmod r$ at
  $r\in S\setminus T$; the same text notes that the per-tail Legendre conditions "add nothing" beyond these; and a passage on the modulus $\ell^2$
  ("the two cosets $\ell\mathbb Z\cup(D/\ell+\ell\mathbb Z)$") gives the same local anatomy. The tail kills are Jacobi-symbol conditions on a free tail
  prime $q$. So the local congruence is **prior art**, in the fixed-support / finite-search setting. Not found there: a density sieve, i.e. its
  use as one class of the largest prime $p$ mod $\ell^2$ (Lemma 3), Corollary 6 and Theorem L.
- **Ufnarovski–Åhlander** (2003): only the structure used in `NOTES.md` Lemma 1 (Theorems 4 and 5, Corollary 2); congruences mod primes of $n'$ were not
  found there (checked through the citations in `NOTES.md` and in Bonfioli; the paper was not re-read for this item).
- The literature on Kloosterman sums and modular hyperbolas (§9(b)) is cited from recollection and was not re-read.

## References
As in `LOG_POWERS.md` §1 and `NOTES.md`; [HR] Halberstam–Richert, *Sieve Methods*, Thm 2.2; Tenenbaum, *Introduction*, III.5; Montgomery–Vaughan 1973.

