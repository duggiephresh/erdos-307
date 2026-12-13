# Barriers to constructions, and structure lemmas (claims C119–C130)

This note gives complete proofs of claims C119–C130. Section numbers match the evidence column of the claims table. Nothing here asserts that a solution of Erdős problem #307 exists, or that none exists. Several results are barriers: they show that a certain kind of argument or construction cannot work. Their hypotheses are part of their content.

---

## 0. Notation and standing facts

Throughout, $P$ and $Q$ are disjoint finite sets of primes, and
$$M=\prod_{p\in P}p,\qquad N=\prod_{q\in Q}q$$
(an empty product is $1$). For a squarefree positive integer $n$ the arithmetic derivative is $\delta(n)=\sum_{p\mid n} n/p$, with $\delta(1)=0$. Put
$$A=\delta(M)=M\sum_{p\in P}\frac1p,\qquad B=\delta(N)=N\sum_{q\in Q}\frac1q,\qquad s_P=\frac AM,\quad s_Q=\frac BN,\qquad D=MN-AB .$$
We call $D$ the gap. For a finite set $T$ of primes, $s(T)=\sum_{p\in T}1/p$ is its reciprocal sum, or mass.

A **solution** (of #307) is a pair $(P,Q)$ of nonempty, disjoint, finite sets of primes with $s_P\,s_Q=1$. When $P$ and $Q$ are nonempty, the **reduced ratio** $a/b$ means $s_Ps_Q=a/b$ with $a,b$ coprime positive integers. A prime is **fresh** for $(P,Q)$ if it lies in neither $P$ nor $Q$. Primes added at the same time are always taken to be distinct.

For a finite abelian group $G$ (written additively), $\mathsf D(G)$ denotes the **large Davenport constant**: the least $\ell$ such that every sequence of $\ell$ elements of $G$ has a nonempty subsequence with sum $0$. It exists, and $\mathsf D(G)\le|G|$: among the $|G|+1$ prefix sums $0,g_1,g_1+g_2,\dots$ two coincide. A sequence with no nonempty zero-sum subsequence is **zero-sum-free**. Every zero-sum-free sequence has length at most $\mathsf D(G)-1$. We write $\mathsf D(G)$ rather than $D$ to avoid a clash with the gap.

$\log$ is the natural logarithm, and $\pi(x)$ is the number of primes $\le x$.

**Fact 0.1.** If $p\in P$ then $A\equiv M/p\not\equiv0\pmod p$. Hence $\gcd(A,M)=1$, and likewise $\gcd(B,N)=1$. Also $\gcd(M,N)=1$.

*Proof.* Every term $M/p'$ with $p'\ne p$ is divisible by $p$, and $M/p$ is not, because $M$ is squarefree. $\square$

**Fact 0.2.** In lowest terms $s_P=A/M$. Hence $s_P$ determines $P$ (with $s_P=0$ exactly when $P=\varnothing$), and the pair $(s_P,s_Q)$ determines $(P,Q)$.

**Fact 0.3.** Let $P,Q$ be nonempty. Then $(P,Q)$ is a solution if and only if $A=N$ and $B=M$. Every solution has $|P|\ge2$ and $|Q|\ge2$.

*Proof.* If $AB=MN$, then each $p\in P$ divides $AB$ but not $A$ (Fact 0.1), so $p\mid B$. Hence $M\mid B$, and likewise $N\mid A$. Write $B=kM$ and $A=jN$. Then $jk=1$, so $A=N$ and $B=M$. The converse is clear. If $|Q|=1$ then $B=1$, so $M=1$ and $P=\varnothing$, a contradiction. The case $|P|=1$ is symmetric. $\square$

**Fact 0.4 (adding primes).** Let $R$ be a finite set of primes disjoint from $P$, and let $U=\prod R$. The enlarged side $P\cup R$ has product $M'=MU$ and derivative
$$A'=AU+M\,\delta(U),\qquad \delta(U)=U\sum_{r\in R}\frac1r .$$
For a single prime $z\notin P$ this reads $(M',A')=(Mz,\;Az+M)$, and then the gap of $(P\cup\{z\},Q)$ is $Dz-MB$.

*Proof.* $\delta$ satisfies the product rule $\delta(MU)=\delta(M)U+M\delta(U)$ for coprime squarefree $M,U$. For one prime, $(Mz)N-(Az+M)B=Dz-MB$. $\square$

**Fact 0.5.** If $2\in Q$, then $M$ is odd and $A\equiv|P|\pmod 2$, because each $M/p$ is odd.

---

## 1. Fixed covers collapse (C119)

**Theorem 1.1.** Let $P,Q$ be nonempty.

1. Suppose $N\mid A$ and $M\mid B$, and write $A=uN$, $B=vM$ with $u,v$ positive integers. If $R\mid A$ and $T\mid B$ for positive integers $R,T$, then
$$\frac{R}{\gcd(R,N)}\cdot\frac{T}{\gcd(T,M)}\ \Big|\ uv .$$
Here $uv=s_Ps_Q$. At ratio $1$ ($uv=1$) this gives $R\mid N$ and $T\mid M$.
2. Let the reduced ratio be $a/b$. Then $N\mid bA$ and $M\mid bB$. Write $bA=uN$, $bB=vM$; then $uv=ab$. Let $R,T$ be "covers": $N\mid R\mid bA$ and $M\mid T\mid bB$. Then $(R/N)(T/M)\mid ab$. If moreover the covers are drawn from the other side's primes, in the sense that $\gcd(R,M)=1$ and $\gcd(T,N)=1$, then the omitted part divides $a$:
$$\frac RN\cdot\frac TM\ \Big|\ a .$$
In particular, at every ratio $1/b$ we get $R=N$ and $T=M$: no prime can be omitted.

*Proof of 1.* Put $g=\gcd(R,N)$. From $R\mid uN$ we get $(R/g)\mid u\,(N/g)$, and $\gcd(R/g,N/g)=1$, so $R/g\mid u$. In the same way $T/\gcd(T,M)\mid v$. Multiplying, the product divides $uv$. Also $s_Ps_Q=(A/M)(B/N)=uv$. If $uv=1$ both quotients equal $1$, so $R\mid N$ and $T\mid M$. $\square$

*Proof of 2.* From $bAB=aMN$ and $\gcd(B,N)=1$ we get $N\mid bA$, and likewise $M\mid bB$. Then $uv\,MN=b^2AB=ab\,MN$, so $uv=ab$. If $N\mid R\mid uN$ then $R/N\mid u$, and similarly $T/M\mid v$, so $(R/N)(T/M)\mid ab$.

For the sharper statement, first note that $b\mid MN$ (from $bAB=aMN$ and $\gcd(a,b)=1$), so $b$ is squarefree. Write $b=b_Pb_Q$ with $b_P=\gcd(b,M)$ and $b_Q=\gcd(b,N)$. Let $\ell\in Q$. Then $v_\ell(N)=1$ and $v_\ell(M)=v_\ell(B)=0$, so $v_\ell(AB/MN)=v_\ell(A)-1$. Thus $\ell\mid b$ exactly when $\ell\nmid A$. So $N':=N/b_Q=\prod_{\ell\in Q,\ \ell\mid A}\ell$ divides $A$. Symmetrically $M':=M/b_P$ divides $B$. Then
$$u=\frac{bA}{N}=b_P\frac{A}{N'},\qquad v=b_Q\frac{B}{M'},\qquad \frac{A}{N'}\cdot\frac{B}{M'}=\frac{AB\,b}{MN}=a .$$
If $\gcd(R,M)=1$, then $R/N$ is coprime to $b_P\mid M$, and $R/N\mid u=b_P(A/N')$ gives $R/N\mid A/N'$. Likewise $\gcd(T,N)=1$ gives $T/M\mid B/M'$. Multiplying, $(R/N)(T/M)\mid a$. When $a=1$ both quotients are $1$. $\square$

**Remarks.**
- At ratio $1$ the hypothesis $N\mid A$, $M\mid B$ is automatic: by Fact 0.3, $A=N$ and $B=M$.
- Without the condition that covers come from the other side, $ab$ cannot be replaced by $a$. Take $Q=\{2\}$ and $P=\{3,5\}$. Then $A=8$, $M=15$, $N=2$, $B=1$, and the ratio is $4/15$. With $R=6$ (so $2\mid6\mid bA=120$) and $T=15$, the omitted part is $(R/N)(T/M)=3$. This divides $ab=60$ but not $a=4$. Here $R$ contains the prime $3\in P$.

---

## 2. Zero-sum certificates need a large group (C120)

**Setting.** Let $n\ge1$, and let $\ell_1,\dots,\ell_n$ be distinct primes (the candidates) with labels $g_1,\dots,g_n$ in a finite abelian group $G$. A **selection** is a nonempty $I\subseteq\{1,\dots,n\}$. It is **zero-sum** if $\sum_{i\in I}g_i=0$. A **split** of $I$ is an ordered partition $I=I_P\sqcup I_Q$, where one part may be empty (a one-sided split). Its product is
$$\Phi(I_P,I_Q)=s(\{\ell_i:i\in I_P\})\cdot s(\{\ell_i:i\in I_Q\}),$$
which is $0$ for a one-sided split. The split is a solution if $(\{\ell_i\}_{I_P},\{\ell_i\}_{I_Q})$ is a solution of #307.

**Theorem 2.1 (C120).** Suppose that for every zero-sum selection $I$, each split of $I$ (one-sided splits included) with product below $2$ is a solution. Then
$$\mathsf D(G)>n-\pi(n).$$

We prove this under a weaker hypothesis, which the hypothesis of Theorem 2.1 implies. A **split rule** assigns to each selection $I$ one split $(I_P,I_Q)$, possibly one-sided. Examples are sides fixed for each candidate in advance, or any rule applied after selection.

**Theorem 2.1′.** Suppose there is a split rule such that, for every zero-sum selection $I$ whose assigned split has product below $2$, the assigned split is a solution. Then $\mathsf D(G)>n-\pi(n)$.

Theorem 2.1 follows: under its hypothesis any split rule satisfies the hypothesis of 2.1′.

**Lemma 2.2 (mass of large candidates).** For $n\ge1$ let $S(n)$ be the sum of $1/p$ over the $n$ smallest primes $p>n$. Then $S(n)\le 8/15$ for every $n\ge1$, with equality only at $n=2$ (where the primes are $3$ and $5$). Consequently, any set of at most $n$ distinct primes, all larger than $n$, has mass at most $8/15$.

*Proof.* *Computation, $1\le n\le 10^6$.* $S(n)$ was computed for every $n\le10^6$ from a sieve of the primes up to $1.75\cdot10^7$, using prefix sums of reciprocals in double precision. The maximum is $S(2)=1/3+1/5=8/15$. The next largest values are $S(4)=0.51069\ldots$, $S(1)=1/2$, $S(6)=0.46562\ldots$ and $S(10)=0.46418\ldots$. For every $n\ge3$, $S(n)\le0.5107$. The margin, at least $0.022$, is far larger than any rounding error at this precision. For $n<40$ the values were also checked in exact rational arithmetic. For example $S(10^6)=0.18576\ldots$.

*Elementary bound, $n\ge29$.* For $n\ge5$, every prime $p>n$ is coprime to $6$. Let $m_1<m_2<\cdots$ be the integers greater than $n$ that are coprime to $6$. The $k$-th smallest prime above $n$ is at least $m_k$, so $S(n)\le\sum_{k=1}^n1/m_k$. Any six consecutive integers contain exactly two integers coprime to $6$. So the interval $(n,n+6j]$ contains exactly $2j$ of the $m_k$, which gives $m_{2j+1}>n+6j$ and $m_{2j+2}>n+6j$. With $J=\lfloor(n-1)/2\rfloor$,
$$S(n)<\sum_{j=0}^{J}\frac{2}{n+6j}\le\frac2n+2\int_0^J\frac{dt}{n+6t}=\frac2n+\frac13\log\Big(1+\frac{6J}n\Big)<\frac2n+\frac13\log4 .$$
Here the sum over $j\ge1$ is compared with the integral of the decreasing integrand, and $6J\le3(n-1)<3n$. For $n\ge29$ the right side is at most $2/29+0.46210<0.5311<8/15$. Together with the computation this covers every $n\ge1$.

For the last sentence: if $T$ is a set of at most $n$ distinct primes, all $>n$, list them in increasing order. The $k$-th is at least the $k$-th smallest prime above $n$, so $s(T)\le S(n)$. $\square$

*Proof of Theorem 2.1′.* Let $J=\{i:\ell_i>n\}$. At most $\pi(n)$ of the distinct primes $\ell_i$ are $\le n$, so $|J|\ge n-\pi(n)$. By Lemma 2.2 the candidates in $J$ have total mass at most $8/15$. Let $I\subseteq J$ be any selection, and let $(I_P,I_Q)$ be any split of it, with masses $x,y$. Then $x+y\le8/15$, so
$$\Phi=xy\le\frac{(x+y)^2}4\le\frac{16}{225}<1 .$$
So the split has product below $2$ and is not a solution, since its product is not $1$. Under the hypothesis, $I$ therefore cannot be zero-sum. The labels $(g_i)_{i\in J}$ thus form a zero-sum-free sequence of length $|J|$, and $\mathsf D(G)\ge|J|+1>n-\pi(n)$. $\square$

**Remark 2.3 (the hypothesis on one-sided splits is needed).** Suppose instead that each candidate's side is fixed in advance, and that only selections meeting both sides are required to be solutions when their product is below $2$. Then the conclusion is false. Take $G=\mathbb Z/2$ and $n=10$: any ten distinct primes, one on side $Q$ with label $1$, and nine on side $P$ with label $0$. Every selection meeting both sides contains the $Q$-candidate, so its label sum is $1\neq0$, and the hypothesis holds vacuously. Yet $\mathsf D(\mathbb Z/2)=2\le 6=10-\pi(10)$.

**Remark 2.4 (scope).** The theorem constrains only certificates that are sufficient on every selection under the product cap. A rule with an additional filter, such as a lower cutoff on the primes, an exact length, or a compulsory seed, is outside its hypothesis.

---

## 3. No parallelograms, and switch bounds (C121)

The **positive branch** of $xy=1$ is $\{(x,y):x>0,\ y>0,\ xy=1\}$.

**Lemma 3.1 (C121, no parallelogram).** Let $c>0$. If the four points $a,\ a+u,\ a+v,\ a+u+v\in\mathbb R^2$ all lie on $\{x>0,\ y>0,\ xy=c\}$, then $u=0$ or $v=0$. In particular no four distinct points $a,a+u,a+v,a+u+v$ lie on the positive branch of $xy=1$.

*Proof.* Let $\Psi(x,y)=xy$. For a quadratic form the mixed second difference is the associated bilinear form:
$$\Psi(a+u+v)-\Psi(a+u)-\Psi(a+v)+\Psi(a)=u_xv_y+u_yv_x .$$
The left side is $c-c-c+c=0$. Suppose $u\ne0$ and $v\ne0$. On the branch, $y=c/x$ is a strictly decreasing function of $x>0$. So the chord $u$ between the distinct branch points $a$ and $a+u$ has $u_x\ne0$, $u_y\neq0$, and $u_x,u_y$ of opposite signs. The same holds for $v$. Then $\operatorname{sign}(u_xv_y)=-\operatorname{sign}(u_x)\operatorname{sign}(v_x)=\operatorname{sign}(u_yv_x)$, so $u_xv_y+u_yv_x\ne0$, a contradiction. If $u,v\ne0$ the four points need not be distinct (for example $u=-v$), but the lemma excludes these configurations as well. $\square$

Positivity matters. On the full hyperbola, $(1,1)$, $(-2,-\tfrac12)$, $(2,\tfrac12)$, $(-1,-1)$ is a parallelogram ($a=(1,1)$, $u=(-3,-\tfrac32)$, $v=(1,-\tfrac12)$) with all four products equal to $1$.

**Definition.** For a finite abelian group $G$, $d_2(G)$ is the least $\ell$ such that every sequence of $\ell$ elements of $G$ contains two nonempty zero-sum subsequences with disjoint index sets.

**Lemma 3.2.** $d_2(G)\le2\,\mathsf D(G)$.

*Proof.* Split a sequence of length $2\mathsf D(G)$ into two halves of length $\mathsf D(G)$. Each half has a nonempty zero-sum subsequence, and the two have disjoint index sets. $\square$

The large constant is essential here. Under the "small" convention $d(G)=\mathsf D(G)-1$ (the maximal length of a zero-sum-free sequence), the inequality $d_2\le 2d$ is false. For $G=\mathbb Z/2$ we have $d_2=4$: the sequence $(1,1,1)$ has no two disjoint nonempty zero-sum subsequences, while every sequence of length $4$ has two. But $2d=2$.

**Switch model.** Fix a finite abelian group $G$ and a target $h\in G$. A construction with $m$ binary switches is a map $z\mapsto(P(z),Q(z))$ from $\{0,1\}^m$ to pairs of disjoint finite sets of primes. Each coordinate may add, remove or exchange primes on either side. It comes with a label $g(z)\in G$, and we assume:

- (affine labels) $g(z)=g_0+\sum_i z_ig_i$;
- (affine masses) $w(z):=(s_{P(z)},s_{Q(z)})=w_0+\sum_iz_iv_i$ with $v_i\in\mathbb R^2$;
- (distinctness) distinct $z$ give distinct pairs $(P(z),Q(z))$, so $w$ is injective by Fact 0.2;
- (cap) every vertex lies in the cap $\mathcal C=\{(x,y):x>0,\ y>0,\ xy<2\}$;
- (sufficiency) every vertex $z$ with $g(z)=h$ (a "hit") is a solution;
- (witness) at least one vertex is a hit. Without a hit the construction certifies nothing.

**Theorem 3.3 (C121(i)).** Under these assumptions $m<d_2(G)\le2\,\mathsf D(G)$.

*Proof.* Let $z^*$ be a hit, and let $\varepsilon_i=1$ if $z^*_i=0$ and $\varepsilon_i=-1$ if $z^*_i=1$. For $I\subseteq\{1,\dots,m\}$ let $z^*\oplus I$ be $z^*$ with the coordinates in $I$ flipped. Then
$$g(z^*\oplus I)=h+\sum_{i\in I}\varepsilon_ig_i,\qquad w(z^*\oplus I)=w(z^*)+\sum_{i\in I}\varepsilon_iv_i .$$
Suppose $m\ge d_2(G)$. The sequence $(\varepsilon_ig_i)_{i\le m}$ then has two nonempty zero-sum subsequences with disjoint index sets $I,J$. The four vertices $z^*$, $z^*\oplus I$, $z^*\oplus J$, $z^*\oplus(I\cup J)$ are hits in the cap, hence solutions, so their $w$-values lie on the positive branch of $xy=1$. These values are $a,\ a+u,\ a+v,\ a+u+v$ with $a=w(z^*)$, $u=\sum_I\varepsilon_iv_i$ and $v=\sum_J\varepsilon_iv_i$. By injectivity $u\ne0$ and $v\ne0$, which contradicts Lemma 3.1. The second inequality is Lemma 3.2. $\square$

**Theorem 3.4 (C121(ii), counting).** Let $w:\{0,1\}^n\to[0,\infty)^2$ be injective and affine, $w(z)=w_0+\sum z_iv_i$. Then the number $E$ of $z$ with $w(z)$ on $xy=1$ satisfies, with $k=\lfloor n/3\rfloor$,
$$E\le 2^{\,n-k}+2^{(n+k)/2}\le(1+2^{2/3})\,2^{2n/3}=2^{2n/3+O(1)} .$$

*Proof.* A point of $[0,\infty)^2$ on $xy=1$ lies on the positive branch. Split the coordinates into a block of $k$ "row" bits and a block of $n-k$ "column" bits. Then $w(r,c)=w_0+f(r)+f'(c)$ with $R=2^k$ rows and $C=2^{n-k}$ columns. Call a cell $(r,c)$ successful if $w(r,c)$ is on the branch. Take rows $r_1\ne r_2$ and columns $c_1\ne c_2$. The four cells form $a,a+u,a+v,a+u+v$ with $u=f(r_2)-f(r_1)\neq0$ and $v=f'(c_2)-f'(c_1)\neq0$ (by injectivity). So by Lemma 3.1 they are not all successful. Hence each pair of rows is contained in the successful set of at most one column. If column $j$ has $b_j$ successful cells, then $\sum_j\binom{b_j}2\le\binom R2$, so $\sum_jb_j^2\le E+R^2$. By Cauchy–Schwarz, $E^2=(\sum_jb_j)^2\le C\sum_jb_j^2\le C(E+R^2)$, so
$$E\le\tfrac12\big(C+\sqrt{C^2+4CR^2}\big)\le C+R\sqrt C .$$
Finally, $C=2^{n-k}\le2^{(2n+2)/3}$ and $R\sqrt C=2^{(n+k)/2}\le2^{2n/3}$. $\square$

The proof needs no closure of a legal family under flips and no cap. It uses only the affine form at the successful vertices.

**Remark 3.5 (staying in the cap; asymptotic only).** Theorem 3.3 assumes that every switch combination stays in the cap. Two facts show when this holds.

*Finite test.* At a solution with sums $(x,y)$, put $W=x+y\ge2$; then $\min(x,y)=1/\max(x,y)\ge1/W$. Let $r_i=\max(|v_{i,x}|,|v_{i,y}|)$. If a set of switches has $\sum r_i\le r:=1/(2W)$, then every combination of them changes each sum by at most $r$. Both sums stay $\ge1/(2W)>0$, and the product is at most
$$(x+r)(y+r)=1+Wr+r^2\le1+\tfrac12+\tfrac1{16}<2 .$$

*Asymptotic retention.* Suppose the switches use disjoint batches of at most $\beta$ primes each, and the whole construction uses at most $n^{K}$ distinct primes, for fixed $\beta,K$. For $t\ge3$ put $\sigma=1+1/\log t$. Since $p^{-1/\log t}\ge e^{-1}$ for $p\le t$,
$$\sum_{p\le t}\frac1p\le e\sum_{p\le t}p^{-\sigma}\le e\log\zeta(\sigma)\le e\log\Big(1+\frac1{\sigma-1}\Big)=e\log(1+\log t).$$
The middle step uses $-\log(1-p^{-\sigma})\ge p^{-\sigma}$ and the Euler product. The last step uses $\zeta(\sigma)\le1+\int_1^\infty x^{-\sigma}dx$. Pool primes above $n^K$ contribute less than $1$. So the pool's total mass $\Lambda$ satisfies $\Lambda\le e\log(1+K\log n)+1=O(\log\log n)$, and $W\le\Lambda$. Discard every switch that touches a prime $\le T:=2\beta\Lambda n$. Batches are disjoint, so at most $\pi(T)=O(T/\log T)=O(n\log\log n/\log n)$ switches are discarded (Chebyshev's bound). Each remaining switch has $r_i\le\beta/T$, so the remaining switches have $\sum r_i\le\beta n/T=1/(2\Lambda)\le1/(2W)$. By the finite test, $n-o(n)$ switches can be kept inside the cap, and Theorem 3.3 then gives $\mathsf D(G)\ge(\tfrac12-o(1))n$. This statement is **asymptotic only**: the $o(n)$ decays like $\log\log n/\log n$, so it says nothing at computationally relevant sizes. There, use the finite test with the actual costs $r_i$.

---

## 4. Payments, terminal batches, quotient completion (C122, C123)

In this section $P$ and $Q$ are nonempty.

**Proposition 4.1 (C122).**

**(a)** The congruence $N\mid Ax+M$ has an integer solution $x$ if and only if $\gcd(A,N)=1$. In that case the solutions are exactly $x\equiv-M A^{-1}\pmod N$. This class is a unit class mod $N$, so by Dirichlet's theorem it contains infinitely many primes, and in particular a fresh prime $x$. For such $x$, $Ax+M$ is the derivative of $P\cup\{x\}$ (Fact 0.4).

*Proof.* Let $g=\gcd(A,N)$. If $g>1$ and $g\mid Ax+M$ then $g\mid M$, which contradicts $\gcd(M,N)=1$. If $g=1$, the linear congruence $Ax\equiv-M$ has the unique solution class $-MA^{-1}$, which is a unit because $\gcd(M,N)=1$. Dirichlet's theorem gives infinitely many primes in this class. Only finitely many lie in $P$, and none lies in $Q$, because each prime of $Q$ divides $N$ and the class is a unit. $\square$

**(b)** Suppose $\gcd(A,N)>1$. This happens, for example, once $N\mid A$: if a fresh prime $y$ is then added to $Q$, the old modulus $N$ still divides the derivative $A$. Then no single fresh prime $z$ added to $P$ pays all of the modulus. Indeed, for a prime $q\mid\gcd(A,N)$,
$$Az+M\equiv M\not\equiv0\pmod q ,$$
so $N\nmid Az+M$, and a fortiori $Ny\nmid Az+M$. (This is the "only if" half of (a).)

**(c)** Let $R$ be a finite set of fresh primes and $U=\prod R$. Then $P\cup R$ has derivative $A'=AU+M\delta(U)$, and
$$N\mid A'\iff\sum_{r\in R}r^{-1}\equiv-A\,M^{-1}\pmod N .$$

*Proof.* The formula is Fact 0.4. Since $R\cap Q=\varnothing$, both $M$ and $U$ are units mod $N$. Dividing $AU+M\delta(U)\equiv0$ by $MU$ gives $AM^{-1}+\delta(U)U^{-1}\equiv0$, and $\delta(U)/U=\sum_{r\in R}1/r$. $\square$

Batches of two or three primes in chosen classes always meet such a condition modulo a squarefree modulus coprime to the batch:

**Lemma 4.2.** Let $K$ be squarefree, $t$ a residue mod $K$, and $\mathcal E$ a finite set of primes. If $K$ is odd, then for each $k\in\{2,3\}$ there are $k$ distinct primes $r_1,\dots,r_k\notin\mathcal E$, all coprime to $K$, with $\sum r_i^{-1}\equiv t\pmod K$. If $K$ is even, the same holds for the $k\in\{2,3\}$ with $k\equiv t\pmod2$. In that case no batch of the other parity works, so the batch size is fixed mod $2$.

*Proof.* Let $\ell\mid K$ be prime. If $\ell$ is odd, every residue $t$ is a sum of two nonzero residues: pick $c_1\notin\{0,t\}$ (possible since $\ell\ge3$) and set $c_2=t-c_1$. It is also a sum of three: pick any $c_3\ne0$ and write $t-c_3$ as a sum of two. If $\ell=2$, every unit is $1$, so a sum of $k$ inverses of odd primes is $k\bmod2$. This must equal $t\bmod 2$, and when it does we take $c_i=1$. Combine the local choices by the Chinese remainder theorem into unit classes $\rho_i\bmod K$ with $\rho_i^{-1}\equiv c_i\pmod\ell$ for every $\ell\mid K$. By Dirichlet's theorem choose distinct primes $r_i\equiv\rho_i\pmod K$ outside $\mathcal E$. $\square$

Applied with $K=N$, $t=-AM^{-1}$ and $\mathcal E=P\cup Q$: when $2\in Q$, Fact 0.5 gives $t\equiv|P|\pmod2$, so the batch size must be $\equiv|P|\pmod 2$, i.e. $|P\cup R|$ must be even. Meeting $N\mid A'$ is only a necessary condition for a solution, which needs $A'=N$ exactly.

**(d) Terminal batches.** Suppose $(P\cup R,Q)$ is a solution, where $R$ is a nonempty set of fresh primes added last. Then
$$\prod R=B/M,\quad \prod R\ \text{is squarefree and coprime to }MN,\quad A\prod R+M\,\delta\Big(\prod R\Big)=N,$$
and every prime of $R$ is below $N/A$. In particular no terminal batch contains a prime $\equiv1\pmod N$.

*Proof.* Let $U=\prod R$. By Fact 0.3 applied to $(P\cup R,Q)$, $MU=B$ and $AU+M\delta(U)=N$. $U$ is squarefree because $R$ consists of distinct primes, and coprime to $MN$ because $R$ is fresh. Since $R\ne\varnothing$, $M\delta(U)>0$, so $AU<N$. Since $P\neq\varnothing$, $A\ge1$. Every $r\in R$ satisfies $r\le U<N/A\le N$. A prime $\equiv1\pmod N$ is at least $N+1$. $\square$

**(e)** For every integer $x$, with $y=x^2-x+1$, we have $x+y\mid xy-1$. Indeed $x+y=x^2+1\ge1$, and
$$xy-1=x^3-x^2+x-1=(x-1)(x^2+1)=(x-1)(x+y).$$

**Theorem 4.3 (C123, quotient completion).** Let $y$ be a fresh prime with $M\mid By+N$, and put $C=(By+N)/M$. Suppose $C$ is squarefree and coprime to $MNy$. Let $P'=P\cup\operatorname{primes}(C)$ and $Q'=Q\cup\{y\}$, with data $M',A',N',B'$. Then:

1. $P'\cap Q'=\varnothing$ and $B'=M'$;
2. $(P',Q')$ is a solution $\iff AC+M\delta(C)=Ny\iff DC-BM\delta(C)=N^2$;
3. every solution $(P',Q')$ arises in this way from every choice of a nonempty proper subset $P\subset P'$ and every $y\in Q'$, with $Q=Q'\setminus\{y\}$.

*Proof.* 1. The primes of $C$ are coprime to $MNy$, so they are not in $P$ and not in $Q'$. Since $y$ is fresh, $y\notin P$. So $P'\cap Q'=\varnothing$. Because $C$ is squarefree and coprime to $M$, $M'=MC$. By Fact 0.4 applied on the $Q$ side, $B'=By+N=MC=M'$.

2. Since $B'=M'$, the equation $A'B'=M'N'$ is equivalent to $A'=N'$. By Fact 0.4, $A'=AC+M\delta(C)$, and $N'=Ny$. For the second equivalence, use $By=MC-N$:
$$B\big(AC+M\delta(C)-Ny\big)=ABC+BM\delta(C)-N(MC-N)=-\big(DC-BM\delta(C)-N^2\big).$$
Since $B>0$, the two conditions are equivalent.

3. Let $(P',Q')$ be a solution. By Fact 0.3, $|P'|,|Q'|\ge2$, so a nonempty proper $P\subset P'$ exists, and $Q=Q'\setminus\{y\}$ is nonempty for any $y\in Q'$. The prime $y$ is fresh for $(P,Q)$. Put $C_0=\prod(P'\setminus P)$. Then $M'=MC_0$, and $B'=By+N$. By Fact 0.3, $B'=M'$, so $M\mid By+N$ and $C=(By+N)/M=C_0$. This $C$ is squarefree and coprime to $MNy$ by disjointness, and $\operatorname{primes}(C)=P'\setminus P$. So $(P',Q')$ is the pair built in the statement. $\square$

