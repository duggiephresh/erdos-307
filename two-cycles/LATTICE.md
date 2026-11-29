# A two-variable lattice count for 2-cycles: density bound for every $\theta<0.80044648$

Date 2026-11-28. Claim C74 (Theorem U). Status: REFEREED (two independent exact certifications of the constant; the review is
`../reviews/two-cycles-lattice/REVIEW.md`, the certifiers are `../reviews/two-cycles-lattice/certify_U.py` and `indep_certify2.py`).

The set counted, $\{n:n''=n\ne n'\}$, is conjecturally empty (it is the set of members of prime solutions of Erdős #307), so this is an
upper bound for a set believed to be empty. It does not decide #307.

**What is and is not used.** The new ingredient is an extension to arbitrary modulus $q$ of the Cilleruelo–Garaev count of solutions of $xy\equiv a\pmod q$ in a box
(Geom. Funct. Anal. 21 (2011), 892–904, Thm. 1, after Heath-Brown, for prime $q$; here the box principle plus the divisor bound, under the hypothesis $\gcd(a,q)=1$, the non-unit case being handled by passing to $a^*$ as in Lemma A; Lemmas L, R, A, M and Proposition 2 below), applied on top of the free and
restricted windows of C69–C70 ([F]). It does **not** use the short Kloosterman bound for cube-free moduli of C71 ([Q]). It **does** use
Estermann's classical Kloosterman bound, through the $k$-variable count of C61 ([K] Lemma 3, in the form of Lemma C of [F]): that count
is used in the $K$ options and in the free $k$-prime windows below. So the theorem is not free of Kloosterman sums; only the new lattice
lemmas are, and they use nothing beyond the box principle and the divisor bound.

Notation as in [S] (`SMOOTH_COFACTORS.md`) and [F] (`FREE_WINDOWS.md`): $L=\log x$, $\log_2=\log\log$ (never base 2), $S=\sqrt{L\log_2x}$; $\ell,p,q,r$ primes; $P^+(n)$ the
largest prime factor; $\Psi(y,w)=\#\{n\le y:P^+(n)\le w\}$; $N(x)=\#\{n\le x:n''=n\ne n'\}$; $\mathcal C(x)$ = 2-cycles $\{a,b\}$
with $b<a$, $b\le x$; $N(x)\le2\#\mathcal C(x)$; $\sigma(b)\le X\ll\log_3x$, $a\le Xx$ ([W] §4). For squarefree $n$,
$\sigma(n)=\sum_{\ell\mid n}1/\ell$, $n'=n\sigma(n)$. $s(y)=\frac1{2y}$. "Saving $v$" means a bound $x\,e^{-(v+o(1))S}$, $o(1)$ uniform
in the stated parameters. The level of a dyadic size $P=2^i$ is $\log P/S$. $\tau$ = divisor function. [W] is `WINDOW.md`, [K] is `SUBEXP.md`,
[S] is `SMOOTH_COFACTORS.md`, [F] is `FREE_WINDOWS.md`, [Q] is `../kloosterman/CUBEFREE.md`. Lemma 0 is that of [S]; Lemmas C, F, F′ and the trivial profile count "Lemma A of [F]" are those of [F]; the Lemma A of §2 below is a different lemma. Files named `certify_U.*`, `soundness_check.*`, `indep_*`, `lemma_tests.*` are in `../reviews/two-cycles-lattice/`.

## 0. Result

For $0<\lambda_b\le t_b$ and $0<\lambda_a\le t_a$ put $A=s(\lambda_b)$, $B=s(\lambda_a)$, $A_3=s(t_b)$, $B_3=s(t_a)$, and for
$o\in\{K,P_1,P_2\}$ let $x_b(o)=\lambda_b$ if $o=K$, $x_b(o)=t_b$ otherwise (same for $a$), $c_b(o)=s(x_b(o))$. Define
$$C_b(K;o')=\tfrac13\bigl(\lambda_b+2c_b(K)+c_a(o')\bigr),\qquad C_b(P_1;o')=\tfrac14\bigl(t_b+3c_b(P_1)+c_a(o')\bigr),$$
$$C_b(P_2;o')=\min\Bigl(\tfrac16\bigl(2t_b+5c_b(P_2)+c_a(o')\bigr),\ \tfrac14\bigl(\tfrac32t_b+3c_b(P_2)+c_a(o')\bigr)\Bigr),$$
and $C_a(o';o)$ the mirror ($b\leftrightarrow a$). The game function is the maximum of 17 explicit terms:
$$V_U=\max\Bigl(A,\ B,\ A+\lambda_b-\lambda_a,\ B+\lambda_a-\lambda_b,\ A_3+\tfrac{t_b-\lambda_a}2,\ A_3+\tfrac{2t_b-\lambda_a}4,\
B_3+\tfrac{t_a-\lambda_b}2,\ B_3+\tfrac{2t_a-\lambda_b}4,\ \max_{o,o'\in\{K,P_1,P_2\}}\min\bigl(C_b(o;o'),C_a(o';o)\bigr)\Bigr),$$
$$\theta_U:=\inf\{V_U(\lambda_b,t_b;\lambda_a,t_a):0<\lambda_b\le t_b,\ 0<\lambda_a\le t_a\}.$$
(Term by term: trivial counts; the free $k$-prime counts of [F]; the new free lattice counts, variables from $b$, resp. $a$; the
Prop-3.1 pairs, $K$ = the $k$-prime count of [F] (Lemma C), $P_1,P_2$ = the two branches of the lattice count. $K/K$ is exactly the (LP) term of [F] §5, so
$V_U\ge V_k(\lambda_b,\lambda_a)$ and $\theta_U\ge c_k^*$.) Here $\lambda$ is the level of a member's $k$-th largest prime and $t$
the level of its **third** largest prime.

**Theorem U** (inputs §1; C71 is not used). For every $\theta<\theta_U$: $N(x)\le x\exp\bigl(-(\theta+o(1))\sqrt{\log x\log_2x}\bigr)$.

**Proposition 5.1 (value; exact rational certificate).** $\ 0.80044648\le\theta_U\le0.80044648971.$
Lower bound: branch and bound in `fractions.Fraction` over the whole parameter domain (after the exact reductions R1–R4 of
§5.2), 84,063 boxes. Upper bound: exact evaluation of $V_U$ at a rational point. The infimum is (to $10^{-8}$) attained at
single-level members $t_b=\lambda_b=\ell$, $t_a=\lambda_a=h$ with
$$\ell^2=\frac{10(h^2-1)}{8h^2-9},\qquad 6h+\frac5h=7\ell+\frac5\ell,\qquad\theta_U\overset{?}{=}\frac1{2h}+\frac h2-\frac\ell4,$$
$(\ell,h)=(1.1731793,1.5367651)$, value $0.80044648971$ (Lagrange point of §5.4; that it is the exact global minimum is
supported by the certificate to $10^{-8}$, not proved by hand). So **Theorem U holds with every $\theta<0.80044648$**
(C70: $0.7762517$).

## 1. Inputs and their status

| Input | Used for | Status |
|---|---|---|
| [W] Lemmas 1.1, 1.3, 2.1, Proposition 3.1, Lemmas 4.1–4.2, §4 | cycle structure; the one-class congruence; the gap proposition; the setting $X$, $a\le Xx$ | refereed (C62) |
| [K] Lemma 1 ($k$-prime congruence; used with $k=2$ and $k$ large), Lemma 3 (through Lemma C of [F]; Estermann [E]) | the congruence modulo $d^2$; the $k$-variable count | refereed (C61) |
| [S] Lemma 0 ([Ψ] on compact level ranges), Lemma 2 (asymmetric windows) | the saving $\frac1{2\alpha}$; the Prop-3.1 windows | refereed (C67, C68) |
| [F] Lemma A (trivial profile count), Lemma C ($k$ variables, smooth cofactor), Lemma F and F′ (free and restricted windows), §5 (case structure: H/non-H, (T), Cases 2, 2′, 3) | the options $K$ and the free $k$-prime windows; the case analysis | refereed (C69, C70) |
| Lemmas L, R, A, M, Proposition 2 (§2 below) | the new two-variable lattice count | proved in §2; reviewed in `../reviews/two-cycles-lattice/REVIEW.md` |

Not used: the short Kloosterman bound of C71 ([Q]) and anything built on it (C72, C73), and any exponential-sum bound beyond Estermann inside [K] Lemma 3. The new lattice
lemmas use only the box principle and the divisor bound.

## 2. The lattice lemmas

Throughout this section $\tau^*(q):=\max_{1\le n\le15q^3}\tau(n)$; $\tau^*(q)=q^{o(1)}$.

**Lemma L.** Let $q\ge2$, $a\in\mathbb Z$, $\gcd(a,q)=1$, $K,L\in\mathbb Z$, integers $1\le M\le N\le q$, and
$J=\#\{(x,y)\in\mathbb Z^2:K<x\le K+M,\ L<y\le L+N,\ xy\equiv a\ (q)\}$. Then
$J\le\min\bigl(M,\ 2+2\tau^*(q)(12(MN)^{2/3}q^{-1/3}+1)\bigr)$.

*Proof.* (a) A solution has $x$ a unit mod $q$ ($xy\equiv a$ is a unit), so $x$ fixes $y$ mod $q$, and $N\le q$ consecutive
integers meet a class at most once: $J\le M$. If $8N^2>Mq$, then $(MN)^{2/3}q^{-1/3}>M^{2/3}(Mq/8)^{1/3}q^{-1/3}=M/2$, so
$J\le M<2(MN)^{2/3}q^{-1/3}$. If $MN>q^2/64$, then $(MN)^{2/3}q^{-1/3}>q/16\ge M/16$ and $J\le M\le16(MN)^{2/3}q^{-1/3}$.
In both cases the bound holds ($24\tau^*\ge16$). Assume now $8N^2\le Mq$ and $MN\le q^2/64$.
(b) Put $T=\lceil q^{2/3}(MN)^{-1/3}\rceil$; $MN\le q^2/64$ gives $T\ge4$. Let $\delta_1=2(N/(MT))^{1/2}$, $\delta_2=2(M/(NT))^{1/2}$.
$\delta_2\le1$ as $M\le N$, $T\ge4$. $\delta_1\le1\iff MT\ge4N$; and $MT\ge M^{2/3}q^{2/3}N^{-1/3}\ge4N\iff Mq\ge8N^2$. Since
$\delta_i\le1$, $\lceil 1/\delta_i\rceil\le2/\delta_i$, so $\lceil 1/\delta_1\rceil\lceil 1/\delta_2\rceil\le4/(\delta_1\delta_2)=T$. Cut $[0,1)^2$ into that many
half-open boxes of sides $\le\delta_1\times\delta_2$; of the $T+1$ points $(\{tL/q\},\{tK/q\})$, $0\le t\le T$, two share a box, and
$t_0=t'-t\in[1,T]$ has $\|t_0L/q\|\le\delta_1$, $\|t_0K/q\|\le\delta_2$. Let $L'\equiv t_0L$, $K'\equiv t_0K$ (mod $q$), $|L'|\le\delta_1q$, $|K'|\le\delta_2q$.
(c) With $x=K+u$, $y=L+v$ ($1\le u\le M$, $1\le v\le N$): $uv+Lu+Kv\equiv c:=\lambda-KL$; times $t_0$:
$F(u,v):=t_0uv+L'u+K'v\equiv t_0c\pmod q$ (only this implication is used; $t_0$ need not be a unit). $|F|\le H:=TMN+\delta_1qM+\delta_2qN$
and $\delta_1qM+\delta_2qN=4q(MN/T)^{1/2}$, so with $q^{2/3}(MN)^{-1/3}\le T\le q^{2/3}(MN)^{-1/3}+1$:
$H/q\le(MN)^{2/3}q^{-1/3}+MN/q+4(MN)^{2/3}q^{-1/3}\le6(MN)^{2/3}q^{-1/3}$ (as $MN\le q^2$). $F$ takes $\le2H/q+1$ values $f$.
(d) $(t_0u+K')(t_0v+L')=t_0F(u,v)+K'L'=:g_f$. If $g_f\ne0$, the ordered signed factorisation determines $(u,v)$ ($t_0\ne0$):
$\le2\tau(|g_f|)$ pairs; $T\le q^{2/3}+1\le2q$, $H\le6q^2$, $|g_f|\le2q\cdot6q^2+q^2\le15q^3$. At most one $f$ has $g_f=0$; then
$u$ is fixed (so $x$, then $y$ is unique) or $v$ is fixed (so $y$, then $x$ is unique, $M\le q$): $\le2$ pairs.
Total $J\le2+2\tau^*(2H/q+1)\le2+2\tau^*(12(MN)^{2/3}q^{-1/3}+1)$. $\square$


**Corollary L′.** For $q\ge2$, $\gcd(a,q)=1$, any $K,L$, any integers $M,N\ge1$ (no order):
$J\le C\tau^*(q)\bigl(1+MN/q+\min(M,N,(MN)^{2/3}q^{-1/3})\bigr)$ with an absolute $C$ ($C=40$ works).
*Proof.* By symmetry of $xy\equiv a$ take $M\le N$. If $N\le q$: Lemma L ($\min(M,s+s')\le s+\min(M,s')$). If $M\le q<N$: cut the
$y$-range into $\lceil N/q\rceil\le2N/q$ pieces of length $\le q$; each piece meets $\le M$ solutions (each $x$ fixes $y$ mod $q$):
$J\le2MN/q$. If $q<M$: each $x$ gives $\le N/q+1\le2N/q$ values $y$: $J\le2MN/q$. $\square$

**Lemma R (reciprocal hyperbola mod $d^2$).** Let $d$ be squarefree, $q=d^2$, $C\in\mathbb Z/q$, $P_1\ge P_2\ge1$ integers,
$J_d(C)=\#\{(n_1,n_2):n_i\in(P_i,2P_i],\ (n_i,d)=1,\ \bar n_1+\bar n_2\equiv C\ (q)\}$, $g=\prod_{\ell\mid d,\ \ell\mid C}\ell$, $d=gh$. Then
$$J_d(C)\le C'\tau^*(q)\bigl(1+P_1P_2/q+\min(P_2,\ g^2+(P_1P_2)^{2/3}q^{-1/3})\bigr).$$
*Proof.* For units, $\bar n_1+\bar n_2\equiv C\iff n_1+n_2\equiv Cn_1n_2$ (mod $q$). Always $J\le P_2(P_1/q+1)$: $n_2$ fixes $\bar n_1\equiv C-\bar n_2$,
hence $n_1$ mod $q$ (or nothing). 
(i) $g=1$: $C$ is a unit; with $A\equiv\bar C$, $n_1+n_2\equiv Cn_1n_2\iff(n_1-A)(n_2-A)\equiv A^2$, a unit. Corollary L′ with
$x=n_2-A$, $y=n_1-A$ (sides $P_2,P_1$; drop $(n_i,d)=1$).
(ii) $g>1$. If $g^2>P_2$ the "always" bound gives $J\le P_1P_2/q+P_2$ and $P_2=\min(P_2,g^2)$. Let $g^2\le P_2$. For $\ell\mid g$:
$1-Cn_1\equiv1$ (mod $\ell$) is a unit mod $\ell^2$, so $n_2\equiv\varphi(n_1):=n_1(Cn_1-1)^{-1}$ (mod $\ell^2$), and by symmetry
$n_1\equiv\varphi(n_2)$; by CRT the same holds mod $g^2$. Split by $r=n_2$ mod $g^2$ ($\le g^2$ classes); then $n_1\equiv\varphi(r)$
(mod $g^2$); write $n_2=r+g^2v$, $n_1=\varphi(r)+g^2u$, $v$ in an interval of $\le P_2/g^2+1\le2P_2/g^2$ integers, $u$ in one of
$\le2P_1/g^2$. Mod $h^2$, $C$ is a unit and (i) gives $(n_1-A)(n_2-A)\equiv A^2$, i.e. $(u+\alpha)(v+\beta)\equiv a'$ (mod $h^2$) with
$\alpha\equiv(\varphi(r)-A)\overline{g^2}$, $\beta\equiv(r-A)\overline{g^2}$, $a'\equiv A^2\overline{g^4}$ a unit. If $h=1$ the number of $(u,v)$ is
$\le4P_1P_2/g^4$; if $h\ge2$ Corollary L′ (modulus $h^2\le q$) gives $\le C\tau^*(q)(1+4P_1P_2/(g^4h^2)+(4P_1P_2)^{2/3}g^{-8/3}h^{-2/3})$.
Summing over $\le g^2$ classes: $\le C\tau^*(q)\cdot4(g^2+P_1P_2/q+(P_1P_2)^{2/3}q^{-1/3})$ (as $q^{1/3}=g^{2/3}h^{2/3}$). With the
"always" bound this is the claim. $\square$

**Lemma A (coprime part of $a$).** In a 2-cycle $\{a,b\}$ let $b=m\,p_1p_2$ with $p_1>p_2$ the two largest primes of $b$ and
**$m\ge2$**. Put $a^*=a/\gcd(a,m')$. Then $\gcd(a,m')\mid p_1+p_2$ (so $a^*\ge a/(p_1+p_2)>a/(2p_1)$), $a^*$ is coprime to $m'$,
and every prime of $a^*$ divides $a$. The same with $a,b$ exchanged ($a=m_ar_1r_2$, $b^*=b/\gcd(b,m_a')$).
*Proof.* $b$ is squarefree ([W] Lemma 1.1), $a=b'=m'p_1p_2+m(p_1+p_2)$. For squarefree $m$, $\gcd(m,m')=1$ ([W] Lemma 1.3, proof),
so $\gcd(a,m')=\gcd(m(p_1+p_2),m')=\gcd(p_1+p_2,m')$, which divides $p_1+p_2$. If $\ell\mid a^*$ and $\ell\mid m'$, then $\ell\mid\gcd(a,m')$ and
$\ell\mid a/\gcd(a,m')$, so $\ell^2\mid a$, contradicting squarefreeness. $\square$
The hypothesis $m\ge2$ is necessary: for $m=1$, $m'=0$, $\gcd(a,0)=a$ and $a^*=1$. In the uses below $m$ contains the third prime, so $m\ge2$.

**Congruence and degeneracy.** [K] Lemma 1 with $k=2$: if $d\mid a$ is squarefree, then $\gcd(d,mp_1p_2)=1$ and
$\bar p_1+\bar p_2\equiv C_d(m)$ (mod $d^2$), $C_d(m)\equiv\ell-\sigma(m)$ (mod $\ell^2$) for $\ell\mid d$. As $\ell\nmid m$:
$\ell\mid C_d(m)\iff\ell\mid\sigma(m)\iff\ell\mid m'$. So $\gcd(d,C_d(m))=\gcd(d,m')$ (as squarefree kernels). For $d\mid a^*$ it is 1.

**Lemma M.** Let $w,Z\ge2$, $g\ge1$ squarefree, $\mathcal M=\{m\le w\text{ squarefree}:P^+(m)\in(Z/2,Z]\}$. Then
$\#\{m\in\mathcal M:g\mid m'\}\le\Psi(2w/Z,Z)\,(Z/(2g)+1)$.
*Proof.* $m=m_0p_3$, $p_3=P^+(m)$, $m_0<2w/Z$, $P^+(m_0)<p_3\le Z$. Let $\ell\mid g$. If $\ell\mid m$ then $m'\equiv m/\ell\not\equiv0$ (mod $\ell$);
so $g\mid m'$ forces $\gcd(g,m)=1$, and then $\ell\mid m'\iff\sigma(m)=\sigma(m_0)+\bar p_3\equiv0$ (mod $\ell$): impossible if $\ell\mid\sigma(m_0)$,
otherwise one class of $p_3$ mod $\ell$. By CRT, for fixed $m_0$, $p_3$ lies in $\le1$ class mod $g$: $\le Z/(2g)+1$ values. $\square$

**Proposition 2 (two-variable count).** Let $P_1\ge P_2\ge P_3\ge1$ be dyadic, $Z=2P_3$, $\mathcal C^{(2)}$ the cycles in $\mathcal C(x)$ with
$p_1=P^+(b)\in(P_1,2P_1]$, second largest prime $p_2\in(P_2,2P_2]$, and $m=b/(p_1p_2)$ with $P^+(m)\in(P_3,2P_3]$. Let $D_1\ge1$
be an integer and $D_1<D_2$. Put $W=x/(P_1P_2)$, $\tau_2=\max_{d\le D_2}\tau(d)$, $\tau_3=\max_{d\le D_2}\tau^*(d^2)$.
(a) The number of cycles in $\mathcal C^{(2)}$ such that $a$ has a squarefree divisor in $(D_1,D_2]$ is
$$\le C''\tau_2\tau_3\Bigl[\Psi(W,Z)P_1P_2\Bigl(\frac1{D_1}+\min\Bigl(\frac{D_2}{P_1},\Bigl(\frac{D_2}{P_1P_2}\Bigr)^{1/3}\Bigr)+\frac{D_2}{P_1P_2}\Bigr)
+\Psi(2W/Z,Z)\,Z\,P_1P_2\cdot\frac{D_2}{P_1}\Bigl(P_2^{-1/2}+\frac1Z\Bigr)\Bigr].$$
(b) If "divisor of $a$" is replaced by "divisor of $a^*=a/\gcd(a,m')$", the same bound holds without the last term.
The mirror ($a$'s top two primes as variables, divisor of $b$ resp. $b^*$, $W=Xx/(R_1R_2)$) is identical.
*Proof.* The cycle determines $b$, hence $(m,p_1,p_2)$; $m<W$, $m\in\mathcal M(W,Z)$, $m\ge2$. For fixed $m$, if $d\mid a$, $d\in(D_1,D_2]$, then
$(p_1,p_2)$ is counted by $J_d(C_d(m))$, and $C_d(m)$ depends only on $(m,d)$. So the count is $\le\sum_{m\in\mathcal M}\sum_{D_1<d\le D_2}J_d(C_d(m))$
(in (b) only $d$ with $\gcd(d,m')=1$, i.e. $g=1$). Lemma R with $g=\gcd(d,m')$ and $\min(P_2,X+Y)\le\min(P_2,X)+\min(P_2,Y)$:
$J_d\ll\tau_3(1+P_1P_2/d^2+\min(P_2,(P_1P_2)^{2/3}d^{-2/3})+[g>1]\min(P_2,g^2))$. Sums: $\sum_{d>D_1}P_1P_2d^{-2}\le P_1P_2/D_1$;
$\sum_{d\le D_2}\min(P_2,(P_1P_2)^{2/3}d^{-2/3})\le\min(P_2D_2,3(P_1P_2)^{2/3}D_2^{1/3})$; $\sum_{d\le D_2}1\le D_2$; times $\#\mathcal M\le\Psi(W,Z)$.
Degenerate part (only (a)): $[g>1]\min(P_2,g^2)\le\sum_{g'\mid d,\ g'>1,\ g'\mid m'}\min(P_2,g'^2)$, so by Lemma M
$\sum_m\sum_d\le\sum_{d\le D_2}\sum_{g'\mid d}\min(P_2,g'^2)\Psi(2W/Z,Z)(Z/(2g')+1)\le\tau_2D_2\Psi(2W/Z,Z)\,Z\,(P_2^{1/2}+P_2/Z)$,
using $\min(P_2,g^2)/g\le P_2^{1/2}$. $\square$

**Saving form.** Let $P_1,P_2,P_3\le e^{MS}$ have levels $\rho\ge\sigma\ge\zeta\ge\ell_0-0.1>0$, $D_1=\lceil e^{\gamma S}\rceil$,
$D_2\le e^{TS+o(S)}$, $T=O(1)$. Then $\tau_2,\tau_3=e^{o(S)}$ ($\log d\ll S$, $\omega(d)\ll S/\log S$), $\log W,\log(2W/Z)=L+O(S)$, and
Lemma 0 gives $\Psi(W,Z)P_1P_2,\ \Psi(2W/Z,Z)ZP_1P_2\le x\,e^{-(s(\zeta)+o(1))S}$. The class $\mathcal C^{(2)}$ is also $\le\Psi(W,Z)P_1P_2$
(trivially). Hence the savings, uniform in the levels on compacts:
$$\text{(b) [LAT]}:\ s(\zeta)+\max\Bigl(0,\min\bigl(\gamma,\ \max(\rho-T,\tfrac{\rho+\sigma-T}3)\bigr)\Bigr),\qquad
\text{(a) [LATP]}:\ s(\zeta)+\max\Bigl(0,\min\bigl(\gamma,\ \max(\rho-T,\tfrac{\rho+\sigma-T}3),\ \rho+\tfrac\sigma2-T,\ \rho+\zeta-T\bigr)\Bigr)$$
(the term $\rho+\sigma-T$ of the third summand is $\ge$ the middle one whenever the latter is $\ge0$). Both are non-decreasing in
$\rho,\sigma$ and in $\gamma$, non-increasing in $T$.

## 3. The coprime restricted window

**Lemma F\*.** Let $\{a,b\}\in\mathcal C(x)$, $b>\sqrt x$, both members non-H ($M=6$: every prime $<2e^{MS}$), $k\ge3$ fixed,
$b=mp_1p_2$ as in Lemma A, $a^*$ as there, $q_k(a)$ the $k$-th largest prime of $a$, $q_k(a)\le2R_k$. Then for every real $D$ with
$1\le D\le e^{(M+1)S}$ and $x\ge x_0(k,M)$, $a^*$ has a divisor in $(D,\,2R_kD]$.
*Proof.* Let $Q=q_1(a)\cdots q_{k-1}(a)<(2e^{MS})^{k-1}$ and $n_2$ the product of the primes of $a^*$ that are $\le q_k(a)$. The primes of
$a^*$ above $q_k(a)$ are among $q_1(a),\dots,q_{k-1}(a)$, so $n_2\ge a^*/Q$. By Lemma A, $a^*\ge a/(p_1+p_2)>\sqrt x/(4e^{MS})$. So
$$n_2>\sqrt x\cdot2^{-(k+1)}e^{-kMS}\qquad\text{and}\qquad\log n_2-\log D\ \ge\ \tfrac12L-\bigl((k+1)M+1\bigr)S-(k+1)\log2\ \ge\ \tfrac13L$$
for $x\ge x_0(k,M)$. Lemma F ($T=q_k(a)$, $1\le D<n_2$) gives a divisor of $n_2\mid a^*$ in $(D,q_k(a)D]\subset(D,2R_kD]$. $\square$

**Comparison with Lemma F′.** Lemma F′ of [F] needs $D<a/Q$; F\* needs $D<a/(Q(p_1+p_2))$. The extra factor is $p_1+p_2<4e^{MS}$, i.e. it costs
$MS+\log4=x^{o(1)}$ against a margin of $\frac12L-O(kMS)$: the window still exists with log-margin $\ge L/3$. What it does need is
that **$b$ is non-H** (so $p_1=x^{o(1)}$); for $b$ H, $a^*$ can be as small as $b/(2p_1)$. Hence the free lattice option is used
**only when both members are non-H** (Case 1 below); H members are handled exactly as in [F] §5. No other range restriction.
Every divisor $d\mid a^*$ has $\gcd(d,m')=1$, so $\gcd(d,C_d(m))=1$ and Proposition 2(b) applies to all cycles of the class.
(Prop-3.1 windows cannot be moved to $a^*$: [W] Proposition 3.1 needs $\sigma(a)$, and $a^*$ in (3.1) would cost a factor $p_1$; so the
Prop-3.1 lattice count is Prop 2(a), with the degenerate term.)

## 4. Proof of Theorem U

Fix $\theta<\theta_U$ (we may take $\theta>0.7$), $\eta=(\theta_U-\theta)/4$, $\ell_0=\frac1{2\theta}$, $\eta_1=\min(2\eta,\ell_0/2)$, an integer $k\ge3$
with $(k-1)\eta_1\ge\theta$, $M=6$. Discard cycles with $b\le\sqrt x$ ($\le\sqrt x$). As in [F] §5: a member $n$ is **H** if $P_1(n)\ge e^{MS}$;
otherwise non-H: all primes $<2e^{MS}$, $\omega(n)>k$, $\prod_{j\le k}P_j(n)\le e^{(kM+1)S}=x^{o(1)}$. **Class** = (descriptor of $b$,
descriptor of $a$), descriptor $=P_1$ (H) or the $k$-profile $(P_1,\dots,P_k)$ (non-H); $\le(3L)^{2k}=e^{o(S)}$ classes, each cycle in
exactly one. For a non-H member: $\lambda$ = level of $P_k$, $t$ = level of $P_3$, $y_1,y_2$ = levels of $P_1,P_2$; so
$y_1\ge y_2\ge t\ge\lambda$ and $y_1<M$. Write $A=s(\lambda_b)$, $B=s(\lambda_a)$, $A_3=s(t_b)$, $B_3=s(t_a)$.

**(T)** If some non-H member has $\lambda\le\ell_0$: Lemma A of [F] and Lemma 0 of [S] (second part), saving $\ge\theta$ (as in [F] §5). Assume not:
$A,B<\theta$ and $A_3\le A$, $B_3\le B$.

**Case 1: both non-H.** Then $V_U(\lambda_b,t_b;\lambda_a,t_a)\ge\theta_U=\theta+4\eta$, so one of the 17 terms is $\ge\theta+4\eta$; $A,B<\theta$
excludes the first two. Every count below is an upper bound for the cycles of the class and is applied to all of them, except in
(LP), where every cycle lies in Count 1 or Count 2.
- **(E3/E4) free $k$-prime:** as (F→b)/(F→a) of [F] §5 (Lemma F′, Lemma C, margin $\lambda_b-\lambda_a-\gamma\ge4\eta$).
- **(E5/E6) free lattice, variables $p_1,p_2$ of $b$, window on $a^*$.** Put $\gamma=\theta-A_3>0$, $D_1=\lceil e^{\gamma S}\rceil$, $D_2=2R_kD_1$
  ($T=\gamma+\lambda_a+o(1)$). By Lemma F\* every cycle of the class has a divisor of $a^*$ in $(D_1,D_2]$; Proposition 2(b) with
  $(P_1,P_2,P_3)$ = the first three entries of $b$'s profile (the class of $b$ fixes them; Prop 2 counts a superset). Saving
  $\ge A_3+\min(\gamma,\max(y_1-T,\frac{y_1+y_2-T}3))\ge A_3+\min(\gamma,\max(t_b-T,\frac{2t_b-T}3))$ (monotone in $y_1,y_2$). If
  $A_3+\frac{t_b-\lambda_a}2\ge\theta+4\eta$, then $t_b-T\ge t_b-\lambda_a-\gamma-o(1)\ge\gamma+8\eta-o(1)$; if $A_3+\frac{2t_b-\lambda_a}4\ge\theta+4\eta$,
  then $\frac{2t_b-T}3\ge\frac{4\gamma+16\eta-\gamma-o(1)}3\ge\gamma+5\eta$. Either way the saving is $\ge A_3+\gamma=\theta$.
- **(E7/E8)** the mirror: variables $r_1,r_2$ of $a$ ($W=Xx/(R_1R_2)$, factor $X=e^{o(S)}$), window on $b^*$ (Lemma F\* with roles
  exchanged; needs $a$ non-H, true in Case 1).
- **(LP) $\min(C_b(o;o'),C_a(o';o))\ge\theta+4\eta$.** Put $\delta=\theta-c_b(o)$, $\varepsilon=\theta-c_a(o')$ (both $>0$, as $c\le\max(A,B)<\theta$),
  $D_1=\lceil e^{\delta S}\rceil$, $E_1=\lceil e^{\varepsilon S}\rceil$, and the windows of [S] Lemma 2: $D_2=2XKD_1^2E_1\le e^{(2\delta+\varepsilon)S+o(S)}$,
  $E_2\le e^{(2\varepsilon+\delta)S+o(S)}$, both $\le e^{3\theta S+o(S)}$; $a>\sqrt x>D_1$. Every cycle is in Count 1 ($a$ has a divisor in $(D_1,D_2]$)
  or Count 2 ($b$ has one in $(E_1,E_2]$). Write $T_1=2\delta+\varepsilon$, $T_2=2\varepsilon+\delta$; the identity behind the $C$'s is
  $\lambda_b-T_1=3C_b(K;o')-3\theta$, $t_b-T_1-\delta=4C_b(P_1;o')-4\theta$, $2t_b-T_1-3\delta=6C_b^{(1)}(P_2;o')-6\theta$ ($C^{(1)}$ the first entry of
  the min), $\frac32t_b-T_1-\delta=4C_b^{(2)}(P_2;o')-4\theta$.
  *Count 1, $o=K$:* Lemma C for $b$: $P_k/D_2\ge e^{(\lambda_b-T_1-o(1))S}\ge e^{(12\eta-o(1))S}\ge e^{2\eta S}$, $D_2\le e^{8S}$, $P_k\ge e^{\ell_0S}$: saving
  $\ge\min(A+\delta,(k-1)\eta_1)=\theta$.
  *Count 1, $o=P_1$:* Proposition 2(a) for $b$; its saving (§2, monotone in $y_1,y_2$; $\zeta=t_b$) is $\ge A_3+\min(\delta,t_b-T_1,\frac32t_b-T_1,2t_b-T_1)-o(1)$
  and $t_b-T_1-\delta\ge16\eta$, so $\ge A_3+\delta=\theta$.
  *Count 1, $o=P_2$:* Proposition 2(a): $\ge A_3+\min(\delta,\frac{2t_b-T_1}3,\frac32t_b-T_1,2t_b-T_1)-o(1)$; $\frac{2t_b-T_1}3-\delta\ge8\eta$,
  $\frac32t_b-T_1-\delta\ge16\eta$, $2t_b-T_1\ge\frac32t_b-T_1$: saving $\ge\theta$.
  *Count 2:* the mirror with $(a,o',\varepsilon,T_2)$ (Lemma C for $a$; Prop 2(a) mirror with $W=Xx/(R_1R_2)$).

**Case 2: $b$ H, $a$ non-H; Case 2′: mirror; Case 3: both H.** as in [F] §5 (Lemma F′ for the non-H member and [W] Lemmas
4.1–4.2, or Prop-3.1 windows with Lemma C / [W] Lemmas 4.1–4.2). Its conditions hold for $\theta<0.81$: $M-3\theta\ge\theta$ and
$M-2\theta-\eta>3\theta+3\eta$. The lattice options are not used there.

**Uniformity and conclusion.** Lemma 0 is applied only at levels in $[\ell_0-0.1,M]$ ($\lambda$, $t$, $\zeta$; for H members the
cofactor is counted trivially) with $\log y=L+O(kMS)$; every other factor ($X$, $K$, $\tau^*$, $\tau_2$, $\tau_3$, $\tau(d)^k$, the constants
of Lemma L/R, ceilings, $2R_k$, the number of classes) is $e^{o(S)}$ uniformly in the class; the window parameters depend only
on the class. So $\#\mathcal C(x)\le\sqrt x+e^{o(S)}x\,e^{-(\theta+o(1))S}$ for every $\theta<\theta_U$, and a diagonal choice gives Theorem U.
$\blacksquare$

**Where the lattice option needs something the earlier options did not.**
1. *Two variables from the same member at given levels:* Prop 2 takes $b$'s two largest primes as variables; the class (the
   $k$-profile of [F]) fixes their dyadic boxes $P_1,P_2$ and $P_3$; the map cycle $\mapsto(m,p_1,p_2)$ is injective; $p_1\ne p_2$ ([K] Lemma 1
   needs distinct primes); boxes may coincide ($P_1=P_2$), which Lemma R allows (ordered pairs).
2. *Cofactor smoothness = third prime:* $m=b/(p_1p_2)$ has $P^+(m)=p_3$, so the Ψ-count is $\Psi(W,2P_3)$, saving $s(t)$, not
   $s(\lambda)$; the window ratio is still the $k$-th prime of the *other* member (Lemma F\*). That is why $V_U$ has 4 variables.
3. *Non-unit $C$:* handled by $a^*$ (free windows, Lemma A, §3) and by Lemma M on average over $m$ (Prop-3.1 windows).
4. *The degenerate term* $D_2(P_2^{-1/2}+1/Z)/P_1$ of Prop 2(a) = the caps $\rho+\frac\sigma2-T\ge\frac32t-T$ and $\rho+\zeta-T\ge2t-T$; at
   reduced profiles the second is implied by the first; the first is the second entry of $C_b(P_2)$ and is implied in $C_b(P_1)$.
5. *Lemma A needs $m\ge2$ and $b$ non-H* (§3).
6. *Ψ input:* additionally $\Psi(W,2P_3)$ and $\Psi(2W/Z,Z)$ (Lemma M), both with $\log y=L+O(S)$ and level $t\in[\ell_0,M]$.

## 5. The game: reduction, certificate, optimum

### 5.1 $\theta_U$ is the value over all profiles
The proof uses, for a class, only $(\lambda_b,t_b,\lambda_a,t_a)$, after lowering $y_1,y_2$ to $t$ inside the lattice savings (they are
non-decreasing in $y_1,y_2$; the options of [F] do not involve $y_1,y_2$). So for the **full-profile game** (same counts, with $y_1,y_2$ kept)
$V_{\rm full}\ge V_U(\lambda_b,t_b;\lambda_a,t_a)$, with equality at $y_1=y_2=t$; such profiles exist (any $\lambda\le t$). Hence
$\inf V_{\rm full}=\inf V_U=\theta_U$ exactly; **no heuristic reduction is used, and $\theta_U$ is computed over the full 4-parameter
family** (all $0<\lambda\le t$, both members). H members never enter $V_U$ (Cases 2, 3 save $\ge\theta$ for every $\theta<0.81$).
Options *not* in $V_U$: one-prime counts (dominated: LAT $\ge$ one-prime, as $s(y_3)\ge s(y_2)$ and the window term $\ge y_1-T$; also
in Prop windows, since $y_1+\frac{y_2}2-T,\ y_1+y_3-T\ge y_1-T$), [K] Lemma 3 with $k=2$ (not examined), Lemma C with variables at other depths. $\theta_U$ is the value of this option set, not of "all methods".

**Exactness of the closed form of $V_U$.** For fixed options the counts are monotone in the window exponents (larger window
bottom: larger main-term saving, larger window top), so the minimal $\delta=\theta-c_b(o)$, $\varepsilon=\theta-c_a(o')$, $\gamma=\theta-c$ are optimal;
each feasibility condition is then linear in $\theta$, which gives the $C$'s; the free terms are $\sup_\gamma\min(\gamma,\max(t-\lambda'-\gamma,
\frac{2t-\lambda'-\gamma}3))=\max(\frac{t-\lambda'}2,\frac{2t-\lambda'}4)$. (For the theorem only "term $\ge\theta+4\eta$ ⇒ counts save $\theta$" is needed, §4.)

### 5.2 Reductions (exact; `certify_U.py`, `outside_checks`), for a target $\theta^*\le0.81$
R1: $\min(\lambda_b,\lambda_a)\le\frac35$ ⇒ $\max(A,B)\ge\frac56$. R2: $|\lambda_b-\lambda_a|\ge\theta^*$ ⇒ term 3 or 4 $\ge\theta^*$. R3: $\min(\lambda)\ge\frac52$ ⇒
$K/K$: $C_b(K;K)\ge\lambda_b/3\ge\frac56$, same for $C_a$. So both $\lambda\in[\frac35,\frac72]$ ($\frac52+\theta^*<\frac72$). R4: $t_b\ge\frac72$, $\lambda_a\le\frac72$ ⇒
$A_3+\frac{2t_b-\lambda_a}4\ge\frac78$ (mirror for $t_a$). Remaining domain: $\lambda_b,\lambda_a\in[\frac35,\frac72]$, $\lambda\le t\le\frac72$; by the exact symmetry
$V_U(b;a)=V_U(a;b)$ (term list is mirror-closed; also checked at 2000 rational points) only $\lambda_b\ge\lambda_a$ is needed.

### 5.3 Certificate (branch and bound, exact rationals)
Each of the 17 terms is a separable sum $\sum_v(\alpha_vv+\beta_v/v)+c$ over $v\in\{\lambda_b,t_b,\lambda_a,t_a\}$, or a min of two such.
On a box, each $\alpha v+\beta/v$ is minimised exactly (endpoints; if $\alpha,\beta>0$ and $\sqrt{\beta/\alpha}$ is inside, the value $2\sqrt{\alpha\beta}$,
replaced by a rational lower bound via integer square root); the $t$-interval is clipped to $[\max(t_0,\lambda_0),t_1]$ (valid as $t\ge\lambda\ge\lambda_0$).
A box is certified when some term's lower bound is $\ge\theta^*$; otherwise it is bisected; an exact point evaluation $<\theta^*$
would abort. Results (`certify_U.out`): $\theta^*=0.8$: 788 boxes; $0.8004$: 1,525; **$0.80044648$: 84,063 boxes, all certified.**
`soundness_check.out`: 0 violations of $\text{lower(box)}\le V_U(\text{pt})$ for 3,000 random boxes × 5 random points.
**Certified: $0.80044648\le\theta_U$.** Upper bound: $V_U$ at the rational point $(\ell,\ell,h,h)$ near §5.4's optimum, evaluated exactly:
$\theta_U\le0.80044648971$.

### 5.4 The optimum, binding pair and cause
At the optimum both members are **single-level** ($t=\lambda$): $b$ at $\ell=1.17318$, $a$ at $h=1.53677$ . Tied terms
(`certify_U.out`): $B_3+\frac{2t_a-\lambda_b}4$ (free lattice, variables from the **higher** member $a$, window from $b$) and
$\min(C_b(P_2;K),C_a(K;P_2))$ = $C_b^{(1)}(P_2;K)$ (Prop-3.1 windows; Count 1 = lattice count with variables from the **lower**
member $b$, branch $\frac{\rho+\sigma-T}3$; Count 2 = Lemma C for $a$, slack at 0.784/0.871); $P_2/P_2$ ties as well (Count 2 by the
lattice instead of Lemma C gives the same value). Trivial terms slack ($0.426$, $0.325$). With $F=\frac1{2h}+\frac h2-\frac\ell4$ and
$G=\frac16(2\ell+\frac5{2\ell}+\frac1{2h})$: $F$ increases in $h$, decreases in $\ell$; $G$ decreases in $h$; the minimum of $\max(F,G)$ is on $F=G$,
and the Lagrange condition $F_\ell G_h=F_hG_\ell$ is $\ell^2=2(h^2-1)(4\ell^2-5)$, i.e. $\ell^2=\frac{10(h^2-1)}{8h^2-9}$; with $F=G$: $6h+\frac5h=7\ell+\frac5\ell$.
Moving off $t=\lambda$ costs: $\partial G/\partial t_b=(2-\frac5{2t_b^2})/6>0$ at $t_b>1.118$, and $F$ increases in $t_a$.
**Cause.** The binding constraint of [F] was "window top must stay below the variables' level" (Lemma C needs $D_2<P_k$; this gives $0.7762517$). The lattice count
tolerates a window top above the variables at rate $\frac13$: at the optimum the Prop-3.1 window top for $b$ is
$T_1=2\delta+\varepsilon=1.224>\ell=1.173$, so Lemma C is unusable for $b$ but the lattice still saves $\frac{2\ell-T_1}3=\delta$. What now binds is that
rate $\frac13$ (both in the free count from $a$, gain $\frac{2h-\ell}4$, and in Count 1), against the cofactor saving $\frac1{2\ell}$. The
diagonal $\lambda_b=\lambda_a$ does not bind.

## 6. Status of inputs
Theorem U uses: [W] (Lemmas 1.1, 1.3, 2.1 via Proposition 3.1, 4.1–4.2), [K] Lemmas 1 and 3 (with Estermann [E], as cited and
accepted there), [S] Lemmas 0 and 2 (with [Ψ] = CEP/Rankin, cited), [F] Lemmas A, C, F, F′ and the structure of §5: all refereed. The
lattice lemmas L, L′, R, A, M and Proposition 2 are proved in §2. **The short Kloosterman bound of C71 and the results built on it
(C72, C73) are not used**, as checked citation by citation in §§2–4; Estermann's bound enters only through Lemma C of [F].

## 7. Effectivity (analysis only; nothing here is claimed)
Partly effective. The lattice part is the friendliest piece of the toolset: Lemma L has small explicit constants and no exponential
sums; its only non-explicit factor is $\tau^*(q)=\max_{n\le15q^3}\tau(n)$ with $q=d^2\le e^{2(M+1)S}$, which at realistic $x$ is as
ruinous as the $\tau^k$ of [K] (worst-case divisor bounds lose $e^{O(\log q/\log\log q)}$); an effective version would average
$\tau(|g_f|)$ over the $O((MN)^{2/3}q^{-1/3})$ values $f$ (they are an arithmetic progression times $t_0$ plus a constant), and sum
$\tau(d)$ over $d$ instead of taking maxima. The game itself is explicit (17 closed-form terms) and the certificate is exact. What
is not explicit: (i) Lemma C (Estermann + Parseval) needs $k\ge1+\theta/\eta_1$ variables and carries $(2\tau(d))^k$; at the optimum
the $P_2/P_2$ pair ties with $P_2/K$, so near the binding pair Lemma C could be replaced by lattice counts, but elsewhere $K$ terms
(and the free $k$-prime terms of [F]) are used, so this is not a global removal (not checked); (ii) the $(3L)^{2k}$ profile classes are
$e^{o(S)}$ only asymptotically; (iii) [Ψ] enters through the CEP asymptotic (Lemma 0), whose effective replacement is Rankin's
bound ([W] §6) at every level used, losing $e^{O(u)}$, i.e. a recursion of explicit Ψ-bounds over all $(y,w)$ pairs of the case
analysis; (iv) the $o(1)$ margins ($\eta$, $x_0(k,M)$ in Lemma F\*) are not quantified. None of this is carried out here.
