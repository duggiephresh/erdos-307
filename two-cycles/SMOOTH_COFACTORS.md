# Smooth cofactors: two density bounds for 2-cycles with constants $\sqrt{3/8}$ and $2/3$

Date 2026-11-28. Claims C67 (Theorem S) and C68 (Theorem S′). Status: REFEREED (Theorem S in two passes; Theorem S′ in one
pass; the review is `../reviews/two-cycles-smooth-cofactors/REVIEW.md`).

The set counted, $\{n:n''=n\ne n'\}$, is conjecturally empty (it is the set of members of prime solutions of Erdős #307),
so these are upper bounds for a set believed to be empty. They do not decide #307.

Notation: $\ell,p,q,r$ primes; $P^+(n)$ the largest prime factor; $\log_2=\log\log$, $\log_3=\log\log\log$ (never a base-2
logarithm; the base-2 logarithm of $t$ is written $\log t/\log2$); $\Psi(y,w)=\#\{n\le y:P^+(n)\le w\}$;
$N(x)=\#\{n\le x:n''=n\ne n'\}$; for squarefree $n$, $\sigma(n)=\sum_{\ell\mid n}1/\ell$, so $n'=n\sigma(n)$.
$L=\log x$, $S=\sqrt{L\log_2x}$, $c=\sqrt{3/8}=\sqrt6/4$, $z_0=\exp(\sqrt{2/3}\,S)$. "Saving $s$" for a quantity $Q$ means
$Q\le x\,e^{-(s+o(1))S}$ with $o(1)\to0$ as $x\to\infty$, uniformly in the stated parameters. [W] is `WINDOW.md`, [K] is
`SUBEXP.md`.

## 0. Results

**Theorem S.** $N(x)\le x\exp\bigl(-(\sqrt{3/8}+o(1))\sqrt{\log x\,\log_2x}\bigr)$ as $x\to\infty$.

**Theorem S′.** $N(x)\le x\exp\bigl(-(\tfrac23+o(1))\sqrt{\log x\,\log_2x}\bigr)$ as $x\to\infty$.

For comparison, [W] has constant $1/(2\sqrt2)\approx0.354$ and [K] has $1/\sqrt6\approx0.408$; $\sqrt{3/8}\approx0.612$ and
$2/3\approx0.667$. Theorem S uses [W] and the smooth-number bound only (no Kloosterman bound); Theorem S′ adds the
$k$-variable count of [K]. Theorem S′ supersedes Theorem S, [K] and [W] Corollary 1 as to the constant.

The new input in both is that the cofactor of the largest prime is smooth, so the number of cofactors is a smooth-number
count, and this saving multiplies with the saving from the divisor window.

## 1. Inputs

**From [W] (refereed).**
- **[W] Lemma 1.1.** In a 2-cycle $\{a,b\}$, $b<a$: $a,b$ squarefree, $\gcd(a,b)=1$, $\sigma(a)\sigma(b)=1$,
  $\sigma(b)>1>\sigma(a)$, $a=b\sigma(b)$, $b=a'$; neither member is prime.
- **[W] Lemma 1.3.** For squarefree $m$ and squarefree $d$ there is a class $c_d(m)\bmod d^2$ depending only on $(m,d)$ such that,
  in a 2-cycle with $b=mp$, $p=P^+(b)$, every $d\mid a$ has $p\equiv c_d(m)\pmod{d^2}$. Symmetrically (Remark (iii)), with
  $a=kr$, $r=P^+(a)$, every $d\mid b$ has $r\equiv c_d(k)\pmod{d^2}$.
- **[W] Proposition 3.1 (gap proposition).** Let $D_1,E_1\ge1$ be integers, $D_1<a$, $T_a,T_b>1$, $D_2=T_aD_1$, $E_2=T_bE_1$,
  $k_a\ge\#\{q\mid a:q>T_a\}$, $k_b\ge\#\{q\mid b:q>T_b\}$, $X\ge\sigma(b)$. If $Xk_a/T_a+k_b/T_b\le1/(D_1E_1)$, then $a$ has a
  divisor in $(D_1,D_2]$ or $b$ has a divisor in $(E_1,E_2]$. ($D_1\ne E_1$ is allowed.)
- **[W] §4 and §6.1.** $\mathcal C(x)$ is the set of cycles with $b<a$, $b\le x$; $N(x)\le2\#\mathcal C(x)$; $\sigma(b)\le X=X(x)$
  with $X(x)=\sum_{i\le k(x)}1/p_i$, $k(x)=\max\{k:p_1\cdots p_k\le x\}$, so $X\ll\log_3x$ by Mertens; $a\le Xx$.

**From [K] (for Theorem S′ only).** Lemma 1 (the cycle congruence for several primes: if $b=m\,p_1\cdots p_k$ and $d\mid a$ is
squarefree, then $\gcd(d,b)=1$ and $\sum\bar p_i\equiv C_d(m)\pmod{d^2}$, with $C_d$ depending only on $(m,d)$; symmetrically for
$d\mid b$), Lemma 3 (the $k$-variable count $M_d(C;P_1,\dots,P_k)$, from Estermann's bound via Lemma 2 there), Lemma 4 (the
$S$-type count).

**[Ψ] Smooth-number upper bound (cited, standard).** For every fixed $\epsilon>0$,
$\Psi(y,w)\le y\exp\bigl(-(1+o(1))\,u\log u\bigr)$, $u=\log y/\log w$, uniformly for $w\ge(\log y)^{1+\epsilon}$ as
$u\to\infty$. (de Bruijn 1966; Canfield–Erdős–Pomerance 1983; the upper bound alone is Rankin's method,
$\Psi(y,w)\le y^\alpha\prod_{p\le w}(1-p^{-\alpha})^{-1}$ with $\alpha=1-\log(u\log u)/\log w$; see Hildebrand–Tenenbaum 1993 and
Tenenbaum, *Introduction to analytic and probabilistic number theory*, III.5.) Squarefreeness is not needed.

**Lemma 0 (the range used).** Fix $0<\alpha_0<\alpha_1$. Uniformly for $y$ with $\log y=L+O(S)$ and $w$ with
$\log w=\alpha S+O(1)$, $\alpha\in[\alpha_0,\alpha_1]$:
$$\Psi(y,w)\le y\exp\bigl(-(\tfrac1{2\alpha}+o(1))S\bigr).$$
*Proof.* $w\ge e^{\alpha_0S/2}\ge(\log y)^2$, and $u=\log y/\log w=\alpha^{-1}\sqrt{L/\log_2x}\,(1+O(S/L+1/S))\to\infty$. Further
$\log u=\tfrac12\log_2x-\tfrac12\log_3x-\log\alpha+o(1)=(\tfrac12+o(1))\log_2x$ uniformly in $\alpha$, so
$u\log u=(1+o(1))\frac{L\log_2x}{2\alpha S}=(\frac1{2\alpha}+o(1))S$. Apply [Ψ] with $\epsilon=1$. $\square$

Consequences used (with $y=x/P$ or $Xx/R$, $w=2P$ or $2R$, $P=2^i$, $\alpha=\log P/S\in[\alpha_0,10]$; and $y\in\{x,Xx\}$, $w=z_0$):
$P\,\Psi(x/P,2P)\le x\,e^{-(1/(2\alpha)+o(1))S}$, $R\,\Psi(Xx/R,2R)\le x\,e^{-(1/(2\beta)+o(1))S}$ (as $X=e^{o(S)}$), and
$\Psi(x,z_0),\Psi(Xx,z_0)\le x\,e^{-(c+o(1))S}$ since $1/(2\sqrt{2/3})=c$.

## 2. Lemmas for Theorem S

**Lemma 1 (counts with a smooth cofactor).** Let $P\ge1$ and integers $1\le D_1<D_2$. The number of cycles in $\mathcal C(x)$
with $p=P^+(b)\in(P,2P]$ such that $a$ has a divisor in $(D_1,D_2]$ is at most
$$\Psi(x/P,2P)\,(P/D_1+D_2)\quad\text{and also at most}\quad (x/P)(P/D_1+D_2)\ \text{([W] Lemma 4.1)}.$$
Symmetrically, with $r=P^+(a)\in(R,2R]$ and a divisor of $b$ in $(E_1,E_2]$: at most $\Psi(Xx/R,2R)(R/E_1+E_2)$, and at most
$(Xx/R)(R/E_1+E_2)$ ([W] Lemma 4.2).

*Proof.* The cycle determines $(m,p)$ with $b=mp$, injectively. Here $m<x/P$ and every prime of $m$ is $<p\le2P$, so there are at
most $\Psi(x/P,2P)$ values of $m$. Fix $m$. If $a$ has a divisor $d\in(D_1,D_2]$ then $p\equiv c_d(m)\pmod{d^2}$ ([W] Lemma 1.3), and
the class depends only on $(m,d)$. So $p$ lies in $\bigcup_{D_1<d\le D_2}\{n\in(P,2P]:n\equiv c_d(m)\bmod d^2\}$, of size
$\le\sum_{d>D_1}^{D_2}(P/d^2+1)\le P/D_1+D_2$ (using $\sum_{d>D_1}d^{-2}<1/D_1$). The bound is uniform in $m$, so it multiplies the number
of $m$. The second half is identical with $(k,r)$, $a=kr\le Xx$, $k<Xx/R$, $P^+(k)<r\le2R$, and Remark (iii) of [W] Lemma 1.3. $\square$

**Lemma 2 (asymmetric windows).** Let $K=\log(Xx)/\log2$, let $D_1,E_1\ge1$ be integers, and put
$$T_a=2XK\,D_1E_1,\quad T_b=2K\,D_1E_1,\quad D_2=T_aD_1=2XK\,D_1^2E_1,\quad E_2=T_bE_1=2K\,D_1E_1^2.$$
Every cycle in $\mathcal C(x)$ with $a>D_1$ has a divisor of $a$ in $(D_1,D_2]$ or a divisor of $b$ in $(E_1,E_2]$.

*Proof.* A squarefree $n\le Xx$ has $\omega(n)\le\log(Xx)/\log2=K$ (since $n\ge2^{\omega(n)}$). So $k_a=k_b=K$ are admissible in
[W] Proposition 3.1 for any thresholds; $X\ge\sigma(b)$; and $XK/T_a+K/T_b=\frac1{2D_1E_1}+\frac1{2D_1E_1}=\frac1{D_1E_1}$. $\square$

Note $2XK\le e^{o(S)}$ ($X\ll\log_3x$, $K\le2L$).

## 3. Proof of Theorem S: case analysis over dyadic pairs

Each cycle in $\mathcal C(x)$ has $p=P^+(b)\in(P,2P]$ and $r=P^+(a)\in(R,2R]$ for unique $P=2^i$, $R=2^j$ ($0\le i\le L/\log2$,
$0\le j\le\log(Xx)/\log2$). Put $\alpha=\log P/S$, $\beta=\log R/S$, and (for $\alpha,\beta>0$)
$$\gamma_a=\begin{cases}\max\bigl(0,\,c-\frac1{2\alpha}\bigr),&\alpha\le10\\ c,&\alpha>10\end{cases}\qquad
\gamma_b=\begin{cases}\max\bigl(0,\,c-\frac1{2\beta}\bigr),&\beta\le10\\ c,&\beta>10\end{cases}\qquad D_1=\lceil e^{\gamma_aS}\rceil,\ E_1=\lceil e^{\gamma_bS}\rceil.$$
(Above level 10 the cofactor is counted trivially, so the main term must carry the whole saving.) Always
$0\le\gamma_a,\gamma_b\le c$, so $D_1,E_1\le2e^{cS}$ and $D_2,E_2\le e^{3cS+o(S)}$.

**Case 1: $p\le z_0$ or $r\le z_0$.** If $p\le z_0$, $b\le x$ is $z_0$-smooth: at most $\Psi(x,z_0)$ cycles. If $r\le z_0$, $a\le Xx$ is
$z_0$-smooth and determines the cycle: at most $\Psi(Xx,z_0)$. Saving $c$ (Lemma 0).

In Cases 2–4, $p,r>z_0$, so $2P,2R>z_0$, i.e. $\alpha,\beta\ge\sqrt{2/3}-\log2/S$; and $a>p>z_0>2e^{cS}\ge D_1$ (as $\sqrt{2/3}>c$), so
Lemma 2 applies. By Lemma 2 each cycle of the pair is counted in **Count 1** (Lemma 1, first part, with $(P;D_1,D_2)$) or
**Count 2** (second part, with $(R;E_1,E_2)$). Each count is an upper bound for the cycles of the pair satisfying its divisor
condition (it ignores the other prime's range). Exponents below are savings; $D_1\le2e^{\gamma_aS}$ etc. cost $O(1)$, and
$1/D_1\le e^{-\gamma_aS}$.

**Case 2: $\alpha,\beta\le10$.** Count 1 $\le P\Psi(x/P,2P)\,(1/D_1+D_2/P)$; by Lemma 0 ($\alpha\in[\sqrt{2/3}-0.1,10]$):
- $1/D_1$ term: saving $\frac1{2\alpha}+\gamma_a\ge c$ (if $\gamma_a=0$ then $\frac1{2\alpha}\ge c-o(1)$).
- $D_2/P$ term: $D_2/P\le e^{(2\gamma_a+\gamma_b-\alpha)S+o(S)}$, saving $\frac1{2\alpha}+\alpha-2\gamma_a-\gamma_b$. If $\gamma_a=c-\frac1{2\alpha}$ this
  is $\alpha+\frac3{2\alpha}-2c-\gamma_b\ge\alpha+\frac3{2\alpha}-3c\ge\sqrt6-3c=c$ (AM–GM: $\alpha+\frac3{2\alpha}\ge2\sqrt{3/2}=\sqrt6=4c$). If
  $\gamma_a=0$ it is $\frac1{2\alpha}+\alpha-\gamma_b\ge\sqrt2-c>c$.

Count 2 is the mirror image ($X$ is $e^{o(S)}$): savings $\frac1{2\beta}+\gamma_b\ge c$ and $\beta+\frac3{2\beta}-2c-\gamma_a\ge c$.

**Case 3: $\alpha\le10<\beta$** ($a$ has a huge top prime). $\gamma_b=c$.
- Count 1 (smooth cofactor $m$): exactly as in Case 2 (that computation used only $\gamma_b\le c$): savings $\ge c$. Equality
  $\alpha+\frac3{2\alpha}=4c$ holds at $\alpha=\sqrt{3/2}$, where $D_1=P^{1/6}$, $E_1=P^{1/2}$, $D_2\approx P^{5/6}<P$.
- Count 2 (cofactor $k$ counted trivially, Lemma 1 second half, second bound): $\le Xx(1/E_1+E_2/R)$; savings $\gamma_b=c$ and
  $\beta-\gamma_a-2\gamma_b\ge10-3c>c$.

**Case 3′ (mirror): $\beta\le10<\alpha$** ($b$ has a huge top prime). $\gamma_a=c$.
- Count 1 (trivial in $m$): $\le x(1/D_1+D_2/P)$; savings $\gamma_a=c$ and $\alpha-2\gamma_a-\gamma_b\ge10-3c>c$.
- Count 2 (smooth cofactor $k$): $\le R\Psi(Xx/R,2R)(1/E_1+E_2/R)$, $E_2/R\le e^{(\gamma_a+2\gamma_b-\beta)S+o(S)}$; savings
  $\frac1{2\beta}+\gamma_b\ge c$ and $\frac1{2\beta}+\beta-\gamma_a-2\gamma_b=\beta+\frac3{2\beta}-3c\ge c$ (if $\gamma_b>0$; if $\gamma_b=0$ it is
  $\frac1{2\beta}+\beta-c>c$). Equality at $\beta=\sqrt{3/2}$.

**Case 4: $\alpha,\beta>10$.** $\gamma_a=\gamma_b=c$; both counts trivial in the cofactor: savings $c$ and $\ge10-3c>c$.

The $o(1)$'s are uniform: Lemma 0 is applied only with $\alpha$ or $\beta$ in $[\sqrt{2/3}-0.1,10]$ (for $x$ large), with
$\log(x/P),\log(Xx/R)=L+O(S)$ there; all other factors ($X$, $K$, the rounding up of $e^{\gamma S}$) are $e^{o(S)}$ uniformly.

**Union bound.** There are at most $(L/\log2+1)(\log(Xx)/\log2+1)\le3L^2=e^{o(S)}$ dyadic pairs, and each cycle belongs to exactly
one. Each pair's cycles are bounded by Case 1 (once, for all pairs with $p\le z_0$ or $r\le z_0$) or by Count 1 + Count 2 for that
pair. Hence
$$\#\mathcal C(x)\le\Psi(x,z_0)+\Psi(Xx,z_0)+3L^2\max_{\text{pairs}}(\text{Count 1}+\text{Count 2})\le x\,e^{-(c+o(1))S},$$
and $N(x)\le2\#\mathcal C(x)$ gives Theorem S. $\blacksquare$

## 4. The exponent problem for the gap-proposition windows

For a dyadic pair $(P,R)=(e^{\alpha S},e^{\beta S})$ consider the bound that takes the best of the trivial smooth counts
$P\Psi(x/P,2P)$, $R\Psi(Xx/R,2R)$ and, for integers $D_1=e^{\gamma_aS}$, $E_1=e^{\gamma_bS}$, the sum of the two bounds of Lemma 1
with the windows of Lemma 2. Taking logarithms ($\Psi$ at its true size, by the Canfield–Erdős–Pomerance asymptotic), its saving is
$$F(\alpha,\beta)=\max\Bigl(\frac1{2\alpha},\frac1{2\beta},\ \sup_{\gamma_a,\gamma_b\ge0}\min\bigl(s_\alpha+\gamma_a,\ s_\alpha+\alpha-2\gamma_a-\gamma_b,\ s_\beta+\gamma_b,\ s_\beta+\beta-\gamma_a-2\gamma_b\bigr)\Bigr),$$
$s_\alpha=1/(2\alpha)$ for bounded $\alpha$ and $s_\alpha\to0$ as $\alpha\to\infty$ (cofactor smoothness disappears when $P$ is a power
of $x$). For fixed $(\alpha,\beta)$ the inner problem is a linear program in $(\gamma_a,\gamma_b)$.

**Proposition 5.** $\inf_{\alpha,\beta}F(\alpha,\beta)=c=\sqrt{3/8}$, approached as $\alpha\to\infty$, $\beta\to\sqrt{3/2}$ (and
symmetrically). In particular no choice of windows per pair, and no choice of the cut $z_0$, gives a constant larger than
$\sqrt{3/8}$ from Lemmas 1–2.

*Proof.* Lower bound: §3 exhibits feasible $(\gamma_a,\gamma_b)$ with all four terms $\ge c$ whenever $\max(\frac1{2\alpha},\frac1{2\beta})<c$.
Upper bound: as $\alpha\to\infty$ the terms are $\gamma_a$ (and a term $\to\infty$), $\frac1{2\beta}+\gamma_b$,
$\frac1{2\beta}+\beta-\gamma_a-2\gamma_b$. For any $\gamma_b$, $\min(\frac1{2\beta}+\gamma_b,\frac1{2\beta}+\beta-\gamma_a-2\gamma_b)\le\frac1{2\beta}+\frac{\beta-\gamma_a}3$
(average with weights $\frac23,\frac13$), so the inner value is $\le\max_{\gamma_a}\min(\gamma_a,\frac1{2\beta}+\frac{\beta-\gamma_a}3)=\frac3{8\beta}+\frac\beta4$,
which at $\beta=\sqrt{3/2}$ equals $\frac{\sqrt6}{8}+\frac{\sqrt6}{8}=c$; and $\frac1{2\beta}=\frac1{\sqrt6}<c$ there. $\square$

*Remark.* This is optimal for arguments in which the divisor window comes from the gap proposition (Proposition 3.1 of the window
note); other window sources can do better. The binding pair has one huge top prime ($b=s\,p$ with $p$ a power of $x$, so the
cofactor gives no saving) and the other member's top prime at level $\sqrt{3/2}$. The cut $z_0$ only needs
$1/(2\sqrt{2/3})\ge c$; lowering it changes nothing, and dropping it also works (trivial counts at each scale replace Case 1).

The corresponding statement for Theorem S′ (Count 1 and Count 2 replaced by the $k$-variable counts of §5) has the same form, with
value $2/3$ in place of $\sqrt{3/8}$: with one member having a prime above $e^{4S}$ and the other having all primes $\le e^{S}$ with its
$k+1$ largest primes at level 1, the saving is at most $\max_\delta\min\bigl(\delta,\tfrac12+\tfrac{1-\delta}2\bigr)=\tfrac23$, because the window top
$D_1E_1^2$ must stay below the variable primes (each variable costs a factor $d/P_i$), a member with a huge prime supplies only the
main term $1/D_1$, and a smooth member only $\frac1{2\lambda}$, so $\theta=\frac13(\lambda+\frac1\lambda)\ge\frac23$ in the normalisation of §5.

## 5. Theorem S′ ($c=2/3$)

Additional inputs beyond §1: Lemmas 1, 3, 4 of [K] as listed there. The proof is at the same level of detail as §§2–3; its only
new point is that Lemma 3 of [K] is used with $Y=\lfloor P_k^{1/2}\rfloor$ (checked below) and with the $k$ largest primes.

**Parameters.** Fix $\theta\in(0.6,\frac23)$ (the aim is saving $\theta$, in units of $S$, for every such $\theta$). Put $\eta=(2-3\theta)/3>0$, $z=e^{S/(2\theta)}$, $Z=e^{4S}$, $\eta_1=\min(2\eta,\frac1{8\theta})$, and
fix an integer $k\ge3$ with $(k-1)\eta_1\ge\theta$. All statements are for $x\ge x_0(\theta)$. Discard cycles with $b\le\sqrt x$ (at most $\sqrt x$).

**Types.** A member $n$ is **L** if $P^+(n)>Z$; **M** if not L and $n$ has $\ge k$ prime factors in $(z,Z]$; **S** otherwise. For M
members let $q_1>\dots>q_k$ be the $k$ largest primes of $n$ (all in $(z,Z]$, because $P^+(n)\le Z$), $q_j\in(P_j,2P_j]$ dyadic, and
the level $\lambda=\log P_k/S\in[\frac1{2\theta}-0.1,4]$. The cofactor $m=n/(q_1\cdots q_k)$ has all primes $<q_k\le2P_k$. For L members
let $P$ be the dyadic size of $P^+(n)$.

**Lemma 5.1 (M-type count).** Let $(P_1,\dots,P_k)$ be as above with level $\lambda$, and $1\le D_1<D_2$ ($D_1$ an integer) with
$P_k\ge D_2e^{2\eta S}$, $D_2\le e^{8S}$. The number of cycles in $\mathcal C(x)$ whose $b$ is M with this profile and whose $a$ has a
divisor in $(D_1,D_2]$ is at most
$$\prod_jP_j\,\Psi\bigl(x/\textstyle\prod_jP_j,\,2P_k\bigr)\cdot e^{o(S)}\bigl(1/D_1+e^{-(k-1)\eta_1S}\bigr),$$
uniformly; the same with $a,b$ exchanged ($x\to Xx$, divisor of $b$, second congruence of [K] Lemma 1).

*Proof.* The map cycle $\mapsto(m;q_1,\dots,q_k)$ is injective; $m<x/\prod P_j$ and $P^+(m)\le2P_k$, so there are
$\le\Psi(x/\prod P_j,2P_k)$ values of $m$. For fixed $m$, a divisor $d\in(D_1,D_2]$ of $a$ is squarefree, coprime to $b$, and forces
$\sum\bar q_i\equiv C_d(m)\pmod{d^2}$ ([K] Lemma 1); the class depends only on $(m,d)$. So the number of $(q_i)$ is
$\le\sum_{D_1<d\le D_2}\max_CM_d(C;P_1,\dots,P_k)$ ([K] Lemma 3 counts tuples with $n_i\in(P_i,2P_i]$, boxes may coincide). Apply [K]
Lemma 3 with $q=d^2$, $Y=\lfloor P_k^{1/2}\rfloor$. For squarefree $d\le e^{8S}$, $\omega(d)\ll S/\log S$, so $\tau(d),\tau(d^2)=e^{o(S)}$
and $W_q(q)\le d\,e^{o(S)}$; and $YW_q(Y)\le P_k$ since $P_k\ge z/2$ (the hypothesis of [K] Lemma 3). Divided by $\prod P_j$: main
term $\le\zeta(2)(2\tau(d))^k/d^2$; error: each factor $i\ge3$ is $1/Y+W_q(q)/P_i\le2P_k^{-1/2}+D_2e^{o(S)}/P_k\le e^{-\eta_1S+o(S)}$ (as
$P_k\ge e^{S/(4\theta)}$ and $P_k\ge D_2e^{2\eta S}$), and $(P_1^{-1/2}+\frac1d)(P_2^{-1/2}+\frac1d)\le\frac2{P_k}+\frac2{d^2}$. Summing over $d$:
$\sum_{d>D_1}d^{-2}<1/D_1$, $\sum_{d\le D_2}2/P_k\le2e^{-2\eta S}$. Total $\le e^{o(S)}(1/D_1+e^{-(k-1)\eta_1S})$. $\square$

**Lemma 5.2 (S-type).** Cycles with $b$ of type S number $\le x\,e^{-(\theta+o(1))S}$; likewise for $a$ (with $Xx$).
*Proof.* [K] Lemma 4 with $y\in\{x,Xx\}$: for $w\in[y/Z^{k-1},y]$, $\log w=L+O(S)$, and Lemma 0 with $\alpha=\frac1{2\theta}$ gives
$\Psi(w,z)\le w\,e^{-(\theta+o(1))S}$; and $\exp(\sum_{z<q\le Z}1/q)=\exp(\log(8\theta)+o(1))=O(1)$ by Mertens. $\square$

**Classes and windows.** If $b$ or $a$ is S, use Lemma 5.2. Otherwise the class of the cycle is (type and profile of $b$, type and
profile of $a$), profile $=(P_1,\dots,P_k)$ for M, $P$ for L: at most $(3L)^{2k}=e^{o(S)}$ classes. For a member $n$ put
$w_n=\theta$ if $n$ is L, $w_n=\max(0,\theta-\frac1{2\lambda(n)})$ if M; $\delta=w_b$, $\varepsilon=w_a$ ($\le\theta$), and take Lemma 2's windows
with $D_1=\lceil e^{\delta S}\rceil$, $E_1=\lceil e^{\varepsilon S}\rceil$: $D_2\le e^{(2\delta+\varepsilon)S+o(S)}$, $E_2\le e^{(2\varepsilon+\delta)S+o(S)}$, both $\le e^{3S}$;
$a>\sqrt x>D_1$. Each cycle of the class is in Count 1 (divisor of $a$; variables from $b$) or Count 2.

**Count 1.** *$b$ L:* [W] Lemma 4.1 (cofactor trivial): $\le x/D_1+xD_2/P\le x e^{-\theta S}+xe^{(3\theta-4)S+o(S)}$: saving $\theta$.
*$b$ M (level $\lambda$):* the window condition of Lemma 5.1 is $\lambda-(2\delta+\varepsilon)\ge2\eta+o(1)$. If $\delta=\theta-\frac1{2\lambda}$:
$\lambda-2\delta-\varepsilon\ge\lambda+\frac1\lambda-3\theta\ge2-3\theta=3\eta$. If $\delta=0$ (so $\lambda\le\frac1{2\theta}$, and $\lambda\ge\frac1{2\theta}-o(1)$):
$\lambda-\varepsilon\ge\frac1{2\theta}-\theta-o(1)\ge3\eta$, because $\frac1{2\theta}+2\theta\ge2$. Lemma 5.1 and Lemma 0 ($\lambda\in[\frac1{2\theta}-0.1,4]$)
give $\le x\,e^{-(1/(2\lambda)+o(1))S}(e^{-\delta S}+e^{-(k-1)\eta_1S})$, saving $\ge\min(\frac1{2\lambda}+\delta,\ (k-1)\eta_1)\ge\theta-o(1)$.

**Count 2** is symmetric (Lemma 5.1 for $a$; [W] Lemma 4.2 for L; $X=e^{o(S)}$).

**Conclusion.** $\#\mathcal C(x)\le\sqrt x+O(x e^{-(\theta+o(1))S})+e^{o(S)}\cdot x e^{-(\theta-o(1))S}$, for every $\theta<\frac23$; a diagonal
choice gives Theorem S′. $\blacksquare$

**Uniformity of $\Psi$.** Lemma 0 is used for levels in $[\frac1{2\theta}-0.1,4]$ (M cofactors, $\log(x/\prod P_j)=L+O(kS)$) and at
$\alpha=\frac1{2\theta}$ (S type); never for L members (their cofactor is counted trivially).

**The binding class.** A member $b=s\,p$ with $p\approx x^{1-o(1)}$ and $s\le x^{o(1)}$ has no cofactor smoothness at any depth, and
splitting off its second-largest prime does not restore any: if $p=P^+(b)=x^{\tau}$, the cofactor $b/p$ has size $x^{1-\tau}$, so the saving
is only $(1-\tau)/(2\lambda_2)$ by Lemma 0 with $\log y=(1-\tau)L$. Such $b$ form a set of size $\asymp x\log(\text{bound on }s)/\log x$, so no
smoothness count can save on them; this is the asymmetric configuration (one huge prime, one smooth member) that determines the value in Proposition 5.

## 6. Comparison

The constants: [W] $1/(2\sqrt2)\approx0.354$; [K] $1/\sqrt6\approx0.408$; Theorem S $\sqrt{3/8}\approx0.612$; Theorem S′ $2/3$. The shape
$\sqrt{\log x\log_2x}$ is unchanged from [K]; only the constant moves. The shape is stronger than Pomerance's 2015 amicable bound
$x/\exp((\tfrac12+o(1))\sqrt{\log x\log_3x})$ (a different problem; not an improvement of his theorem). Pollack's 2026 amicable
bound (arXiv 2610.05661) is far stronger, and its method does not transfer to 2-cycles, because the logarithmic derivative n′/n is additive (Leibniz rule), not multiplicative like σ(n)/n. Nothing here beats the amicable state of the art.

Scripts: `../reviews/two-cycles-smooth-cofactors/` holds the exponent checks (`exponents.py`, `lp.py`, `game.py` and outputs).

## References
- [W] `WINDOW.md`; [K] `SUBEXP.md`.
- N. G. de Bruijn, On the number of positive integers ≤ x and free of prime factors > y, II, Indag. Math. 28 (1966) 239–247.
- E. R. Canfield, P. Erdős, C. Pomerance, On a problem of Oppenheim concerning "Factorisatio Numerorum", J. Number Theory 17 (1983) 1–28.
- A. Hildebrand, G. Tenenbaum, Integers without large prime factors, J. Théor. Nombres Bordeaux 5 (1993) 411–484.
- G. Tenenbaum, Introduction to analytic and probabilistic number theory, III.5 (Rankin's method).