---

## 5. Structure lemmas (C124–C128)

**Proposition 5.1 (C124, antichain).** If $(P_1,Q_1)$ and $(P_2,Q_2)$ are solutions with $P_1\subseteq P_2$ and $Q_1\subseteq Q_2$, they are equal. So no rule that only adds primes maps a solution to another solution.

*Proof.* Reciprocal sums are sums of positive terms, so $s_{P_2}\ge s_{P_1}>0$, with equality only if $P_1=P_2$, and likewise for $Q$. Hence $s_{P_2}s_{Q_2}\ge s_{P_1}s_{Q_1}$, with equality only if both inclusions are equalities. Both products equal $1$. (The argument works for any common value of the product.) $\square$

**Proposition 5.2 (C125).** $\gcd(D,MN)=\gcd(B,M)\cdot\gcd(A,N)$.

*Proof.* $MN$ is squarefree, so $\gcd(D,MN)$ is the product of the primes of $MN$ that divide $D$. For $p\in P$, $D\equiv-AB\pmod p$ and $p\nmid A$ (Fact 0.1), so $p\mid D\iff p\mid B$. For $q\in Q$, likewise $q\mid D\iff q\mid A$. Since $M,N$ are squarefree, $\gcd(B,M)=\prod_{p\in P,\,p\mid B}p$ and $\gcd(A,N)=\prod_{q\in Q,\,q\mid A}q$. $\square$

