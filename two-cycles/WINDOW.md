# A divisor in a window for every 2-cycle, and effective bounds

Date 2026-11-28. Claims C62 (Theorem 2, Lean-checked) and C63 (Theorem E, effective bound). Status: REFEREED; the
structure theorem is also kernel-checked (`lean/Erdos307/TwoCycleWindow/`, squarefreeness as a hypothesis). The review is
`../reviews/two-cycles-window/REVIEW.md`; its independent numerics are `indep_effective.py`, `indep_200.out`,
`effective_rerun.out` and `numcheck_rerun.out` there.

The set counted, $\{n : n''=n\ne n'\}$, is conjecturally empty (it is the set of members of prime solutions of Erdős #307),
so the counting bounds are upper bounds for a set believed to be empty. They do not decide #307. Theorem 2 below is a
deterministic statement about every 2-cycle; Corollary 1 (the rate $\tfrac1{2\sqrt2}$) is superseded by the theorem of
`SUBEXP.md` (C61), whose rate is $\tfrac1{\sqrt6}$ and which uses Theorem 2 and Lemmas 4.1 and 4.2 below. Anything heuristic is labelled
**HEURISTIC**. Cycle input: Ufnarovski–Åhlander, J. Integer Seq. 6 (2003), Theorems 4 and 5.

Notation: $\ell,p,q,r$ are primes; for squarefree $n$, $\sigma(n)=\sum_{\ell\mid n}1/\ell$, so $n'=n\sigma(n)$;
$P^+(n)$ is the largest prime factor; $L=\log x$, $\log_2=\log\log$; $\Psi^*(y,z)=\#\{n\le y:\mu^2(n)=1,\ P^+(n)\le z\}$;
$N(x)=\#\{n\le x:n''=n,\ n'\neq n\}$; $\lg$ is the logarithm to base 2.

## 0. Results

**Corollary 1 (superseded by C61).** $N(x)\le x\exp\bigl(-(\tfrac1{2\sqrt2}+o(1))\sqrt{\log x\,\log_2x}\bigr)$ as $x\to\infty$.

**Theorem 2 (structure; deterministic; Lean-checked, C62).** Let $\{a,b\}$ be a 2-cycle with $b<a$, and let $\Delta\ge1$ be an integer
with $\Delta<a$. Put $K=\max\bigl(1,\log a/\log(2\Delta^2)\bigr)$. Then $a$ has a divisor in $(\Delta,\,2\sigma(b)K\Delta^3]$
or $b$ has a divisor in $(\Delta,\,2K\Delta^3]$.

So in every 2-cycle, at every scale $\Delta$, one of the two members has a divisor within a factor
$O(\Delta^2\log_3a\log a)$ above $\Delta$.

**Theorem E (effective, C63).** For $x\ge10^{100}$ and every integer $t_0\ge1$ ($z=2^{t_0}$),
$$N(x)\le2\Bigl[\Psi^*(x,z)+\Psi^*(Xx,z)+x\sum_{(i,j)}B_{ij}\Bigr],$$
with $X$, $B_{ij}$ and an explicit Rankin bound for $\Psi^*$ given in §6. Evaluated (`effective.py`, §7):
$N(10^{100})\le10^{99.98}$, $N(10^{200})\le10^{197.98}$, $N(10^{500})\le10^{493.44}$, $N(10^{1000})\le10^{987.82}$,
$N(10^{2000})\le10^{1979.32}$, $N(10^{5000})\le10^{4961.35}$ (`effective.out`; §7). Weak but non-vacuous.

Compare: the sieve bound $x(\log x)^{-3+o(1)}$ (C59, C64) is not explicit.

## 1. The local congruence

**Lemma 1.1.** If $n''=n\ne n'$, then $n$ and $n'$ are squarefree, $\gcd(n,n')=1$, $\sigma(n)\sigma(n')=1$,
and exactly the smaller member has $\sigma>1$. (From Ufnarovski–Åhlander, Theorems 4 and 5.)

Fix a 2-cycle $\{a,b\}$, $b<a$, so $\sigma(b)>1>\sigma(a)$, $a=b'$, $b=a'$. Neither member is prime (a prime $q$ has
$q'=1$, and $1$ is not in a 2-cycle). Write $b=mp$, $p=P^+(b)$, and $a=kr$, $r=P^+(a)$. Then $m,k\ge2$ are
squarefree, and $a=m'p+m$, $b=k'r+k$.

**Lemma 1.2.** For every integer $M$ and prime $\ell$, $(\ell M)'\equiv M\pmod\ell$. Hence $b\equiv a/\ell\pmod\ell$ for
every $\ell\mid a$, and $a\equiv b/\ell\pmod\ell$ for every $\ell\mid b$.

*Proof.* $(\ell M)'=M+\ell M'$. Apply with $\ell M=a$ (so $(\ell M)'=b$) and symmetrically. $\square$

**Lemma 1.3 (one class mod $d^2$).** Let $m\ge1$ be squarefree and $d\ge1$ squarefree with $\gcd(d,m')=1$. There is a
residue class $c_d(m)\bmod d^2$, depending only on $(m,d)$, such that for every integer $n$:
$$\bigl[\ \forall\ell\mid d:\ \ m'n+m\equiv\ell\,m\,n\pmod{\ell^2}\ \bigr]\iff n\equiv c_d(m)\pmod{d^2}.$$
If $\gcd(d,m')>1$, the left side holds for no $n$.
In a 2-cycle (notation above), every $d\mid a$ has $\gcd(d,m')=1$ and $p\equiv c_d(m)\pmod{d^2}$.

*Proof.* Fix $\ell\mid d$. The condition is $(m'-\ell m)n\equiv-m\pmod{\ell^2}$. If $\ell\nmid m'$, then $m'-\ell m$ is a unit
mod $\ell^2$, and the condition is the single class $n\equiv-m(m'-\ell m)^{-1}\pmod{\ell^2}$. If $\ell\mid m'$, the left side
is $\equiv0\pmod\ell$, so a solution needs $\ell\mid m$; but $\gcd(m,m')=1$ for squarefree $m$ (for $\ell\mid m$,
$m'\equiv m/\ell\not\equiv0$), so there is none. The moduli $\ell^2$, $\ell\mid d$, are pairwise coprime, and CRT gives one
class mod $d^2$. This covers $\ell=2$ (a class mod 4) and $\ell\mid m$ (then the class is $n\equiv0\pmod\ell$: no prime
$p\ne\ell$ lies in it, but the statement is about integers and stays true).
For the cycle: let $\ell\mid d\mid a$. Then $\ell\ne p$ (as $\gcd(a,b)=1$). By Lemma 1.2, $a/\ell\equiv b\pmod\ell$, i.e.
$a\equiv\ell b\pmod{\ell^2}$, i.e. $m'p+m\equiv\ell mp\pmod{\ell^2}$. So $p$ satisfies the left side, and $\gcd(d,m')=1$ by
the second sentence. $\square$

*Remarks.* (i) No hypothesis $\ell\nmid m$ or $\ell\ne2$ is needed. (ii) $d$ may contain $r=P^+(a)$; nothing changes.
(iii) Symmetrically, for $d\mid b$: $\gcd(d,k')=1$ and $r\equiv c_d(k)\pmod{d^2}$, with the same $c_d(\cdot)$.
(iv) Numerics (§8): exact agreement in $1.86\cdot10^9$ prime checks and $7872$ composite $d$ against all integers.

## 2. Divisor-gap lemma

**Lemma 2.1.** Let $n\ge1$ be squarefree, $1\le D_1<D_2$, and suppose $n$ has no divisor in $(D_1,D_2]$. Then
$n=s\cdot A$ with $s\le D_1$ and every prime factor of $A$ greater than $D_2/D_1$. If $n>D_1$, then $A>1$.

*Proof.* Let $q_1<\dots<q_t$ be the primes of $n$ and $\pi_j=q_1\cdots q_j$ ($\pi_0=1\le D_1$). If $n=\pi_t\le D_1$, take
$s=n$, $A=1$. Otherwise let $j<t$ be maximal with $\pi_j\le D_1$. Then $\pi_{j+1}>D_1$, so $\pi_{j+1}>D_2$ (it is a divisor),
and $q_{j+1}=\pi_{j+1}/\pi_j>D_2/D_1$. Take $s=\pi_j$, $A=q_{j+1}\cdots q_t$; all its primes are $\ge q_{j+1}$. $\square$

## 3. Doubly exceptional cycles do not exist (proof of Theorem 2)

**Proposition 3.1.** Let $\{a,b\}$ be a 2-cycle, $b<a$. Let $D_1,E_1\ge1$ be integers with $D_1<a$, let $T_a,T_b>1$,
$D_2=T_aD_1$, $E_2=T_bE_1$. Let $k_a\ge\#\{q\mid a:q>T_a\}$, $k_b\ge\#\{q\mid b:q>T_b\}$ and $X\ge\sigma(b)$. If
$$\frac{Xk_a}{T_a}+\frac{k_b}{T_b}\le\frac1{D_1E_1},\tag{3.1}$$
then $a$ has a divisor in $(D_1,D_2]$ or $b$ has a divisor in $(E_1,E_2]$.

*Proof.* Suppose neither. Lemma 2.1: $a=s_aA$, $b=s_bB$, $s_a\le D_1$, $s_b\le E_1$, primes of $A$ are $>T_a$, primes of
$B$ are $>T_b$, and $A>1$ because $a>D_1$. Since $\sigma$ is additive over coprime squarefree factors,
$\sigma(a)=\sigma(s_a)+\sigma(A)$, $\sigma(b)=\sigma(s_b)+\sigma(B)$. Put $\delta_0:=1-\sigma(s_a)\sigma(s_b)$. Using
$\sigma(a)\sigma(b)=1$,
$$\delta_0=\sigma(a)\sigma(b)-\sigma(s_a)\sigma(s_b)=\sigma(A)\sigma(b)+\sigma(s_a)\sigma(B).$$
*Lower bound.* $\sigma(A)>0$ and $\sigma(b)>0$, so $\delta_0>0$. As $\sigma(s)=s'/s$ for squarefree $s$ (also for $s=1$:
$0/1$), $\delta_0=(s_as_b-s_a's_b')/(s_as_b)$ with a positive integer numerator. So $\delta_0\ge1/(s_as_b)\ge1/(D_1E_1)$.
*Upper bound.* $A$ has at most $k_a$ primes, each $>T_a$, and at least one, so $\sigma(A)<k_a/T_a$; hence
$\sigma(A)\sigma(b)<Xk_a/T_a$. Also $\sigma(s_a)\le\sigma(a)<1$ and $\sigma(B)\le k_b/T_b$. So $\delta_0<Xk_a/T_a+k_b/T_b$.
With (3.1), $\delta_0<1/(D_1E_1)\le\delta_0$, a contradiction. $\square$

*Edge cases checked.* $s_a=1$ or $s_b=1$: then $\sigma(s)=0$, $\delta_0=1=1/1\ge1/(s_as_b)$ still holds, and the
chain gives $1<1/(D_1E_1)\le1$, the same contradiction. $B=1$ (i.e. $b\le E_1$): allowed, $\sigma(B)=0$. Nothing needs $P$ and $R$ to be related: the relation
"$r>T_a$" is a consequence ($A>1$ contains $r$) and is not used.

*Proof of Theorem 2.* Take $D_1=E_1=\Delta$, $T_a=2\sigma(b)K\Delta^2$, $T_b=2K\Delta^2$, $X=\sigma(b)$. Since $\sigma(b)>1$
and $K\ge1$, $T_a,T_b\ge2\Delta^2$, so the number of primes of $a$ above $T_a$ is $\le\log a/\log T_a\le K$, and of $b$ above
$T_b$ is $\le\log b/\log T_b\le K$. Take $k_a=k_b=K$. Then (3.1) reads $\frac1{2\Delta^2}+\frac1{2\Delta^2}\le\frac1{\Delta^2}$. $\square$

## 4. Counting cycles with a divisor in a window (no sieve)

Let $\mathcal C(x)$ be the set of 2-cycles $\{a,b\}$ with $b<a$, $b\le x$. Since each $n$ counted by $N(x)$ lies in a cycle
whose smaller member is $\le x$, $N(x)\le2\#\mathcal C(x)$. For $\{a,b\}\in\mathcal C(x)$: $\sigma(b)\le X(x)$ (§6.1) and
$a=b\sigma(b)\le Xx$.

**Lemma 4.1 (Count 1).** Let $P\ge1$ and let $1\le D_1<D_2$ with $D_1$ an integer. The number of cycles in $\mathcal C(x)$
with $p=P^+(b)\in(P,2P]$ such that $a$ has a divisor in $(D_1,D_2]$ is at most $x/D_1+x(D_2-D_1)/P$.

*Proof.* The cycle determines $(m,p)$ ($b=mp$), and $m<x/P$, so there are at most $x/P$ values of $m$. Fix $m$. If $a$
has a divisor $d\in(D_1,D_2]$, then $p\equiv c_d(m)\pmod{d^2}$ (Lemma 1.3). An interval of $P$ consecutive integers
meets a class mod $d^2$ in at most $P/d^2+1$ points. So the number of $p$ is at most
$\sum_{d=D_1+1}^{\lfloor D_2\rfloor}(P/d^2+1)\le P/D_1+(D_2-D_1)$, using $\sum_{d>D_1}d^{-2}<1/D_1$. Multiply by $x/P$. $\square$

**Lemma 4.2 (Count 2).** Let $R\ge1$ and $1\le E_1<E_2$, $E_1$ an integer. The number of cycles in $\mathcal C(x)$ with
$r=P^+(a)\in(R,2R]$ such that $b$ has a divisor in $(E_1,E_2]$ is at most $Xx/E_1+Xx(E_2-E_1)/R$.

*Proof.* Identical, with $(k,r)$, $a=kr\le Xx$, $k<Xx/R$, and Remark (iii) of §1. $\square$

Both counts use only the integrality of $p$ (resp. $r$) in one class; no sieve, no distribution of primes.

## 5. Proof of Corollary 1

Fix $z=2^{t_0}$. Split $\mathcal C(x)$:
- $p\le z$: $b$ is squarefree and $z$-smooth, $b\le x$: at most $\Psi^*(x,z)$ cycles.
- $r\le z$: $a$ is squarefree and $z$-smooth, $a\le Xx$, and $a$ determines the cycle: at most $\Psi^*(Xx,z)$.
- $p,r>z$: $p\in(P,2P]$, $r\in(R,2R]$ for unique $P=2^i$, $R=2^j$ with $i,j\ge t_0$, $2^i<x$, $2^j<Xx$.
  For this pair choose an integer $\Delta=\Delta_{ij}\ge1$ with $\Delta<P$, put
  $K=\log(Xx)/\log(2\Delta^2)$, $D_1=E_1=\Delta$, $T_a=2XK\Delta^2$, $T_b=2K\Delta^2$, $D_2=T_a\Delta$, $E_2=T_b\Delta$.
  Then $k_a,k_b\le K$ as in §3 ($a\le Xx$, $T_a,T_b\ge2\Delta^2$), (3.1) holds, and $a>p>P>\Delta$. By Prop. 3.1, the cycle
  is counted in Lemma 4.1 with $(P;D_1,D_2)$ or in Lemma 4.2 with $(R;E_1,E_2)$. (The counts of Lemmas 4.1/4.2 ignore
  the other prime's range, so they are upper bounds for the cycles of this pair; each cycle belongs to one pair, so the
  union bound over pairs is legitimate.)

Hence, dropping the $-\Delta$ terms,
$$\#\mathcal C(x)\le\Psi^*(x,z)+\Psi^*(Xx,z)+x\sum_{i,j\ge t_0}B_{ij},\qquad
B_{ij}=\frac{1+X}{\Delta}+2XK\Delta^3\bigl(2^{-i}+2^{-j}\bigr).\tag{5.1}$$

*Asymptotics.* $X\ll\log_3x$ (§6.1) and $K\le2L$. With $Q=2^{\min(i,j)}$ and $\Delta=\lfloor(Q/L)^{1/4}\rfloor$ (which is
$\ge1$ and $<P$ when $Q\ge L$), $B_{ij}\le 2(1+X)(L/Q)^{1/4}+8XL\cdot(Q/L)^{3/4}/Q\ll\log_3x\,L^{1/4}Q^{-1/4}$. There are at most
$2\lg(Xx)\ll L$ pairs with a given minimum, and $\sum_{t\ge t_0}2^{-t/4}\ll z^{-1/4}$. So the pair sum is
$\ll x\,L^{5/4}\log_3x\cdot z^{-1/4}$. For $\Psi^*\le\Psi$ use $\Psi(y,z)=y\exp(-(1+o(1))u\log u)$, $u=\log y/\log z$, uniformly
for $z\ge(\log y)^{2}$ [Canfield–Erdős–Pomerance 1983, Cor. to Thm 3.1; the upper bound alone is Rankin's method,
cf. §6.2]. Take $\log z=\sqrt2\sqrt{L\log_2x}$. Then $u=\sqrt{L/(2\log_2x)}$, $\log u=(\frac12+o(1))\log_2x$, so
$u\log u=(\frac1{2\sqrt2}+o(1))\sqrt{L\log_2x}$, and $z^{-1/4}=\exp(-\frac{\sqrt2}4\sqrt{L\log_2x})$, $\frac{\sqrt2}{4}=\frac1{2\sqrt2}$.
The factors $L^{5/4}\log_3x$ and $X$ are $\exp(O(\log_2x))=\exp(o(\sqrt{L\log_2x}))$. With $N(x)\le2\#\mathcal C(x)$, Corollary 1
follows. $\blacksquare$

*Optimality of the parameters within the method.* With windows $(\Delta_a,\cdot]$, $(\Delta_b,\cdot]$, Count 1 + Count 2
$\gtrsim x(1/\Delta_a+1/\Delta_b+\Delta_a^2\Delta_b/P+\Delta_a\Delta_b^2/R)$, whose minimum is $\asymp x\min(P,R)^{-1/4}$; and
balancing $z^{-\theta}$ against $\Psi(x,z)$ gives $c=\sqrt{\theta/2}$. So $\theta=\frac14$, $c=\frac1{2\sqrt2}\approx0.3536$.
If the windows are allowed to depend only on the cycle's own prime ($D_1=P^\theta$, $D_2=P^{1-\theta}$, $E_1=R^\theta$,
$E_2=R^{1-\theta}$), doubly exceptional cycles have $P>R^{1-2\theta}/2$, $R>P^{1-2\theta}/2$, and (3.1)
holds in the worst case $P\approx R^{1-2\theta}$ iff $\theta(2-2\theta)<(1-2\theta)^2$, i.e. $\theta<\frac{3-\sqrt3}6\approx0.2113$
(so $\theta=\frac15$ works), giving $c=\sqrt{\theta/2}<0.3251$. Pair-dependent windows are better.

**Where the method stops.** The residual is the set of cycles in which both $p$ and $r$ are small, i.e. both members are
smooth (a smooth member has divisors in every window of ratio $\ge$ its largest prime, so Counts 1/2 cover a smooth member
whenever the *other* member's largest prime is large; for both small the divisor argument gives nothing, because the
count $P/D_1+D_2$ exceeds $P$). We bound that set by $\Psi(x,z)$, one smoothness only. **HEURISTIC:** a joint bound
like $\Psi(x,z)\Psi(Xx,z)/x$ would push $c$ up, but needs equidistribution of $b'$ on smooth $b$; not attempted.

## 6. Explicit ingredients (for Theorem E)

**6.1 The bound $X$.** For squarefree $n\le x$ with $\omega(n)=k$, $p_1\cdots p_k\le n\le x$ and
$\sigma(n)\le\sum_{i\le k}1/p_i$. So $X(x):=\sum_{i\le k(x)}1/p_i$, $k(x)=\max\{k:p_1\cdots p_k\le x\}$, bounds $\sigma(b)$; the script
computes it exactly from primorials. No closed form is used. By Mertens, $X(x)\ll\log_3x$, which is all that Corollary 1 needs.

**6.2 Rankin for squarefree smooth numbers.** For $0<\alpha<1$:
$\Psi^*(y,z)\le\sum_{\mu^2(n)=1,P^+(n)\le z}(y/n)^\alpha=y^\alpha\prod_{p\le z}(1+p^{-\alpha})\le y^\alpha\exp\bigl(\sum_{p\le z}p^{-\alpha}\bigr)$.
With $y_0=10^7$ and $g(t)=t^{-\alpha}/\log t$ (decreasing), partial summation and $\vartheta(t)<1.01624\,t$ for all $t>0$
[Rosser–Schoenfeld 1962, Thm 9] give, for $z>y_0$,
$$\sum_{y_0<p\le z}p^{-\alpha}=\int_{y_0}^{z}g\,d\vartheta\le1.01624\int_{y_0}^{z}\frac{dt}{t^\alpha\log t}+g(y_0)\bigl(1.01624\,y_0-\vartheta(y_0)\bigr),$$
and $\int_{y_0}^z t^{-\alpha}dt/\log t=\mathrm{Ei}((1-\alpha)\log z)-\mathrm{Ei}((1-\alpha)\log y_0)$. (Derivation:
$\int g\,d\vartheta=g(z)\vartheta(z)-g(y_0)\vartheta(y_0)+\int\vartheta(-g')$; bound $\vartheta\le1.01624t$ in the two places where it
appears with a positive coefficient, then integrate $\int t(-g')$ by parts.) The sum over $p\le y_0$ and $\vartheta(y_0)$ are
computed exactly; $\alpha$ is optimised numerically.

**6.3 Theorem E, precisely.** For $x\ge10^{100}$, any integer $t_0\ge1$ and any choice of integers $\Delta_{ij}\ge1$ (with
$\Delta_{ij}<2^{i}$): $N(x)\le2[\Psi^*(x,2^{t_0})+\Psi^*(X x,2^{t_0})+x\sum B_{ij}]$, sum over $t_0\le i\le\lg x$,
$t_0\le j\le\lg(Xx)$, $B_{ij}$ as in (5.1) with $K=\log(Xx)/\log(2\Delta_{ij}^2)$ and $X=X(x)$ of §6.1, and $\Psi^*$ bounded by
§6.2. This is (5.1) with every constant explicit. The script groups pairs by $t=\min(i,j)$ and $|i-j|$; for $|i-j|\ge60$ it
uses $2^{-i}+2^{-j}\le2^{-t}(1+2^{-60})$ (each $B$ is increasing in this quantity at fixed $\Delta$).

## 7. Effective numbers

`effective.py` → `effective.out` ($t_0$, $\alpha$, $\Delta_{ij}$ optimised per $x$; 6.7 min):

| $x$ | $X$ | $z$ | $\log_{10}\Psi^*(x,z)$ | $\log_{10}\Psi^*(Xx,z)$ | $\log_{10}(x\sum B)$ | $\log_{10}$ bound on $N(x)$ | $c_{\rm eff}$ |
|---|---|---|---|---|---|---|---|
| $10^{100}$ | 1.980 | $2^{68}$ | 98.91 | 99.19 | 99.39 | **99.98** | 0.001 |
| $10^{200}$ | 2.091 | $2^{99}$ | 196.83 | 197.13 | 197.45 | **197.98** | 0.087 |
| $10^{500}$ | 2.223 | $2^{166}$ | 492.28 | 492.62 | 492.89 | **493.44** | 0.168 |
| $10^{1000}$ | 2.314 | $2^{246}$ | 986.69 | 987.04 | 987.23 | **987.82** | 0.210 |
| $10^{2000}$ | 2.398 | $2^{363}$ | 1978.12 | 1978.49 | 1978.78 | **1979.32** | 0.242 |
| $10^{5000}$ | 2.499 | $2^{608}$ | 4960.14 | 4960.53 | 4960.81 | **4961.35** | 0.271 |

$c_{\rm eff}=-\ln(\text{bound}/x)/\sqrt{\log x\log_2x}$. No clean closed form is claimed: a form
$x\exp(-c'\sqrt{\log x\log_2x})$ fitting these points would be checked only at grid points (**not a theorem**). Main loss at small $x$: the $\approx\log_2x$ dyadic pairs per minimum and the constant $(1+X)$; the
Rankin bound for $\Psi^*$ loses a factor $e^{O(u)}$ against the truth. The effective $c$ creeps up slowly toward $0.354$.

## 8. Numerical sanity (`numcheck.py` → `numcheck.out`, 25 s)

$P=10^5$, 300 random squarefree $m\in[6,3000]$ ($\omega\ge2$), all 8392 primes $p\in(P,2P]$:
(A) prime classes: $1{,}860{,}506{,}400$ checks of Lemma 1.3 for $\ell\le5623$: 0 mismatches.
(B) composite $d$ (2–3 primes $\le60$, $\gcd(d,m')=1$), over all integers in $(P,2P]$, 60 values of $m$: 7872 $d$'s, the
valid set is always one class mod $d^2$ of size $\lfloor P/d^2\rfloor$ or $\lceil P/d^2\rceil$: 0 failures.
(C) Window counts vs the bound $P/D_1+D_2-D_1$ (integers, 20 $m$; primes, 300 $m$):

| $(D_1,D_2)$ | bound | integers max / mean | primes max / mean | max/bound |
|---|---|---|---|---|
| (10, 1000) | 10990 | 4158 / 3431 | 396 / 271 | 0.38 |
| (18, 5623) | 11161 | 2358 / 1855 | 206 / 141 | 0.21 |
| (30, 3000) | 6303 | 1449 / 1152 | 131 / 90 | 0.23 |
| (100, 1000) | 1900 | 425 / 329 | 44 / 25 | 0.22 |
| (100, 3000) | 3900 | 443 / 341 | 46 / 26 | 0.11 |
| (316, 3162) | 3162 | 137 / 103 | 17 / 8 | 0.04 |

The bound holds everywhere; the true count of primes is 25–400 times smaller (no sieve was used, so the
$1/\log P$ and the density of valid $d$ are given away; this costs only $\exp(O(\log_2x))$ in Theorem 1).

## References

- V. Ufnarovski, B. Åhlander, *How to differentiate a number*, J. Integer Seq. 6 (2003), Art. 03.3.4 (Theorems 4 and 5).
- J. B. Rosser, L. Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois J. Math. 6 (1962) 64–94,
  Theorem 9 ($\vartheta(t)<1.01624\,t$); the only input from that paper. The reviewer could not fetch the paper; the numerical
  consequence ($\max\vartheta(t)/t=0.99981$ for $t\le10^7$) was checked directly.
- E. R. Canfield, P. Erdős, C. Pomerance, *On a problem of Oppenheim concerning "factorisatio numerorum"*, J. Number Theory 17
  (1983) 1–28 (uniform $\Psi(x,y)=xu^{-u(1+o(1))}$; only the upper bound, i.e. Rankin's method, is used).
- C. Pomerance, *On composite n for which φ(n) | n−1, II*, Pacific J. Math. 69 (1977) 177–186; *On amicable numbers*, in
  Analytic Number Theory (Springer 2015), Theorem 1.1. Methodological ancestors: the largest prime factor, the smooth part and a
  divisor in a middle range.

## 9. Comparison with the amicable-number bounds

The shape $\sqrt{\log x\,\log_2x}$ of Corollary 1 (and of C61) is stronger than Pomerance's 2015 bound for amicable numbers,
$x/\exp\bigl((\tfrac12+o(1))\sqrt{\log x\,\log_3x}\bigr)$ (*On amicable numbers*, Theorem 1.1), which has $\log_3x$ in the
exponent. This compares two different problems and is not an improvement of Pomerance's theorem. Pollack (arXiv 2610.05661, 2026) has the much
stronger amicable bound $x\exp\{-(\tfrac12+o(1))\log x\,\log_3x/\log_2x\}$. His method does not transfer to 2-cycles, because the
logarithmic derivative $n'/n$ is additive (Leibniz rule), not multiplicative like $\sigma(n)/n$: $\sigma(n)=\sum_{\ell\mid n}1/\ell$ adds over coprime factors, whereas the
multiplicative structure of the divisor sum is what that method uses. Nothing here beats the amicable state of the art.

## 10. Lean

Theorem 2 is kernel-checked: `Erdos307.TwoCycleWindow.theorem2` (members squarefree, $b<a$, $a'=b$, $b'=a$, $1\le\Delta<a$) and `theorem2_sig`, the same conclusion from $\sigma(a)\sigma(b)=1$, $\sigma(a)<1$ and $b\le a$ with no derivative,
in `lean/Erdos307/TwoCycleWindow/` (see `README.md` there); the axioms are `propext`, `Classical.choice`, `Quot.sound`. Squarefreeness of the members (Lemma 1.1) is a hypothesis of the Lean statement. Lemmas 1.2 and 1.3 and §§4–7 are not formalised.
