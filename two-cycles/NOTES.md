# Two-cycles of the arithmetic derivative have density zero

Date 2026-11-28. Claim C52. Status: REFEREED (the sieve citations were checked for form, not line by line). The review is
`../reviews/two-cycles/REVIEW.md`; the numerical evidence is `keylemma_test.py` with output `keylemma_test.out`
(run with `python3 -I keylemma_test.py`, needs numpy).

The method is anticoncentration, modelled on Erdős (1955) for amicable numbers. The set is conjecturally empty (it is
the set of members of prime solutions of Erdős #307), so the theorem is an upper bound for a set believed to be empty,
and it does not decide #307.

## Statement

**Theorem.** As $x\to\infty$,
$$\#\{n\le x:\ n''=n,\ n'\ne n\}\ \ll\ x\,\frac{\log\log\log\log x}{\sqrt{\log\log x}} .$$
So the integers lying on a 2-cycle of the arithmetic derivative have natural density zero.

Notation. $\ell,p,q$ always denote primes. $\sigma(n):=\sum_{\ell\mid n}1/\ell$ (this is Bonfioli's "mass" $s$).
$P^+(n)$ is the largest prime factor, with $P^+(1)=1$. $\pi(y;d,c)$ counts primes $p\le y$ with
$p\equiv c \pmod d$. $\log_k$ is the $k$-fold iterated logarithm. Constants $C_i$ and the implied
constants are absolute unless stated otherwise. "For large $x$" means $x\ge x_0$, with $x_0$ absolute.

For squarefree $n$ we have $n'=n\,\sigma(n)$, and for any $m$ and any prime $p$ we have $(mp)'=m'p+m$.

## 1. Structure of 2-cycles (Ufnarovski–Åhlander)

**Lemma 1.** Let $n''=n$ with $n'\ne n$. Then $n\ge2$, $n'\ge 2$, both $n$ and $n'$ are squarefree,
$\gcd(n,n')=1$ and $\sigma(n)\sigma(n')=1$. Exactly one of $\{n,n'\}$ has $\sigma>1$, and it is
the smaller of the two.

*Proof.* $n=0$ is fixed and $1''=0$, so $n\ge2$; likewise $n'\ge2$, since $(n')''=n'$ and $(n')'=n\neq n'$.
Suppose $p^k\,\|\,n$ with $k\ge2$. If $k\ge p$, write $n=p^pM$. If $M=1$ then $n$ is a fixed point,
which is excluded. If $M>1$ then [UÅ, Thm 4] gives $n'=p^p(M+M')$, again of the form $p^pM_1$ with
$M_1>M>1$, so the iterates increase strictly and $n''>n$, a contradiction. If $2\le k<p$ then
[UÅ, Thm 5] gives $v_p(n')=k-1$, and since $1\le k-1<p$ it also gives $v_p(n'')=k-2\neq k$, again a
contradiction. So $n$ is squarefree. Applying the same argument to $n'$ (which satisfies the same
hypotheses) shows that $n'$ is squarefree. By [UÅ, Cor. 2], squarefree $n$ have $\gcd(n,n')=1$.
Now $n'=n\sigma(n)$ and $n=n'\sigma(n')$, so $\sigma(n)\sigma(n')=1$. We have $\sigma(n)\ne1$,
because $\sigma(n)=n'/n$ with $\gcd(n',n)=1$ and $n\ge2$. Finally $n'=n\sigma(n)$ is larger than
$n$ exactly when $\sigma(n)>1$. $\square$

(This is what UÅ state on p. 5 of their paper. The proof above makes it self-contained apart from UÅ Theorems 4–5,
which are two-line Leibniz computations.)

Equivalence with #307: a prime solution of #307 is exactly a 2-cycle {n, n′} of the arithmetic derivative, so the
theorem says that the members of prime solutions have density zero.