This identity was also checked on $20{,}000$ random disjoint pairs $(P,Q)$, with no failure.

**Theorem 5.3 (C126, the 1+1 close).** Let $P,Q$ be nonempty, and let $x,y$ be distinct fresh primes. Write $M'=Mx$, $A'=Ax+M$, $N'=Ny$, $B'=By+N$.

1. **(Ratio 1.)** $(P\cup\{x\},Q\cup\{y\})$ is a solution if and only if
$$Dx-MB=N^2\quad\text{and}\quad Dy-NA=M^2 .$$
2. **(Reduced ratio $a/b$.)** Put $D_r=aMN-bAB$. If $s_{P\cup\{x\}}s_{Q\cup\{y\}}=a/b$, then
$$(D_r\,x-bMB)(D_r\,y-bAN)=ab\,(MN)^2 .$$
Conversely, when $D_r\neq0$, this equation implies $s_{P\cup\{x\}}s_{Q\cup\{y\}}=a/b$. (If $D_r=0$, the equation holds for all $x,y$, while no completion at ratio $a/b$ exists, since adding primes strictly increases the product.)
3. **(Veto.)** Let $p$ be a prime dividing $\gcd(D,MN)$ with $p\nmid b$. Then no 1+1 completion has reduced ratio $a/b$, whatever $v_p(D)$ is. At ratio $1$, therefore, a 1+1 completion needs $\gcd(D,MN)=1$.

*Proof.* We use two polynomial identities, verified by expansion:
$$(D_rx-bMB)(D_ry-bAN)-ab(MN)^2=-D_r\big[\,b(Ax+M)(By+N)-aMNxy\,\big],\tag{5.1}$$
$$Dx-MB=N\,(Mx-By)-B\,(Ax+M-Ny).\tag{5.2}$$
Identity (5.1) with $a=b=1$ (so $D_r=D$) is the ratio-1 case.

2. The completion has ratio $a/b$ exactly when $b(Ax+M)(By+N)=aMNxy$, so (5.1) gives both directions, the converse when $D_r\ne0$. If $D_r=0$, then $s_Ps_Q=a/b$ already, and adding primes strictly increases the product.

1. If the completion is a solution, Fact 0.3 gives $Ax+M=Ny$ and $By+N=Mx$. Then (5.2) gives $Dx-MB=N\cdot N$, and the symmetric identity gives $Dy-NA=M^2$. Conversely, suppose both equations hold. Then $D\ne0$, since otherwise $-MB=N^2<0$. Their product is $(MN)^2$, so by (5.1) with $a=b=1$ the solution equation holds.

3. By Proposition 5.2, either $p\in P$ with $p\mid B$, or $p\in Q$ with $p\mid A$. Suppose a completion has reduced ratio $a/b$, so $bA'B'=aM'N'$. In the first case $p\mid M'$, so $p\mid bA'B'$, and $p\nmid b$. But $A'=Ax+M\equiv Ax\not\equiv0\pmod p$ (Fact 0.1, and $x\ne p$), and $B'=By+N\equiv N\not\equiv0\pmod p$. This is a contradiction. In the second case $p\mid N'$, so $p\mid A'B'$. But $B'\equiv By\not\equiv0$ and $A'\equiv M\not\equiv0\pmod p$, again a contradiction. At ratio $1$ we have $b=1$, so every prime of $\gcd(D,MN)$ is excluded. $\square$

**Remark 5.4 (why the common factor $G$ matters).** Put $G=\gcd(N^2+MB,\ M^2+NA)$. By direct expansion, $A(MB+N^2)-N(NA+M^2)=-MD$, so $G\mid MD$. Moreover $\gcd(G,M)\mid\gcd(N^2,M)=1$, so $G\mid D$. By Theorem 5.3(1), a ratio-1 completion by one prime on each side requires $D\mid MB+N^2$ and $D\mid NA+M^2$, i.e. $D\mid G$, and hence $G=D$. Section 6 constructs states where $G$ is large.

**Proposition 5.5 (C127, three added primes).** Add fresh primes $x,y,w$ to $P$, one after another, with $Q$ fixed. Let $U=MB$, computed with the original $M$, and let
$$e=(Dx-U)y-Ux .$$
Then the gaps after one, two and three additions are
$$D_1=Dx-U,\qquad D_2=D_1y-Ux=e,\qquad D'=D_3=e\,w-Uxy .$$
These are polynomial identities. When $D$, $Dx-U$ and $e$ are nonzero, put
$$\alpha=x-\frac UD,\qquad \beta=y-\frac{Ux}{Dx-U},\qquad\gamma=w-\frac{Uxy}{e}.$$
Then $\alpha\beta=e/D$ and $D'=D\,\alpha\beta\gamma$.

*Proof.* By Fact 0.4, adding a prime $z$ to a side with product $M_{\text{cur}}$ sends the gap $D_{\text{cur}}$ to $D_{\text{cur}}z-M_{\text{cur}}B$. The current products are $M$, $Mx$, $Mxy$, giving $D_1=Dx-U$, $D_2=D_1y-Ux$ and $D_3=D_2w-Uxy$. Then $D\alpha=D_1$, $D_1\beta=D_2=e$ and $e\gamma=D_3$, so $D\alpha\beta=e$ and $D\alpha\beta\gamma=D'$. The identities were also checked symbolically. $\square$

**Proposition 5.6 (C128, irreducibility).** For $r\ge2$ and any field $k$, the polynomial
$$e_{r-1}(p_1,\dots,p_r)=\sum_{i=1}^r\prod_{j\ne i}p_j$$
is irreducible in $k[p_1,\dots,p_r]$. Note that $e_{r-1}(p_1,\dots,p_r)=\delta(p_1\cdots p_r)$. So no polynomial identity in independent prime variables factors $\delta(M)$.

*Proof.* Write $F=p_1\,e_{r-2}(p_2,\dots,p_r)+p_2\cdots p_r$, which has degree $1$ in $p_1$. Suppose $F=GH$ with $G,H$ nonconstant. The degrees in $p_1$ add to $1$, so one factor, say $H$, does not involve $p_1$. Writing $G=G_1p_1+G_0$, we get $HG_1=e_{r-2}(p_2,\dots,p_r)$ and $HG_0=p_2\cdots p_r$. Since $k[p_2,\dots,p_r]$ is a unique factorization domain, the second equation forces $H=c\prod_{j\in S}p_j$ with $c\in k^\times$ and $S\ne\varnothing$, because $H$ is nonconstant. Take $j\in S$. Then $p_j\mid e_{r-2}(p_2,\dots,p_r)$. But this polynomial contains, with coefficient $1$, the monomial $\prod_{i\ne1,j}p_i$, which does not involve $p_j$. (For $r=2$, $e_0=1$.) So $p_j$ does not divide it, a contradiction. $\square$

---

## 6. The common-factor construction (C129)

Throughout this section $q$ is a prime with $q\ge11$ and $q\nmid MNB$. We read "$q$ does not divide the core" in this sense. We append three distinct primes $p_1,p_2,p_3\notin P\cup Q\cup\{q\}$ to $P$, keep $Q$, and write
$$P'=P\cup\{p_1,p_2,p_3\},\quad P_3=p_1p_2p_3,\quad V=p_1p_2+p_1p_3+p_2p_3,\quad M'=MP_3,\quad A'=AP_3+MV,$$
$$D'=M'N-A'B,\qquad G'=\gcd\big(N^2+M'B,\ M'^2+NA'\big).$$
Let $a\equiv p_1^{-1}$, $b\equiv p_2^{-1}$, $c\equiv p_3^{-1}\pmod q$. (In this section $a,b,c$ are residues, not a ratio.) Put
$$S\equiv N/B-A/M,\qquad C\equiv-MB/N^2\pmod q .$$
Note that $C\not\equiv0$.

### 6.1 The residue conditions

**Proposition 6.1.** $q\mid N^2+M'B$ and $q\mid M'^2+NA'$ if and only if
$$a+b+c\equiv S\quad\text{and}\quad abc\equiv C\pmod q .$$
In that case $q\mid G'$, and in general $G'\mid D'$.

*Proof.* Mod $q$ we have $M'\equiv M/(abc)$ and $A'/M'=A/M+a+b+c$. Since $q\nmid M'$, the first divisibility is equivalent to $M'\equiv-N^2/B$, i.e. $abc\equiv-MB/N^2=C$. Given that, the second divisibility, $M'^2+NA'=M'(M'+N\,A'/M')\equiv0$, is equivalent to $A'/M'\equiv-M'/N\equiv N/B$, i.e. $a+b+c\equiv N/B-A/M=S$. For the last claim, expansion gives the identity
$$A'\,(M'B+N^2)-N\,(A'N+M'^2)=-M'D',$$
so $G'\mid M'D'$, and $\gcd(G',M')\mid\gcd(N^2,M')=1$. $\square$