**Reduction.** Let $\mathcal B(x)$ be the set of $b\le x$ such that $b$ is squarefree, $\sigma(b)>1$
and $\sigma(b)\,\sigma(b')=1$. Distinct 2-cycles are disjoint. Each cycle $\{a,b\}$ with $b<a$
has $b\in\mathcal B$ by Lemma 1, and if a member is $\le x$ then $b\le x$. Hence
$$\#\{n\le x: n''=n\ne n'\}\le 2\,\#\mathcal B(x).$$

**Anatomy.** Let $b\in\mathcal B(x)$. Since $\sigma(b)>1>1/2$, $b$ is not prime, so we can write $b=mp$ with
$p=P^+(b)\ge3$, $m\ge2$ squarefree, and $P^+(m)<p$. Then
$$b'=m'p+m,\qquad \sigma(b)=\sigma(m)+\tfrac1p,\qquad \sigma(m)>1-\tfrac13=\tfrac23,$$
and the cycle condition reads
$$\sigma(m'p+m)=\frac1{\sigma(m)+1/p}\in J_m:=\Bigl[\frac1{\sigma(m)+1/P^+(m)},\ \frac1{\sigma(m)}\Bigr],\qquad
|J_m|=\frac{1}{P^+(m)\,\sigma(m)\,(\sigma(m)+1/P^+(m))}<\frac{9}{4P^+(m)}. \tag{1.1}$$
The width is exact: $1/\sigma(m)-1/(\sigma(m)+1/P^+(m))=\bigl(1/P^+(m)\bigr)/\bigl(\sigma(m)(\sigma(m)+1/P^+(m))\bigr)$.
The bound $9/(4P^+(m))$ uses only $\sigma(m)>2/3$ and is not optimal (the exact width is $<1/(\sigma(m)^2P^+(m))$, smaller when $\sigma(m)$ is large); the proof needs only $|J_m|\ll 1/P^+(m)$.
The interval $J_m$ depends on $m$ only.

## 2. Arithmetic of the shifted values $N_p=m'p+m$

Fix a squarefree $m\ge2$. Then $m'\ge1$ and $\gcd(m,m')=1$ (UÅ Cor. 2, or directly
$m'\equiv m/\ell\not\equiv0\pmod\ell$ for $\ell\mid m$). For a prime $p\nmid m$, set $N_p=m'p+m$. Then:

* if $\ell\mid m'$, then $N_p\equiv m\not\equiv0\pmod\ell$;
* if $\ell\mid m$ (so $\ell\ne p$), then $N_p\equiv m'p\not\equiv0\pmod\ell$;
* if $\ell\nmid mm'$, then $\ell\mid N_p\iff p\equiv c_\ell:=-m\,\overline{m'}\pmod\ell$, and $c_\ell\not\equiv0$.

For a squarefree $d$ composed of primes not dividing $mm'$, the condition $d\mid N_p$ is $p\equiv c_d\pmod d$
for one CRT class $c_d$, coprime to $d$. When $2\nmid mm'$, every odd $p$ has $2\mid N_p$.

## 3. Key Lemma

Set $q_\ell:=1/(\ell-1)$, so $q_2=1$ and $q_\ell\le 1/2$ for $\ell\ge3$. For $V\ge3$ define
$$S=S_m(V):=\{\ell\le V:\ \ell\nmid mm'\},\qquad W_m(V):=\sum_{\ell\in S,\ \ell\ge3}\frac1{\ell-1}.$$

**Lemma 2 (Key Lemma).** (Numbered as in `keylemma_test.py`.) There is an absolute $C_3$ with the following property. Let $x$ be large, let
$2\le m\le x$ be squarefree, and let $\exp(\sqrt{\log x})\le y\le x$. Let $I\subset\mathbb R$ be an interval
with $|I|\le\frac13\exp(-\sqrt{\log x})$. Then
$$\#\{p\le y:\ p\nmid m,\ \sigma(m'p+m)\in I\}\ \le\ C_3\,\frac{\pi(y)}{\sqrt{\log\log x}}.$$

*Proof.* Put $V:=\exp(\sqrt{\log y})$ and $z:=y^{1/10}$. Then $|I|\le 1/(3V)$, $\log V\ge(\log x)^{1/4}$,
and for large $x$ we have $V<z$ (because $\log y>100$). Since $\sigma(m)\le\log x$, we get $m'=m\sigma(m)\le x\log x$, and so
$N_p\le m'y+m\le x^3$ and $mm'\le x^3$.

Write $\sigma(N)=\sigma^{\le}(N)+\sigma^{>}(N)$, splitting the primes of $N$ at $V$. Let $E_p:=\{\ell\le V:\ell\mid N_p\}$
and $d_p:=\prod_{\ell\in E_p}\ell$. By §2, $E_p\subseteq S$ whenever $p\nmid m$.

*(a) Tail.* We sum over primes $p\le y$ with $p\nmid m$. Primes $\ell\in(V,\sqrt y]$ contribute, by
Brun–Titchmarsh in the Montgomery–Vaughan form $\pi(y;\ell,c)\le 2y/(\phi(\ell)\log(y/\ell))$,
at most
$\sum_{V<\ell\le\sqrt y}\frac1\ell\cdot\frac{4y}{(\ell-1)\log y}\le \frac{4y}{\log y}\cdot\frac{4}{V\log V}$
for large $V$ (using $\sum_{\ell>V}\ell^{-2}\sim 1/(V\log V)$). Primes $\ell>\sqrt y$ dividing $N_p\le x^3$ number at most
$6\log x/\log y$, and each contributes less than $y^{-1/2}$. Using $\pi(y)\ge y/\log y$,
$$\sum_p\sigma^{>}(N_p)\le\pi(y)\Bigl(\frac{16}{V\log V}+\frac{6\log x}{\log y}\,y^{-1/2}\Bigr),$$
so by Markov
$$\#\{p:\sigma^{>}(N_p)>\tfrac1{3V}\}\le\pi(y)\Bigl(\frac{48}{\log V}+18V\frac{\log x}{\log y}y^{-1/2}\Bigr)\le \pi(y)\,(\log x)^{-1/5}$$
for large $x$.

*(b) Large smooth part.* Suppose $d_p>y^{1/4}$. Multiply the primes of $d_p$ together in increasing
order and stop at the first partial product exceeding $y^{1/4}$. This gives a squarefree $d\mid N_p$
with $y^{1/4}<d\le Vy^{1/4}\le y^{1/3}$, $P^+(d)\le V$ and all prime factors in $S$. By §2 and Brun–Titchmarsh,
$\#\{p\le y: d\mid N_p\}\le\pi(y;d,c_d)\le 3\pi(y)/\phi(d)$. By Rankin's trick with $\alpha=1/\log V$ (so $\ell^\alpha\le e$ for $\ell\le V$),
$$\sum_{\substack{d>y^{1/4}\\ P^+(d)\le V,\ \mu^2(d)=1}}\frac1{\phi(d)}\le y^{-\alpha/4}\prod_{\ell\le V}\Bigl(1+\frac{\ell^\alpha}{\ell-1}\Bigr)
\le e^{-\sqrt{\log y}/4}\,e^{O(1)}(\log V)^{e},$$
so $\#\{p:d_p>y^{1/4}\}\ll\pi(y)(\log y)^{e/2}e^{-\sqrt{\log y}/4}\le \pi(y)(\log x)^{-1}$.

*(c) Main part: a sieve bound for each pattern.* Let $\mu$ be the product probability measure on subsets
$E\subseteq S$ that puts $\ell\in E$ independently with probability $q_\ell$:
$\mu(E)=\prod_{\ell\in E}q_\ell\prod_{\ell\in S\setminus E}(1-q_\ell)$. For $E\subseteq S$ with
$d_E:=\prod_{\ell\in E}\ell\le y^{1/4}$, let $A(E):=\#\{p\in(z,y]:p\nmid m,\ E_p=E\}$. **Claim:** $A(E)\le C_1\,\pi(y)\,\mu(E)$.

If $2\in S\setminus E$, then $A(E)=0=\mu(E)$, because every odd $p$ has $2\mid N_p$. Otherwise every
counted $p$ is an integer $n\le y$ with $n\equiv c_E\pmod{d_E}$, and it satisfies:
$(n,\ell)=1$ for every $\ell<z$ with $\ell\nmid d_E$ (since $n$ is a prime $>z$); and
$n\not\equiv c_\ell\pmod\ell$ for every $\ell\in S\setminus E$ (since $\ell\nmid N_p$, and $\ell\le V<z$).
Apply the upper-bound sieve to $\mathcal A=\{n\le y:n\equiv c_E \ (d_E)\}$, with $X=y/d_E\ge y^{3/4}$ and
sifting primes $\ell<z$, $\ell\nmid d_E$. Take $\omega(\ell)=2$ (the classes $0$ and $c_\ell$, which are distinct) for $\ell\in S\setminus E$, and $\omega(\ell)=1$ otherwise.
Note $\omega(2)=1$ here. Then $\omega(\ell)/\ell\le 2/3$, so $(\Omega_1)$ holds with $A_1=3$; $(\Omega_2(2))$ holds by Mertens; and the remainders satisfy $|R_\delta|\le\omega(\delta)$.
By [HR, Thm 2.2] (the hypotheses are: $(\Omega_1)$ $0\le\omega(\ell)/\ell\le 1-1/A_1$, here with $A_1=3$; $(\Omega_2(\kappa))$
$\sum_{w\le\ell<z}\omega(\ell)\log\ell/\ell\le\kappa\log(z/w)+A_2$ for $2\le w\le z$, here $\kappa=2$ with an absolute $A_2$; and $(R)$
$|R_\delta|\le\omega(\delta)$ for squarefree $\delta$ composed of the sifting primes. The conclusion is
$S(\mathcal A;z)\ll X\prod_{\ell<z}(1-\omega(\ell)/\ell)$ for $z\le X$, with a constant depending only on $\kappa,A_1,A_2$),
$$A(E)\ll X\prod_{\substack{\ell<z\\ \ell\nmid d_E}}\Bigl(1-\frac1\ell\Bigr)\prod_{\substack{\ell\in S\setminus E\\ \ell\ge3}}\Bigl(1-\frac1{\ell-1}\Bigr),$$
using $(1-2/\ell)=(1-1/\ell)(1-1/(\ell-1))$. By Mertens, the first product is at most
$\frac{20}{\log y}\cdot\frac{d_E}{\phi(d_E)}$ for large $y$. So
$A(E)\ll\frac{y}{\log y}\cdot\frac1{\phi(d_E)}\prod_{S\setminus E}(1-q_\ell)\ll\pi(y)\,\mu(E)$, since
$1/\phi(d_E)=\prod_{\ell\in E}q_\ell$. This proves the Claim.

*(d) Assembly.* Let $p\in(z,y]$ with $p\nmid m$ and $\sigma(N_p)\in I$, and suppose $p$ is not exceptional in (a) or (b). Then
$\sigma^{\le}(N_p)=\sum_{\ell\in E_p}1/\ell\in I^*:=I-[0,\tfrac1{3V}]$, an interval of length $\lambda\le\frac2{3V}$,
and $d_{E_p}\le y^{1/4}$. Summing the Claim over the admissible patterns,
$$\#\{\text{such }p\}\le\sum_{E:\ \sum_{E}1/\ell\in I^*}A(E)\le C_1\pi(y)\,\Pr\nolimits_\mu\Bigl[Z\in I^*\Bigr],\qquad Z:=\sum_{\ell\in S}\frac{X_\ell}\ell,$$
where the $X_\ell\sim\mathrm{Bernoulli}(q_\ell)$ are independent.

*(e) Anticoncentration in the model (Kolmogorov–Rogozin).* For independent summands, the concentration function
$Q(Z;\lambda)=\sup_t\Pr[Z\in[t,t+\lambda]]$ satisfies
$Q(Z;\lambda)\le C_{KR}\,\lambda\bigl(\sum_\ell\lambda_\ell^2(1-Q(X_\ell/\ell;\lambda_\ell))\bigr)^{-1/2}$ for any $0<\lambda_\ell\le\lambda$
(Kolmogorov–Rogozin; Kesten's form; see Petrov, *Sums of Independent Random Variables*, Ch. III). Take $\lambda_\ell=\lambda<1/V\le1/\ell$.
Then $X_\ell/\ell$ is a two-point law with gap $1/\ell>\lambda$, so $Q(X_\ell/\ell;\lambda)=\max(q_\ell,1-q_\ell)=1-q_\ell$ for $\ell\ge3$, and
$$\Pr\nolimits_\mu[Z\in I^*]\le Q(Z;\lambda)\le C_{KR}\,W_m(V)^{-1/2}.$$

*(f) Lower bound for $W_m(V)$, uniformly in $m$.* By Mertens, $\sum_{3\le\ell\le V}\frac1{\ell-1}\ge\log\log V-1$. The primes dividing
$mm'\le x^3$ remove at most $\sum_{\ell\mid mm'}\frac1{\ell-1}\le\sum_{\ell\mid mm'}\frac1\ell+0.8\le\log_3 x+C_2$. Here we use the
standard bound $\sum_{\ell\mid n}1/\ell\le\log_3 n+O(1)$: the sum is largest when $n$ is a primorial, and
$\omega(n)\le 2\log n/\log\log n$. Since $\log\log V=\frac12\log\log y\ge\frac14\log\log x$,
$$W_m(V)\ge\tfrac14\log_2x-\log_3x-C_2-1\ge\tfrac15\log_2 x\qquad(x\text{ large}).$$

Combining (a)–(f), and adding the at most $\pi(z)\le \pi(y)(\log x)^{-1}$ primes $p\le z$:
$$\#\{p\le y:p\nmid m,\ \sigma(N_p)\in I\}\le\pi(y)\Bigl(C_1C_{KR}\sqrt{5/\log_2x}+3(\log x)^{-1/5}\Bigr)\le C_3\frac{\pi(y)}{\sqrt{\log_2x}}.\ \square$$

**What is uniform.** Nothing depends on $m$ except the excluded set $\{\ell\mid mm'\}$. Its effect is
controlled in (f) by the deterministic bound $\sum_{\ell\mid n}1/\ell\le\log_3n+O(1)$. That is why the
bound is $\sqrt{\log_2 x}$ and not better: the model sum keeps the weight of the primes up to $V$ that do not divide $mm'$, and that
weight is $\ge\frac12\log_2y-\log_3x$ in the worst case. No Siegel–Walfisz or Bombieri–Vinogradov
input is needed. Only Brun–Titchmarsh and a fixed-dimension upper-bound sieve are used, because only
*upper* bounds for pattern probabilities are needed.

## 4. Proof of the Theorem

Let $u:=\log_3x$ and $Z_0:=7\exp(\sqrt{\log x})$. Split $\mathcal B(x)$, writing $b=mp$ as in §1.

*E1: $P^+(b)\le x^{1/u}$.* At most $\Psi(x,x^{1/u})\ll xe^{-u/2}=x(\log_2x)^{-1/2}$ [Tenenbaum, III.5, Thm 1].

*E2: $P^+(b)>x^{1/u}$ and $P^+(m)\le Z_0$.* Then $m\le x^{1-1/u}$, and the count is at most
$$\sum_{\substack{m\le x^{1-1/u}\\ P^+(m)\le Z_0}}\pi(x/m)\le\frac{2ux}{\log x}\sum_{P^+(m)\le Z_0}\frac1m\le\frac{2ux}{\log x}\prod_{\ell\le Z_0}\Bigl(1-\frac1\ell\Bigr)^{-1}
\ll\frac{ux\log Z_0}{\log x}\ll\frac{x\log_3x}{\sqrt{\log x}}.$$

*Main: $p>x^{1/u}$ and $P^+(m)>Z_0$.* Here $y:=x/m\ge p>x^{1/u}\ge\exp(\sqrt{\log x})$, and by (1.1) and $\sigma(m)>2/3$ we get
$|J_m|<\frac{9}{4Z_0}<\frac13e^{-\sqrt{\log x}}$. For fixed $m$, every such $b=mp$ yields a prime $p\le y$ with $p\nmid m$ and
$\sigma(m'p+m)\in J_m$. Lemma 2 with $I=J_m$ gives
$$\#\mathrm{Main}\le\frac{C_3}{\sqrt{\log_2x}}\sum_{m\le x^{1-1/u}}\pi(x/m)\le\frac{2C_3x}{\sqrt{\log_2x}}\sum_{m\le x^{1-1/u}}\frac{1}{m\log(x/m)}
\le\frac{2C_3x\,(1+\log u)}{\sqrt{\log_2x}}.$$
The last sum is $\le\frac1{\log x}+\int_1^{x^{1-1/u}}\frac{dt}{t\log(x/t)}=\frac1{\log x}+\log u$, because $t\log(x/t)$ increases for $t<x/e$.

Summing, $\#\mathcal B(x)\ll x(\log_2x)^{-1/2}\log_4x$, and the Theorem follows from the Reduction. $\blacksquare$

## 5. Remarks: scope, and what does not extend

1. **No squarefreeness assumption is needed in the final statement.** The Theorem counts *all* solutions of $n''=n$
   other than the fixed points $p^p$. Lemma 1 derives squarefreeness from UÅ Theorems 4–5. This is (T-b) for period 2
   in its strongest form.
2. **Rate.** The bound $(\log_2x)^{-1/2}$ (up to $\log_4$) is the natural limit of this argument. A Poisson number of
   "hit" primes $\ell\le V$, with mean $\asymp\log_2 x$, has point masses of size $\asymp(\log_2x)^{-1/2}$. Improving it would need
   either a genuinely better concentration bound for $\sigma$ on shifted primes at scale $1/P^+(m)$ (the true
   concentration of the Erdős–Wintner law of $\sigma$ is presumably far smaller), or a way to use the exact
   equation $(m'p+m)'=mp$ beyond the real number $\sigma(m'p+m)$. The $\log_4 x$ factor comes from overcounting
   $\sum_m\pi(x/m)\asymp x\log u$; it can probably be removed with more care.
3. **Period $k\ge3$ (not proved).** The argument needs (i) that the target iterate is a function of
   $N_p=m'p+m$ only through an *additive* function of $N_p$, and (ii) squarefreeness, so that $n'=n\sigma(n)$.
   For $k=2$ the condition is $\sigma(N_p)\in J_m$. For $k=3$ it becomes $\sigma(N_p)\,\sigma(N_p')\in J_m$, and $N_p'$
   depends on the full factorization of $N_p$. The pattern $E_p$ of small primes of $N_p$ does not determine
   $\sigma(N_p')$ even approximately, so the sieve-pattern comparison in Lemma 2(c) has nothing to compare.
   Varying a different member of the cycle meets the same obstruction one step later. In addition, (ii) is not available:
   for $k\ge3$, UÅ Theorem 5 only forces period $\ge v_p(n)+1$, and $v_p$ may return from $0$ to any value in one step.

4. **Same proof, other targets (sketch, not separately checked).** For any fixed $c>0$ and $\kappa>1/2$,
   $\#\{n\le x\ \text{squarefree}:\sigma(n)>\kappa,\ \sigma(n)\sigma(n')=c\}$ obeys the same bound. The window becomes
   $c/(\sigma(m)+1/p)$, of width $\le c/((\kappa-\tfrac13)^2P^+(m))$.

## References

* [UÅ] V. Ufnarovski, B. Åhlander, *How to differentiate a number*, J. Integer Seq. 6 (2003), Art. 03.3.4. Theorems 4–6,
  Corollary 2, Conjectures 3–4 (p. 4–5).
* [HR] H. Halberstam, H.-E. Richert, *Sieve Methods*, 1974, Theorem 2.2.
* H. L. Montgomery, R. C. Vaughan, *The large sieve*, Mathematika 20 (1973) (Brun–Titchmarsh with constant 2).
* G. Tenenbaum, *Introduction to Analytic and Probabilistic Number Theory*, III.5 (Rankin; $\Psi(x,y)\ll xe^{-u/2}$).
* B. A. Rogozin (1961); C.-G. Esseen (1966); H. Kesten (1969); V. V. Petrov, *Sums of Independent Random Variables* (1975),
  Ch. III (Kolmogorov–Rogozin concentration inequality).