### 6.2 Counting the valid triples

**Proposition 6.2.** Let $T$ be the number of ordered $(a,b,c)\in(\mathbb F_q^\times)^3$ with $a+b+c=S$ and $abc=C$, and let $f(x)=(Sx-1)^2-4Cx^3$. Then
$$T=\#\{(x,y)\in\mathbb F_q^2:\ y^2=f(x)\}-2 .$$
The discriminant of $f$ is $-16C(27C-S^3)$. If $27C\not\equiv S^3$, then $|T-(q-2)|\le2\sqrt q$, so $T\ge q-2-2\sqrt q>0$. If $27C\equiv S^3$ (the singular case), then $T\in\{q-1,\,q-3\}$.

*Proof.* The map $(a,b,c)\mapsto(x,y)=(1/a,\,(b-c)/a)$ is a bijection from the triples onto the affine points of $y^2=f(x)$ with $x\neq0$. Indeed, for fixed $a\ne0$, $b$ and $c$ are the roots of $t^2-(S-a)t+C/a$, whose discriminant is $(b-c)^2=(S-a)^2-4C/a$. Multiplying by $x^2=a^{-2}$ gives $y^2=(Sx-1)^2-4Cx^3$. Conversely, from $(x,y)$ with $x\ne0$ put $a=1/x$ and $b,c=(S-a\pm ya)/2$ (here $q$ is odd). Then $bc=\big((S-a)^2-y^2a^2\big)/4=C/a\ne0$, so $b,c\ne0$. The points with $x=0$ are $(0,\pm1)$, since $f(0)=1$, which gives the $-2$.

The discriminant was computed symbolically. Since $C\ne0$, $f$ has degree $3$. A triple root $r$ is impossible for $q\ge5$. Comparing $f=-4C(x-r)^3$ coefficientwise gives $S=6Cr^2$ and $S^2=12Cr$, hence $3Cr^3=1$, and also $4Cr^3=1$, so $Cr^3=0$, a contradiction.

*Smooth case.* $f$ is a squarefree cubic, so $y^2=f(x)$ is an elliptic curve with one point at infinity. Hasse's theorem gives $|\#\{\text{affine points}\}-q|\le2\sqrt q$. For $q\ge11$, $q-2-2\sqrt q>0$.

*Singular case.* $f=-4C(x-r)^2(x-r')$ with $r\ne r'$ and $r\neq0$. For $x\ne r$ the number of $y$ is $1+\chi(-4C(x-r'))$, where $\chi$ is the quadratic character. The point $x=r$ contributes one point. Since $\sum_{x\in\mathbb F_q}\chi(-4C(x-r'))=0$, the affine count is $q-\chi(-4C(r-r'))\in\{q-1,q+1\}$, so $T\in\{q-3,q-1\}$. $\square$

The formula and both cases were also checked by exhaustive count for all primes $11\le q\le43$ on random and forced-singular $(S,C)$.

### 6.3 Cited inputs

The construction uses the following standard results. They are quoted in their usual forms and were not rechecked against the original papers for this note.

- **Dirichlet's theorem** on primes in arithmetic progressions.
- **The prime number theorem in arithmetic progressions** for a fixed modulus (de la Vallée Poussin). It is used only modulo $4$.
- **The Siegel–Walfisz theorem** (A. Walfisz, 1936, building on Siegel's theorem). For each $A_0>0$ there is $c=c(A_0)>0$ such that $\pi(x;k,\ell)=\operatorname{li}(x)/\varphi(k)+O_{A_0}\big(x\,e^{-c\sqrt{\log x}}\big)$ uniformly for $k\le(\log x)^{A_0}$ and $\gcd(\ell,k)=1$. The implied constant is **ineffective**. The source of this construction cites it through lecture notes (T. Tao), so the citation is secondhand.
- **The arithmetic large sieve** (Montgomery; in the form of Montgomery and Vaughan, "The large sieve", *Mathematika* 20 (1973)). For complex $a_n$ supported on $K$ consecutive integers,
$$\sum_{k\le Y}\ \sum_{\substack{h\bmod k\\ \gcd(h,k)=1}}\Big|\sum_n a_n e(nh/k)\Big|^2\le(K-1+Y^2)\sum_n|a_n|^2 ,\qquad e(t)=e^{2\pi i t}.$$
The source sketches a proof of the weaker form needed here through Gallagher's lemma.
- **Hasse's theorem** on the number of points of an elliptic curve over $\mathbb F_q$. The source cites it through lecture notes (A. Sutherland), so the citation is secondhand.
- **Deterministic polynomial-time primality testing** (Agrawal, Kayal and Saxena, "PRIMES is in P", *Annals of Mathematics* 160 (2004)).
- **Chebyshev's bound** $\pi(T)=O(T/\log T)$ (used only in Remark 3.5).

### 6.4 The matched-box theorem

**Hypotheses.**
- (H1) $P,Q$ are nonempty and disjoint, $D>0$, and $\gcd(M,B)=1$. Put $z=MB/D$.
- (H2) $X$ is an integer with $X\ge X_0$, all primes of $P\cup Q$ are below $X$, $X\ge6z$, $MN\le X^{16}$, and $N\le\log X$.
- (H3) If $N$ is even, then $|P|$ is even.

Here $X_0$ is an absolute constant. It is **ineffective**, because it comes from the Siegel–Walfisz theorem. Put $R=X/(\log X)^8$.

**Theorem 6.3.** Under (H1)–(H3) there is a randomized algorithm, with expected running time polynomial in $\log X$ (bit operations), that outputs distinct primes $p_1,p_2,p_3\in[X,2X)$ and a prime $q\in[R,2R]$ such that, for $P'=P\cup\{p_1,p_2,p_3\}$:

1. $q\mid G'=\gcd(N^2+M'B,\ M'^2+NA')$;
2. $DX^3/2\le D'<8DX^3$;
3. $\gcd(D',M'N)=1$;
4. $G'\ge q\ge D'^{1/20}$.

**Algorithm.**

*Step A (classes mod $N$; done once).* For each prime $\ell\mid N$ choose nonzero residues $u_1,u_2,u_3\bmod\ell$ with $AM^{-1}+u_1+u_2+u_3\not\equiv0\pmod\ell$. For odd $\ell$ take $u_1=u_2=1$ and $u_3\notin\{0,-(AM^{-1}+2)\}$, which is possible since $\ell\ge3$. For $\ell=2$ all $u_i=1$. This works because $M$ is odd and $A\equiv|P|\pmod 2$ (Fact 0.5), so $AM^{-1}+3\equiv|P|+1\equiv1$ by (H3). By the Chinese remainder theorem let $\kappa_i\bmod N$ be the unit class with $\kappa_i^{-1}\equiv u_i\pmod\ell$ for every $\ell\mid N$.

*Step B (modulus).* Draw integers uniformly from $\{n\in[R,2R]:n\equiv3\pmod4\}$ until one is a prime $q$ with $q\nmid MNB$. Then $q$ is uniform on the set $\mathcal Q$ of such primes.

*Step C (triple).* Compute $S,C\bmod q$. Repeat: draw $a\in\mathbb F_q^\times$ uniformly and put $\Delta=(S-a)^2-4Ca^{-1}$. Compute $\eta=\Delta^{(q+1)/4}$. If $\eta^2=\Delta$ (which, since $q\equiv3\pmod4$, happens exactly when $\Delta$ is a square), set $\{b,c\}=\{(S-a\pm\eta)/2\}$ in a uniformly random order and stop. Otherwise repeat. Put $r_1=a^{-1}$, $r_2=b^{-1}$, $r_3=c^{-1}\bmod q$.

*Step D (lifts).* For $i=1,2,3$ let $\theta_i$ be the class mod $qN$ that is $\equiv\kappa_i\pmod N$ and $\equiv r_i\pmod q$. Up to $\lceil(\log X)^4\rceil$ times, draw a uniform integer $p\in[X,2X)$ in class $\theta_i$. Accept it if it is prime and differs from the $p_j$ already chosen. If some coordinate exhausts its trials, restart from Step B.

**Deterministic part of the proof.** Suppose the algorithm returns. The $p_i$ are distinct primes in $[X,2X)$, so they are not in $P\cup Q$ (H2) and differ from $q<2R<X$. They also do not divide $B$, because $B\le|Q|N\le N^2\le(\log X)^2<X$. Their inverse residues mod $q$ are $(a,b,c)$, which satisfy both conditions of Proposition 6.1, so (1) holds.

For (2): $D'=M'N-A'B=DP_3-MBV=DP_3\big(1-z\sum_i1/p_i\big)$. Since $p_i\ge X\ge6z$, $0<z\sum1/p_i\le1/2$, and $X^3\le P_3<8X^3$.

For (3): by Proposition 5.2 applied to $(P',Q)$, $\gcd(D',M'N)=\gcd(B,M')\gcd(A',N)$. First, $\gcd(B,M')=1$, because $\gcd(B,M)=1$ and no $p_i$ divides $B$. Second, for $\ell\mid N$, $A'\equiv M'\big(AM^{-1}+\sum_ip_i^{-1}\big)\equiv M'\big(AM^{-1}+\sum_iu_i\big)\not\equiv0\pmod\ell$, by Step A and $p_i\equiv\kappa_i$.

For (4): $D\le MN\le X^{16}$, so $D'<8X^{19}$, while $q\ge R=X/(\log X)^8$. Then $q^{20}\ge D'$ once $X\ge8(\log X)^{160}$, which we include in $X\ge X_0$. Also $G'\ge q$ by (1).

**Probabilistic part.** All constants below are absolute, and "for large $X$" is absorbed into $X\ge X_0$.

*Eligible moduli.* By the prime number theorem modulo $4$, $[R,2R]$ contains $\sim R/(2\log R)$ primes $\equiv3\pmod4$. Since $MNB\le X^{17}$, at most $17\log X/\log R+1\le20$ primes $\ge R$ divide $MNB$. So $|\mathcal Q|\ge R/(3\log R)$. Step B uses an expected $O(\log X)$ draws.

*Step C.* $q\ge R$ is large, so $T\ge q-2-2\sqrt q\ge q/2$ (Proposition 6.2). Each $a$ for which $\Delta$ is a square (or $0$) yields at most two triples, so an attempt succeeds with probability $p_s\ge T/(2(q-1))\ge1/4$. A fixed triple $t$ is output with probability at most $(q-1)^{-1}/p_s\le2/T$. Fixing one coordinate of a triple leaves at most two ordered completions, since the other two are the roots of a quadratic. So for each $i$ and each residue $\rho$,
$$\Pr[r_i=\rho\mid q]\le\frac4T\le\frac8q\le\frac8R. \tag{6.1}$$

*Primes in the classes mod $N$.* Let $\mathcal L_i$ be the set of primes in $[X,2X)$ with $p\equiv\kappa_i\pmod N$, and let $L_i=|\mathcal L_i|$. By the Siegel–Walfisz theorem with $k=N\le\log X$,
$$L_i=\frac{\operatorname{li}(2X)-\operatorname{li}(X)}{\varphi(N)}+O\big(Xe^{-c\sqrt{\log X}}\big)\ge\frac{X}{\log X\cdot\log 2X}-o\Big(\frac X{\log^2X}\Big)\ge\frac{X}{2\log^2X}\tag{6.2}$$
for $X\ge X_0$ (ineffective).

*Equidistribution mod $q$ on average (large sieve).* For a prime $q$ and residue $\rho$, let $L_i(q,\rho)=\#\{p\in\mathcal L_i:p\equiv\rho\pmod q\}$, and let $F_i(t)=\sum_{p\in\mathcal L_i}e(pt)$. By orthogonality on $\mathbb Z/q$ (Parseval),
$$\sum_{\rho\bmod q}\Big(L_i(q,\rho)-\frac{L_i}q\Big)^2=\frac1q\sum_{h=1}^{q-1}\big|F_i(h/q)\big|^2 .$$
Apply the large sieve with $Y=2R$ and $K=X$ (the interval $[X,2X)$ has $X$ integers), keeping only the prime moduli $q\in\mathcal Q$. Since $q\ge R$,
$$\sum_{q\in\mathcal Q}\sum_{\rho\bmod q}\Big(L_i(q,\rho)-\frac{L_i}q\Big)^2\le\frac{(X+4R^2)\,L_i}{R}. \tag{6.3}$$
Call $(q,\rho)$ **bad for $i$** if $L_i(q,\rho)<L_i/(2q)$. Each bad pair contributes more than $(L_i/2q)^2\ge L_i^2/(16R^2)$ to (6.3), so there are at most $16R(X+4R^2)/L_i$ bad pairs. By (6.1) and the uniformity of $q$ on $\mathcal Q$,
$$\Pr[(q,r_i)\text{ bad}]\le\frac{16R(X+4R^2)}{L_i}\cdot\frac{3\log R}{R}\cdot\frac8R=\frac{384\,(X+4R^2)\log R}{R\,L_i}\le\frac{1920\,R\log R}{L_i}\le\frac{3840}{(\log X)^5}.$$
Here we used $X\le R^2$ for large $X$ and (6.2). A union bound over $i=1,2,3$ needs no independence between coordinates.

*Lifting.* If $(q,r_i)$ is good, class $\theta_i$ contains at least $L_i/(2q)\ge X/(8R\log^2X)=(\log X)^6/8$ primes of $[X,2X)$, among at most $X/(qN)+1\le(\log X)^8+1$ integers of the interval. Each draw therefore gives an acceptable prime (prime, and different from at most two earlier choices) with probability at least $1/(16\log^2X)$ for large $X$. The chance that $\lceil(\log X)^4\rceil$ draws all fail is at most $\exp(-(\log X)^2/16)$.

So a round (Steps B–D) returns with probability at least $1-3\cdot3840(\log X)^{-5}-3e^{-(\log X)^2/16}\ge\frac12$, and the expected number of rounds is at most $2$.

*Cost.* All integers involved have $O(\log X)$ bits ($M\le X^{16}$, and $N,B$ are smaller). Step A is done once. In Step B each draw needs one primality test and one divisibility test. Step C needs an expected $O(1)$ attempts, each one modular exponentiation. Step D needs at most $3\lceil(\log X)^4\rceil$ primality tests on integers below $2X$. With a polynomial-time primality test, each round costs polynomial in $\log X$, and so does the expected total. $\square$

### 6.5 A growing family

**Theorem 6.4 (C129, family).** For every $n\ge3$ there is a pair $(P'_n,Q_n)$ with the following properties.
- $|P'_n|\ge n+3$ and $|Q_n|\ge n$.
- $1-1/n<s_{Q_n}<1$ and $1-1/n<s_{P'_n}s_{Q_n}<1$. In particular $s_{P'_n}s_{Q_n}\to1$ from below and $s_{P'_n}+s_{Q_n}\to2$.
- With $M,N,A,B,D$ the data of $(P'_n,Q_n)$: $\gcd(D,MN)=1$ and
$$G=\gcd(N^2+MB,\ M^2+NA)\ \ge\ D^{1/20}.$$

The pair is found by a randomized procedure with expected running time polynomial in $\log X_n$, where $X_n$ is a power of $2$ with $\log X_n\ge N_n=\prod Q_n$. Since $N_n$ is at least the product of the $n$ smallest odd primes, $\log X_n\ge e^{(1+o(1))n\log n}$, which is super-exponential in the number of primes. The threshold $X_0$ inside the construction is ineffective (Siegel–Walfisz).

*Proof.* *The side $Q$.* Run through the odd primes in increasing order. Add a prime $q$ to $Q$ if the sum stays strictly below $1$ after adding $1/q$; otherwise skip it. Stop once the sum $t$ exceeds $1-1/n$ and $|Q|\ge n$. The sum is increasing and bounded by $1$, so it has a limit $t^*\le1$. If $t^*<1$, every prime $p>1/(1-t^*)$ would be added (adding it keeps the sum below $t^*+1/p<1$), and then the sum would diverge. So $t^*=1$, and since the sum always stays below $1$, infinitely many primes are added. Both stopping conditions are therefore eventually met. $N$ is odd.

*The side $P$.* With $Q$ and hence $B$ fixed, run through the primes not in $Q$ and not dividing $B$, in increasing order. Add a prime if the sum stays strictly below $1/t$. Stop once the sum $s$ exceeds $(1-1/n)/t$ and $|P|\ge n$. Only finitely many primes are excluded, so the same argument applies. Now $st\in(1-1/n,1)$, so $D>0$, and $\gcd(M,B)=1$ by construction. Since $N$ is odd, (H3) is vacuous.

*The box.* Choose $X$ to be a power of $2$ large enough for (H2), with $X\ge X_0$, $\log X\ge N$, and $\log X$ at least the number of bit operations already used to build $(P,Q)$. All conditions in (H2) are lower bounds on $X$. Theorem 6.3 gives $P'=P\cup\{p_1,p_2,p_3\}$ with $\gcd(D',M'N)=1$ and $G'\ge D'^{1/20}$. Since $D'>0$, $s_{P'}s_Q<1$, and $s_{P'}s_Q>s_Ps_Q>1-1/n$. Combined with $s_Q\in(1-1/n,1)$, this gives $s_{P'}\to1$ and $s_{P'}+s_Q\to2$. The total expected cost is polynomial in $\log X$. Finally, $N\ge3\cdot5\cdots$ (the $n$ smallest odd primes) $=e^{(1+o(1))n\log n}$. $\square$

### 6.6 An exact example (illustrates the mechanism only)

The following example satisfies the residue conditions of Proposition 6.1. It lies **outside** the range of Theorem 6.3: $N$ has $48$ digits, far above $\log X\approx55$, and $q\approx2^{66}$ is not in $[R,2R]$, where $R=X/(\log X)^8\approx8.9\cdot10^9$. So it illustrates the congruence mechanism, not the theorem.

*Core (59 primes).* The union is the set of primes $\le277$ other than $211,263,271$, together with $283,313,317$.
- $Q$ (25 primes): 2, 5, 17, 19, 43, 47, 59, 67, 79, 101, 103, 107, 109, 139, 149, 151, 163, 167, 173, 199, 229, 239, 257, 283, 317.
- $P$ (34 primes): 3, 7, 11, 13, 23, 29, 31, 37, 41, 53, 61, 71, 73, 83, 89, 97, 113, 127, 131, 137, 157, 179, 181, 191, 193, 197, 223, 227, 233, 241, 251, 269, 277, 313.

For this core, $\gcd(M,B)=1$, $\gcd(A,N)=190$, $D>0$ has $91$ digits, and $\gcd(D,MN)=190$.

*Box and modulus.* $X=6\lceil MB/D\rceil=739085911928595964870530$ (80 bits). The modulus is $q=62652862215789926719$ (66 bits, $q\equiv3\pmod4$, $q\nmid MNB$).

*Appended primes* (in $[X,2X)$, 80 bits each):
$$p_1=869152280472241355875097,\quad p_2=1165691968268445218581153,\quad p_3=976914719114638159418923 .$$

*Verified exactly in integer arithmetic.*
- $p_1^{-1}+p_2^{-1}+p_3^{-1}\equiv S$ and $(p_1p_2p_3)^{-1}\equiv C\pmod q$.
- $G'=\gcd(N^2+M'B,\ M'^2+NA')=q$ exactly.
- $D'=DP_3-MBV>0$ ($162$ digits), with $DX^3/2\le D'\le8DX^3$.
- $\gcd(D',M'N)=1$. The enlarged state has a common factor $G'=q$ and a gap coprime to $M'N$, although the core had $\gcd(D,MN)=190$.
- $\log q/\log D'=0.12227\ldots>1/20$.

The four primes $q,p_1,p_2,p_3$ were proved prime by PARI/GP's `isprime` and also pass a BPSW probable-prime test.

---

## 7. No local obstruction; spurious limits (C130)

**Profinite setting.** $\widehat{\mathbb Z}=\varprojlim\mathbb Z/L\mathbb Z\cong\prod_\ell\mathbb Z_\ell$. A sequence $\xi_k\in\mathbb Z^4\subset\widehat{\mathbb Z}^4$ has $\omega\in\widehat{\mathbb Z}^4$ as a **cluster point** if for every $L\ge1$ there are infinitely many $k$ with $\xi_k\equiv\omega\pmod L$. Since $\widehat{\mathbb Z}^4$ is compact and metrizable, these are exactly the limits of convergent subsequences.

**Local sets.** Let $U,V$ be disjoint sets of primes. For a prime $\ell$ define $\mathcal S_\ell\subseteq\mathbb Z_\ell^4$, with coordinates $(m,n,\alpha,\beta)$, as follows.
- If $\ell\in U$: $v_\ell(m)=1$, $v_\ell(n)=0$, and $m/\ell\equiv\alpha\equiv n\pmod\ell$; $\beta$ is arbitrary.
- If $\ell\in V$: $v_\ell(n)=1$, $v_\ell(m)=0$, and $n/\ell\equiv\beta\equiv m\pmod\ell$; $\alpha$ is arbitrary.
- Otherwise: $m,n\in\mathbb Z_\ell^\times$, and $\alpha,\beta$ are arbitrary.

Each $\mathcal S_\ell$ is closed (indeed open and closed) in $\mathbb Z_\ell^4$: $\{v_\ell(m)=1\}=\ell\mathbb Z_\ell\setminus\ell^2\mathbb Z_\ell$, and the remaining conditions are congruences mod $\ell$. At $\ell=2$ the congruence conditions are automatic, since all the quantities involved are odd. A solution $(P,Q)$ has $(M,N,A,B)$ of the form $(m,n,n,m)$ (Fact 0.3), and lies in $\prod_\ell\mathcal S_\ell$ for $U=P$, $V=Q$, because $A\equiv M/p\pmod p$ for $p\in P$.

**Theorem 7.1 (C130).** Let $a,b>0$, and let $P_0,Q_0$ be disjoint finite sets of primes with $s_{P_0}<a$ and $s_{Q_0}<b$. Then there are finite sets
$$P_0\subsetneq P_1\subsetneq P_2\subsetneq\cdots,\qquad Q_0\subsetneq Q_1\subsetneq\cdots,\qquad P_k\cap Q_k=\varnothing,$$
with unions $U=\bigcup P_k$ and $V=\bigcup Q_k$. Each step adjoins a finite block of primes, and the chain is read at the **stage ends** $k=1,2,\dots$. Writing $(M_k,N_k,A_k,B_k)$ for the data of $(P_k,Q_k)$, the chain satisfies:

1. $s_{P_k}\uparrow a$ and $s_{Q_k}\uparrow b$, strictly from below;
2. for every $k\ge1$: $A_k\equiv N_k\pmod p$ for every $p\in P_k$ except $x_k=\max P_k$, and $B_k\equiv M_k\pmod q$ for every $q\in Q_k$ except $y_k=\max Q_k$;
3. the cluster set of $(M_k,N_k,A_k,B_k)_{k\ge1}$ in $\widehat{\mathbb Z}^4$ is exactly $\prod_\ell\mathcal S_\ell$ for these $U,V$.

The sets $U$ and $V$ are produced by the construction; they are not prescribed. Call $(m,n)\in\widehat{\mathbb Z}^2$ **allowed** if, at every $\ell\in U$, $v_\ell(m)=1$, $v_\ell(n)=0$ and $m/\ell\equiv n\pmod\ell$; at every $\ell\in V$ the same holds with $m$ and $n$ exchanged; and at all other $\ell$, $m$ and $n$ are units. Then for every allowed $(m,n)$ the point $(m,n,n,m)$ is a cluster point. If $ab=1$, the real data satisfy $s_{P_k}s_{Q_k}\to1$ (from below) along the whole chain.

Read prime by prime instead of at stage ends, the "exactly" in item 3 would be false. Adjoining a single prime $p\not\equiv1\pmod\ell$ to the left side of a state with $\ell\in U$ and $A\equiv N\pmod\ell$ gives $pA+M\equiv pA\not\equiv N\pmod\ell$. The intermediate states of the construction do this infinitely often, and so produce cluster points outside $\mathcal S_\ell$.

**Notation for one side.** For a finite set $W$ of primes write $\Pi_W=\prod W$ and $\Delta_W=\delta(\Pi_W)$.

**Lemma 7.2 (interpolation).** Let $L\ge1$, and let $W$ be a finite set of primes with $\Pi=\Pi_W$ and $\Delta=\Delta_W$.
1. If $W'$ is a finite set of primes, disjoint from $W$ and coprime to $L$, with $\prod W'\equiv u$ and $\sum_{r\in W'}r^{-1}\equiv h\pmod L$, then
$$\big(\Pi_{W\cup W'},\Delta_{W\cup W'}\big)\equiv\big(\Pi u,\ u(\Delta+\Pi h)\big)\pmod L .$$
2. For every unit $u$ and every $h\bmod L$, and every bound $Y$ and finite exclusion set, such a $W'$ exists consisting of primes $>Y$ outside the exclusion set. One can take one prime $\equiv u$ together with $j$ primes $\equiv1\pmod L$, where $0\le j<L$ and $j\equiv h-u^{-1}\pmod L$.
3. Let $\ell^e\,\|\,L$ with $e\ge1$. As $(u,h)$ ranges over units and residues mod $\ell^e$, the pair $(\Pi u,\ u(\Delta+\Pi h))\bmod\ell^e$ ranges over exactly the following set:
   - if $\ell\nmid\Pi$: all $(\zeta,\omega)$ with $\zeta$ a unit;
   - if $\ell\mid\Pi$ and $e=1$: all $(0,\omega)$ with $\omega$ a unit;
   - if $\ell\mid\Pi$ and $e\ge2$: all $(\zeta,\omega)$ with $\zeta=\ell\zeta_1$, $\zeta_1$ a unit mod $\ell^{e-1}$, and $\omega\equiv\zeta_1\pmod\ell$.
   
   Since $(u,h)\bmod L$ corresponds to the family of pairs $(u,h)\bmod\ell^e$ by the Chinese remainder theorem, the image mod $L$ is the product of these local images.

*Proof.* 1. By the product rule, $\Delta_{W\cup W'}=\Delta\,\Pi_{W'}+\Pi\,\delta(\Pi_{W'})$, and $\delta(\Pi_{W'})=\Pi_{W'}\sum_{W'}1/r$. 2. The product of the primes is $\equiv u$, and the sum of their inverses is $\equiv u^{-1}+j\equiv h$. Dirichlet's theorem supplies the primes. 3. If $\ell\nmid\Pi$, then $\Pi u$ runs over all units, and for fixed $u$, $u(\Delta+\Pi h)$ runs over all residues as $h$ varies. If $\ell\mid\Pi$, write $\Pi=\ell\pi_1$ with $\ell\nmid\pi_1$. Every term of $\Delta$ other than $\Pi/\ell=\pi_1$ is divisible by $\ell$, so $\Delta\equiv\pi_1\pmod\ell$. Hence $\zeta=\ell\pi_1u$ and $\omega\equiv u\Delta\equiv u\pi_1\equiv\zeta_1\pmod\ell$, so the image lies in the stated set. Conversely, given such $(\zeta,\omega)$: for $e\ge2$, choose $u$ with $\pi_1u\equiv\zeta_1\pmod{\ell^{e-1}}$; for $e=1$, choose $u\equiv\omega\Delta^{-1}\pmod\ell$. In both cases $u\Delta\equiv\omega\pmod\ell$. It remains to solve $\Pi h\equiv\omega u^{-1}-\Delta\pmod{\ell^e}$. The right side is divisible by $\ell$, and $\Pi=\ell\pi_1$, so this amounts to $\pi_1h\equiv(\omega u^{-1}-\Delta)/\ell\pmod{\ell^{e-1}}$, which is solvable. $\square$

The local images were also checked by exhaustive enumeration over composite moduli up to $360$, with the true product and derivative of small prime sets.

**Compatibility.** Let $L\ge1$, and suppose the current state $(P,Q)$ is such that no prime dividing $L$ will ever be added later. A target $\tau=(m',n',\alpha',\beta')\bmod L$ is **compatible** if, at each $\ell^e\,\|\,L$, it is the reduction of a point of $\mathcal S_\ell$ computed with $U$ replaced by $P$ and $V$ by $Q$. Explicitly:
- for $\ell\in P$: $\ell\mid m'$, $\ell\nmid n'$, and $\alpha'\equiv n'\pmod\ell$; if $e\ge2$, also $m'=\ell\mu$ with $\mu$ a unit and $\mu\equiv\alpha'\pmod\ell$;
- for $\ell\in Q$: the same with the sides exchanged;
- for other $\ell$: $m',n'$ are units.

Compatible targets exist. For instance, at $\ell\in P$ take $(m',n',\alpha',\beta')\equiv(\ell,1,1,0)$; at $\ell\in Q$ take $(1,\ell,0,1)$; at other $\ell$ take $(1,1,0,0)$; then combine by the Chinese remainder theorem.

**Construction.** Enumerate all pairs $(j,\tau)$ with $j\ge1$ and $\tau\in(\mathbb Z/j!)^4$ as a sequence $(j_k,\tau_k)_{k\ge1}$ in which every pair occurs infinitely often. For example, if $\varpi_1,\varpi_2,\dots$ lists all the pairs, use $\varpi_1;\ \varpi_1,\varpi_2;\ \varpi_1,\varpi_2,\varpi_3;\dots$. Stage $k$ uses $L=j_k!$, target $\tau=\tau_k$ and tolerance $\varepsilon=1/k$. Start from $(P_0,Q_0)$. A prime is **frozen** once it divides the modulus of some processed stage. Every prime adjoined below is chosen larger than all primes used so far and all moduli processed so far. In particular it does not divide $L$ and is not frozen.

Stage $k$ starts from $(P,Q)=(P_{k-1},Q_{k-1})$.

*Step 0 (freeze).* Freeze the primes dividing $L$. From now on, membership of these primes in $P$, $Q$ or neither is final.

*Step 1 (target).* If $\tau$ is not compatible, replace it by a compatible target.

*Step 2 (mass).* If $s_P\le a-\varepsilon/2$, adjoin to $P$, one at a time, primes exceeding $4/\varepsilon$ until $s_P>a-\varepsilon/2$. Each step adds less than $\varepsilon/4$, and the process ends because $\sum1/p$ diverges. Afterwards $a-\varepsilon/2<s_P<a$. Do the same for $Q$ and $b$. Let $\sigma>0$ be the smaller of $a-s_P$ and $b-s_Q$. Every prime adjoined in Steps 3 and 4 is taken larger than $4(L+2)/\sigma$. At most $L+1$ primes per side are adjoined in Step 3 and one in Step 4, so these steps add less than $\sigma/2$ to each mass.

*Step 3 (interpolation).* By Lemma 7.2, adjoin a finite set of primes to $P$ so that its data become $(\Pi_L,\Delta_L)\equiv(m',\ \alpha'-m')\pmod L$. Likewise adjoin primes to $Q$ so that $(\Pi_R,\Delta_R)\equiv(n',\ \beta'-n')\pmod L$. These targets lie in the local images of Lemma 7.2(3). At $\ell\in P$, $\ell\mid L$: $\ell\mid m'$, and for $e\ge2$, $m'/\ell=\mu\equiv\alpha'\equiv\alpha'-m'\pmod\ell$; for $e=1$, $\alpha'-m'\equiv\alpha'\equiv n'$ is a unit. At $\ell\notin P$: $m'$ is a unit and the second entry is unrestricted. The right side is symmetric.

*Step 4 (last primes).* Let $K=L\cdot\prod\{p:\ p\mid\Pi_L\Pi_R,\ p\nmid L\}$. Choose a prime $x$ in the unit class mod $K$ determined by
$$x\equiv1\pmod L,\qquad x\equiv\Pi_R\Delta_L^{-1}\pmod p\ \ (p\mid\Pi_L,\ p\nmid L),\qquad x\equiv\Delta_R\Pi_L^{-1}\pmod q\ \ (q\mid\Pi_R,\ q\nmid L),$$
and a prime $y\ne x$ with $y\equiv1\pmod K$, both very large (Dirichlet's theorem). These classes are units. For $p\mid\Pi_L$ we have $\Delta_L\equiv\Pi_L/p\not\equiv0$ and $\Pi_R\not\equiv0\pmod p$; the case $q\mid\Pi_R$ is symmetric. Set $P_k=P\cup(\text{Step 2, 3 primes})\cup\{x\}$ and $Q_k$ likewise with $y$.

*Proof of Theorem 7.1.*

*Disjointness and growth.* All adjoined primes are distinct and larger than all earlier ones, so $P_k\cap Q_k=\varnothing$. Both sides strictly grow, by at least $x$ and $y$, and $x_k=\max P_k$, $y_k=\max Q_k$ tend to infinity.

*Item 1.* After stage $k$, $a-\varepsilon<a-\varepsilon/2<s_{P_k}<a-\sigma/2<a$ with $\varepsilon=1/k$, and similarly for $Q$. So $s_{P_k}\uparrow a$ and $s_{Q_k}\uparrow b$. If $ab=1$, then $s_{P_k}s_{Q_k}\to1$ from below.

*Values mod $L$.* The final data are $M_k=\Pi_Lx$, $A_k=\Delta_Lx+\Pi_L$, $N_k=\Pi_Ry$ and $B_k=\Delta_Ry+\Pi_R$. Since $x\equiv y\equiv1\pmod L$,
$$(M_k,N_k,A_k,B_k)\equiv(m',\ n',\ \alpha'-m'+m',\ \beta'-n'+n')=\tau\pmod L .\tag{7.1}$$

*Item 2.* Let $p\in P_k$, $p\ne x$; then $p\mid\Pi_L$. If $p\nmid L$: $A_k\equiv\Delta_Lx$ and $N_k\equiv\Pi_Ry\equiv\Pi_R\pmod p$ (as $y\equiv1\bmod p$), and $x\equiv\Pi_R\Delta_L^{-1}$, so $A_k\equiv N_k\pmod p$. If $p\mid L$: then $p$ was in $P$ at the freeze, because primes adjoined in this stage exceed $L$. By (7.1) and compatibility, $A_k\equiv\alpha'\equiv n'\equiv N_k\pmod p$. The right side is symmetric, using $x\equiv\Delta_R\Pi_L^{-1}\pmod q$.

*Item 3, cluster set inside the product.* Fix $\ell$ and let $\widehat{\mathcal S}_\ell=\{\omega\in\widehat{\mathbb Z}^4:\omega_\ell\in\mathcal S_\ell\}$, a closed set. If $\ell\in U$, then for all large $k$: $\ell\in P_k$, $\ell\notin Q_k$, and $\ell\ne x_k$. So $v_\ell(M_k)=1$, $v_\ell(N_k)=0$, $A_k\equiv M_k/\ell\pmod\ell$ (Fact 0.1), and $A_k\equiv N_k\pmod\ell$ (item 2). That is, $\xi_k=(M_k,N_k,A_k,B_k)\in\widehat{\mathcal S}_\ell$. The case $\ell\in V$ is symmetric. If $\ell\notin U\cup V$, then $\ell$ never divides $M_kN_k$, and again $\xi_k\in\widehat{\mathcal S}_\ell$. Since $\widehat{\mathcal S}_\ell$ is closed, every cluster point lies in it, and hence in $\bigcap_\ell\widehat{\mathcal S}_\ell=\prod_\ell\mathcal S_\ell$.

*Item 3, product inside the cluster set.* Let $\omega\in\prod_\ell\mathcal S_\ell$, and let $j\ge1$. The pair $(j,\ \omega\bmod j!)$ is processed at infinitely many stages $k$. At such a stage the primes $\ell\mid j!$ are frozen in Step 0. Primes are never removed, and no frozen prime is added later, so $\ell\in P$ at that moment iff $\ell\in U$, and $\ell\in Q$ iff $\ell\in V$. Since $\omega_\ell\in\mathcal S_\ell$, the target $\omega\bmod j!$ is compatible and is not replaced. By (7.1), $\xi_k\equiv\omega\pmod{j!}$. So for every $j$ there are infinitely many $k$ with $\xi_k\equiv\omega\pmod{j!}$. Every $L$ divides some $j!$, so $\omega$ is a cluster point.

*Allowed limits.* If $(m,n)$ is allowed, then $(m,n,n,m)\in\prod_\ell\mathcal S_\ell$. On $U$: $m/\ell\equiv n=\alpha$, and $\beta=m$ is unrestricted. On $V$: symmetric. Elsewhere: $m,n$ are units. So $(m,n,n,m)$ is a cluster point. The set of allowed pairs is nonempty: choose local values at each $\ell$ and combine. $\square$

**Interpretation.** Take $ab=1$. Every finite set of congruence conditions satisfied by the data $(M,N,A,B)=(M,N,N,M)$ of an actual solution, with $U=P$ and $V=Q$ (the local conditions $\mathcal S_\ell$ at finitely many primes, and $A\equiv N$, $B\equiv M$ modulo any fixed $L$), is satisfied by infinitely many stage ends of the chain. Along the chain the real product $s_Ps_Q$ tends to $1$. Yet no stage end is a solution, since $s_{P_k}s_{Q_k}<1$. So an argument that combines fixed-modulus congruences with a limiting or compactness step, or seeks a fixed point in $\widehat{\mathbb Z}^4$, admits these "solutions at infinity". Congruence conditions alone, at any finite set of moduli, cannot rule out #307. For a fixed allowed $(m,n)$, other cluster points $(m,n,\alpha,\beta)$ exist as well (vary $\alpha$ at a prime outside $U\cup V$), so the derivative coordinates have no continuous single-valued extension to these limits.

---

## Review

Each of the twelve claims had two independent referee passes. Each pass reconstructed the proofs and ran its own computational checks. The fixes applied to the claims as stated here:

- **C119.** A referee noted that, for covers drawn from the other side's primes, the omitted part divides $a$, not only $ab$. This gives no omission at every ratio $1/b$, and it corrects an earlier remark that one factor $2$ could be omitted at ratio $1/2$. The example showing that $ab$ is needed without that condition was added. It is also noted that at ratio $1$ the divisibility hypothesis is automatic.
- **C120.** The hypothesis on one-sided splits was added, after a referee gave the counterexample $G=\mathbb Z/2$, $n=10$ to the first wording. The large Davenport constant convention was fixed. The mass bound was checked for all $n$: by computation to $10^6$, and here by an elementary argument for $n\ge29$.
- **C121.** The Davenport convention was fixed (the bound fails for the small constant, e.g. $\mathbb Z/2$). The witness and cap hypotheses were made explicit. Retention of switches inside the cap is stated only asymptotically.
- **C122.** Dirichlet's theorem was named for a prime payment. The unused hypothesis in (b) was reduced to the gcd condition. The three-term residue fact and the parity condition at $2$ were added to (c). Nonemptiness of the batch was required in (d), and (d) was sharpened to "every prime of $R$ is below $N/A$".
- **C123.** It is noted that every solution has at least two primes on each side, so the decomposition applies to every solution and every choice of $y$.
- **C124, C125, C127, C128.** No mathematical changes were needed. For C127 the variables were renamed $\alpha,\beta,\gamma$, and nonvanishing of the denominators is stated. For C128 the range was extended to $r\ge2$ over any field. C125 was also checked on $20{,}000$ random pairs.
- **C126.** The general-ratio equation was corrected: it uses $D_r=aMN-bAB$ and factors of $b$. The veto was shown to hold whatever $v_p(D)$ is, and the condition on $v_p(D)$ was dropped. The forced pair is derived from $A'=N'$ and $B'=M'$, not from the product equation alone.
- **C129.** The hypotheses were tightened. $G$ is defined on the enlarged side. "Polynomial time" means polynomial in $\log X$ with $\log X\ge N$. The threshold is ineffective. The exact count of triples is given, including the singular case and $q\ge11$. The example is stated with its orientation and marked as outside the theorem's range.
- **C130.** The chain is read at stage ends; a referee noted that the prime-by-prime reading makes "exactly" false. $U$ and $V$ are outputs of the construction, not prescribed, and "allowed" limits are defined.

## Notes on sources and scope

- **C129, effectivity.** The row states that the threshold is ineffective, and this note keeps that. A referee observed that for moduli $N\le\log X$ an effective substitute (Page's theorem with an effective bound for a possible exceptional zero) should suffice. That is not proved here.
- **Citations quoted, not rechecked here.** Dirichlet; the prime number theorem in progressions (modulus $4$); Siegel–Walfisz (secondhand, through lecture notes); the large sieve (standard form; the source sketches a Gallagher-type proof); Hasse (secondhand, through lecture notes); Agrawal–Kayal–Saxena; Chebyshev. None of these is used beyond its standard statement.
- **Remark 3.5** (cap retention, $\mathsf D(G)\ge(\frac12-o(1))n$) is asymptotic only and has no content at realistic $n$. It is included as a remark, not as part of C121's statement.
