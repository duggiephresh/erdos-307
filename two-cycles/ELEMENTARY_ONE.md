# An elementary density bound for 2-cycles: every constant below 1, with no exponential sums

Date 2026-11-28. Claim C75 (Theorem V). Status: REFEREED (two independent derivations; refereed in two passes). The review is
`../reviews/two-cycles-elementary-one/REVIEW.md`. Scripts and outputs: `../reviews/two-cycles-elementary-one/` (`lemma_check.py`,
`certify_V.py` with their `.out` files; the reviewers' tests are in the same folder).

The set counted, $\{n:n''=n\ne n'\}$, is conjecturally empty (it is the set of members of prime solutions of Erdős #307), so this is an
upper bound for a set believed to be empty. It does not decide #307.

**What is and is not used.** No exponential sum is used: no Kloosterman, Estermann or Weil bound, neither the short Kloosterman bound
of C71 nor Estermann's classical bound. The analytic inputs are the divisor bound and Rankin's upper bound for smooth numbers.
The new ingredient is a box count for the congruence $Cxy\equiv x+y\pmod q$, for any modulus $q$ with $\gcd(C,q)=1$ and unequal
side lengths (Lemma 1); it extends Cilleruelo–Garaev (Geom. Funct. Anal. 21 (2011), 892–904, Thm. 1(4), after Heath-Brown, for prime
$q$) to arbitrary modulus. It is combined with the congruence modulo $d^2$ of [K] Lemma 1 for the two largest primes of a member, the
smooth cofactor of [S], and the free and restricted windows of [F], the divisor being taken in $a^*=a/\gcd(a,m')$ ([L] Lemma A and
Lemma F\*), so that the constant $C$ is a unit. The value of the resulting option set is exactly $1$ (lower bound proved by hand),
and an exact-rational computation confirms $V\ge1-10^{-5}$.

**No effective claim is made.** The inputs are explicit apart from the divisor bound and the $\Psi$ estimate; no effective version has
been verified.

Notation as in [L], [F], [S]: $L=\log x$, $\log_2=\log\log$ (never base 2), $S=\sqrt{L\log_2x}$; $s(y)=\frac1{2y}$; the level of a
dyadic $P=2^i$ is $\log P/S$; "saving $v$" means a bound $x\,e^{-(v+o(1))S}$; $\Psi(y,w)=\#\{n\le y:P^+(n)\le w\}$; $\mathcal C(x)$ =
2-cycles $\{a,b\}$, $b<a$, $b\le x$, $N(x)\le2\#\mathcal C(x)$, $\sigma(b)\le X=e^{o(S)}$, $a\le Xx$ ([W] §4). $\tau$ = divisor function,
$\tau^*(Y)=\max_{1\le n\le Y}\tau(n)$. For a unit $C$ mod $q$, $\bar C$ is its inverse. Here [W] is `WINDOW.md`, [K] is `SUBEXP.md`,
[S] is `SMOOTH_COFACTORS.md`, [F] is `FREE_WINDOWS.md`, [L] is `LATTICE.md` (C74).

## 0. Results

**Lemma 1 (common-corner hyperbola count; any modulus).** Let $q\ge4$, $C\in\mathbb Z$ with $\gcd(C,q)=1$, $K\in\mathbb Z$, and integers
$M_1\ge M_2\ge1$. Then
$$J:=\#\{(x,y):K<x\le K+M_1,\ K<y\le K+M_2,\ Cxy\equiv x+y\ (\mathrm{mod}\ q)\}\ \le\ 2\tau^*(4q^2M_1^2)\Bigl(1+2\sqrt2\,\frac{M_1M_2^{1/2}}{q^{1/2}}+\frac{M_1M_2}{q}\Bigr).$$
No other condition (any position $K$, any sizes; no primality). Also $J\le M_2(M_1/q+1)$ (trivial). Consequently, for all $M_1\ge M_2$:
$J\le2\tau^*(4q^6)\bigl(1+3M_1M_2^{1/2}q^{-1/2}+M_1M_2/q\bigr)$, a genuine $q^{o(1)}$ loss. Subsets (dyadic ranges inside the box,
$\gcd(xy,q)=1$) obey the same bound. With $K=0$: the reciprocal-sum congruence $\bar n_1+\bar n_2\equiv C$ for $n_i\in[1,X_i]$.

**Lemma 1′ (any $C$; the $(s,t)$-lattice route; not used below).** Let $q\ge1$, $C\in\mathbb Z$, $g=\gcd(C,q)$, $q'=q/g$, $1\le X_2\le X_1$. Then
$$\#\{(n_1,n_2)\in[1,X_1]\times[1,X_2]:Cn_1n_2\equiv n_1+n_2\ (q)\}\le2\tau^*(9q^2X_1^2)\Bigl(1+2\sqrt2\frac{X_1X_2^{1/2}}{q^{1/2}}+\frac{2X_1X_2}{q'}\Bigr)+\frac{X_1+X_2}q+2 .$$
In particular, if $q'\ge X_2$: the count is $\ll\tau^*(9q^2X_1^2)\,(1+X_1X_2^{1/2}q'^{-1/2})$.

**Theorem V.** For every $\theta<1$: $N(x)\le x\exp\bigl(-(\theta+o(1))\sqrt{\log x\log_2x}\bigr)$.
Inputs (§6): [W] (Lemma 1.1, Lemmas 1.2/1.3, Proposition 3.1, Lemmas 4.1/4.2, §4); [K] Lemma 1 with $k=2$ (the congruence only);
[S] Lemma 0 (the upper bound for $\Psi$; Rankin suffices) and Lemma 2; [F] Lemmas F and F′; [L] Lemma A and Lemma F\*; and Lemma 1 above.
**Not used:** Estermann or Weil ([K] Lemma 3, Lemma C of [F]), the short Kloosterman bound of C71, and [L]'s Lemmas L, R, M and
Proposition 2. So Theorem V is free of every exponential-sum bound.

**Proposition 4 (value).** The option set of §4 has game value exactly $\theta_V=1$: the inequality $V\ge1$ is the identity
$s(t)+\frac t2-1=\frac{(t-1)^2}{2t}$ plus a two-case split (§5, by hand); `certify_V.py` re-checks it in exact rationals and by
branch and bound ($V\ge1-10^{-5}$ on $[\frac12,10]^2$, 8,913 boxes); $V=1$ at $t_a=t_b=1$, exactly.

## 1. Lemma 1 (proof)

Let $A\equiv\bar C$ (mod $q$). For any integers $x,y$: $Cxy\equiv x+y\iff xy-Ax-Ay\equiv0\iff(x-A)(y-A)\equiv A^2$ (mod $q$) (multiply by
$A$, resp. $C$). In particular every solution has $x-A$ and $y-A$ units mod $q$ (their product is the unit $A^2$).
**Trivial bound.** Fix $y$; then $(Cy-1)x\equiv y$. If $h=\gcd(Cy-1,q)$, solvability needs $h\mid y$, and $h\mid\gcd(Cy-1,y)=1$; so
$x$ is unique mod $q$ and there are $\le M_1/q+1$ values. Hence $J\le M_2(M_1/q+1)$. (This holds for every $C$, unit or not.)
**Main bound.** Write $x=K+x_1$, $y=K+y_1$, $x_1\in[1,M_1]$, $y_1\in[1,M_2]$, $L'=K-A$. Then $(L'+x_1)(L'+y_1)\equiv A^2$, i.e.
$$x_1y_1+L'(x_1+y_1)\equiv b:=A^2-L'^2\pmod q.$$
Let $T_0=\bigl((M_1+M_2)q/(M_1M_2)\bigr)^{1/2}$ and $T=\lceil T_0\rceil$. As $(M_1+M_2)/(M_1M_2)\le2$, $T\le\lceil\sqrt{2q}\rceil<q$ for $q\ge4$.
*Dirichlet step.* Of the $T+1$ numbers $\{tL'/q\}$, $0\le t\le T$, two lie in one of $T$ intervals of length $1/T$: there are $t\in[1,T]$
and $u_0\equiv tL'$ (mod $q$) with $|u_0|\le q/T$. Multiplying by $t$: $tx_1y_1+u_0(x_1+y_1)\equiv tb$ (mod $q$). Fix $b_0\equiv tb$; then
$$tx_1y_1+u_0(x_1+y_1)=b_0+zq\quad(z\in\mathbb Z),\qquad\text{equivalently}\qquad(tx_1+u_0)(ty_1+u_0)=n_z:=t(b_0+zq)+u_0^2.$$
*Number of $z$.* The left side of the first equation ranges over an interval of length $<TM_1M_2+(q/T)(M_1+M_2)$, so at most
$1+TM_1M_2/q+(M_1+M_2)/T$ values of $z$ occur. With $T_0\le T\le T_0+1$ and $T_0M_1M_2/q=(M_1+M_2)/T_0=((M_1+M_2)M_1M_2/q)^{1/2}\le\sqrt2M_1M_2^{1/2}q^{-1/2}$:
$\#z\le1+2\sqrt2M_1M_2^{1/2}q^{-1/2}+M_1M_2/q$.
*$n_z\ne0$.* If $tx_1+u_0=0$ for a solution, then $0\equiv tx_1+tL'=t(x-A)$ (mod $q$); $x-A$ is a unit, so $q\mid t$, impossible as
$1\le t<q$. Same for $ty_1+u_0$. So $n_z\ne0$ whenever the fibre is non-empty.
*Fibre.* For fixed $z$ the factor $u=tx_1+u_0$ is a signed divisor of $n_z$ and determines $x_1=(u-u_0)/t$, and then $y_1$; so the
fibre has $\le2\tau(|n_z|)$ points, and $|n_z|\le(TM_1+q/T)^2\le(qM_1+q)^2\le4q^2M_1^2$.
Multiplying: $J\le2\tau^*(4q^2M_1^2)\,\#z$. **Consequence:** if $M_1\ge q^2$ use the trivial bound, $J\le2M_1M_2/q$; otherwise
$4q^2M_1^2\le4q^6$. $\square$

*Remarks.* (i) This is the Cilleruelo–Garaev proof of their bound (4) (§7) with three changes: composite $q$ (the only place primality
could enter is $n_z\neq0$, and there "unit" replaces "non-zero"), unequal side lengths with a **common corner** $K$ (their $K=L$),
and explicit constants. (ii) In lattice language: $\{(u,t):u\equiv tL'\}$ is a lattice of covolume $q$; the Dirichlet vector $(u_0,t)$ is a
Minkowski vector in the box $|u|\le q/T$, $|t|\le T$, with $t\ne0$ automatic because $t\equiv0$ forces $u\equiv0$. (iii) The common corner
is exactly what the 2-cycle needs: with $K=0$ the box $[1,X_1]\times[1,X_2]$ contains both dyadic ranges, and the shift $-A$ is the same
for both variables whatever $A$ is. Different corners (different shifts) give only the off-diagonal exponent $4/3$ (Lemma L of [L]).
(iv) Tests (`lemma_check.out` Parts A, B, E): exhaustive $q\le40$, all $C$, all $1\le X_2\le X_1\le48$ (964,320 cases), and 5,000 proof
replays (moduli to 15,000, half of them squares $d^2$, random corners $K$): 0 violations of the bound, of $n_z\neq0$, of the $\#z$ bound
and of the fibre bound. The constant-free ratio $J/(1+M_1M_2^{1/2}q^{-1/2}+M_1M_2/q)$ is at most $1.405$ for general corners (exhaustive
over every corner for $q\le36$, $M_1\le60$; `reviews/two-cycles-elementary-one/ref_lemma1.out`).

## 2. Lemma 1′ (the $(s,t)$-lattice route; any $C$)

Not used in the proof of Theorem V; it is recorded because it removes the unit hypothesis at some cost. Put $s=n_1+n_2\in[2,X_1+X_2]$,
$t=n_1n_2\in[1,X_1X_2]$. The condition is $s\equiv Ct$ (mod $q$): the point $(s,t)$ lies in the lattice
$\Lambda=\{(s,t):s\equiv Ct\}$, of index exactly $q$ for **every** $C$ (the map $(s,t)\mapsto s-Ct$ onto $\mathbb Z/q$ is onto); $g=\gcd(C,q)$
enters only through the vertical vectors of $\Lambda$, which are the multiples of $(0,q')$.
For $v=(\sigma,\tau)\in\Lambda$ put $\ell_v(s,t)=\tau s-\sigma t$. For $w\in\Lambda$, $\ell_v(w)=\pm\det(v,w)\in q\mathbb Z$ (any two vectors of a
lattice of covolume $q$ span a parallelogram of area divisible by $q$), so on $\Lambda$, $\ell_v$ takes values in $q\mathbb Z$, and the points
of the box lie on at most $1+(2|\tau|X_1+|\sigma|X_1X_2)/q$ lines $\ell_v=c$. (No primitivity of $v$ is needed, and dividing $v$ by
$\gcd(\sigma,\tau)$ is invalid, because $v/\gcd$ need not lie in $\Lambda$.)
*Choice of $v$.* Minkowski: for $S_0T_0=q$ the box $|\sigma|\le S_0$, $|\tau|\le T_0$ contains $v\ne0$ in $\Lambda$. Regime 1, $qX_2/2<q'^2$:
$T_0=(qX_2/2)^{1/2}<q'$, so $\sigma\ne0$; lines $\le1+2\sqrt2X_1X_2^{1/2}q^{-1/2}$. Regime 2, $qX_2/2\ge q'^2$: $T_0=q'-\frac12$, $S_0=q/T_0\le2g$,
$\sigma\ne0$ again; lines $\le1+2X_1/g+2X_1X_2/q'$, and $1/g\le(X_2/2q)^{1/2}$ in this regime, so $2X_1/g\le\sqrt2X_1X_2^{1/2}q^{-1/2}$.
*On a line* $\tau s-\sigma t=c$ with $\sigma\ne0$: $(\sigma n_1-\tau)(\sigma n_2-\tau)=\tau^2-\sigma c=:N_c$, $|N_c|\le(2qX_1+q)^2\le9q^2X_1^2$.
If $N_c\ne0$: $\le2\tau(|N_c|)$ ordered pairs. If $N_c=0$ ($\le1$ line): $n_1$ or $n_2$ equals $\tau/\sigma$, and the other is then unique mod $q$
(trivial bound of §1): $\le(X_1+X_2)/q+2$ pairs. Summing gives Lemma 1′. $\square$
For **unit** $C$ the degenerate line is empty (as $n_z\ne0$ in §1) and Regime 2 is not needed ($X_2\ge2q$ is covered by the trivial bound),
which recovers Lemma 1 with $K=0$. For $g>1$ the method loses $X_1X_2/q'=gX_1X_2/q$ in Regime 2; the true density is still $1/q$, and
the tests find $N\le1.29(1+X_1X_2^{1/2}q^{-1/2}+X_1X_2/q)$ for all $g>1$ cases tried, so the $q$-form is probably true for every $C$, but it is
not proved here and not needed (§3).

## 3. The count

**Proposition P (two-variable count).** Let $P_1\ge P_2\ge P_3\ge1$ be dyadic; consider the cycles in $\mathcal C(x)$ whose $b$ is non-H
(all primes $<2e^{MS}$) with top three primes $p_i\in(P_i,2P_i]$, whose $a$ is non-H with third prime $\le2R_3$, and let
$1\le D_1\le e^{(M+1)S}$ be an integer, $D_2=2R_3D_1$. For $x\ge x_0(M)$ their number is at most
$$\Psi(W,2P_3)\cdot2\tau^*(4D_2^4(2P_1)^2)\Bigl(D_2+4\sqrt2\,P_1P_2^{1/2}(1+\log D_2)+\frac{2P_1P_2}{D_1}\Bigr),\qquad W=\frac x{P_1P_2}.$$
The mirror (variables $r_1,r_2$ of $a$, window on $b^*$, $W=Xx/(R_1R_2)$, window ratio $2P_3$) is identical.
*Proof.* $b=mp_1p_2$, $m\ge2$ (non-H and $b>\sqrt x$ give $\omega(b)\ge3$), $P^+(m)=p_3\le2P_3$, $m\le W$: at most $\Psi(W,2P_3)$ values of $m$; the
cycle determines $(m,p_1,p_2)$. By [L] Lemma F\* ($k=3$; its proof works for every fixed $k\ge3$ and $M$; it needs both members non-H)
$a^*=a/\gcd(a,m')$ has a divisor $d\in(D_1,D_2]$. By [L] Lemma A, $\gcd(a^*,m')=1$. By [K] Lemma 1 ($k=2$),
$\bar p_1+\bar p_2\equiv C_d(m)$ (mod $d^2$), and $\gcd(d,C_d(m))=\gcd(d,m')=1$ ([L] §2, "Congruence and degeneracy"; $\ell\nmid m$ for
$\ell\mid d\mid a$). So $C=C_d(m)$ is a unit mod $q=d^2\ge4$ and $Cp_1p_2\equiv p_1+p_2$. Lemma 1 with $K=P_2$, $M_1=2P_1-P_2\le2P_1$, $M_2=P_2$
counts the pairs $(p_1,p_2)$ for this $(m,d)$: $\le2\tau^*(1+2\sqrt2\cdot2P_1P_2^{1/2}/d+2P_1P_2/d^2)$. Sum over $D_1<d\le D_2$ ($\sum 1/d\le1+\log D_2$,
$\sum_{d>D_1}d^{-2}\le1/D_1$) and over $m$. $\square$
*Which windows.* There is no coupling between window and variables except through the last term: the fibre total per $m$ is
$\ll e^{o(S)}P_1P_2^{1/2}$ for **any** window $(D_1,D_2]\subset(P_2^{1/2},P_1P_2^{1/2}]$, of any ratio up to $P_1$. The window used is the
restricted free window of [F], passed to $a^*$ ([L] Lemma F\*), of ratio $2R_3$ = the other member's third prime; this is where the
non-unit $C_d(m)$ disappears (every $d\mid a^*$ has $\gcd(d,m')=1$). The gap-proposition windows are not used.
**Saving.** With levels $y_1\ge y_2\ge t_b$ of $P_1,P_2,P_3$, $t_a$ of $R_3$, $D_1=\lceil e^{\gamma S}\rceil$ ($0<\gamma\le M+1$): $\log W=L+O(S)$, Lemma 0 of [S]
(level $t_b\in[\ell_0-0.1,M]$) gives $P_1P_2\Psi(W,2P_3)\le x\,e^{-(s(t_b)+o(1))S}$, and $\tau^*=e^{o(S)}$ ($\log(D_2^4P_1^2)\ll S$). So
$$\text{LAT2}_b:\quad s(t_b)+\min\bigl(\gamma,\ \tfrac{y_2}2,\ y_1+y_2-\gamma-t_a\bigr),\qquad\sup_\gamma=s(t_b)+\min\bigl(\tfrac{y_2}2,\tfrac{y_1+y_2-t_a}2\bigr).$$
At reduced profiles ($y_1=y_2=t_b$) and $t_a\le t_b$ this is $s(t_b)+\frac{t_b}2=\frac1{2t_b}+\frac{t_b}2$; in general it is
$\ge\frac{y_2}2+\frac1{2t_b}\ge\frac{t_b}2+\frac1{2t_b}\ge1$ when $t_a\le y_1$.

## 4. Proof of Theorem V

Fix $\theta\in(\frac12,1)$, $\eta=(1-\theta)/4$, $\ell_0=\frac1{2\theta}$, $M=10$, $k=3$. Discard $b\le\sqrt x$. A member $n$ is **H** if $P_1(n)\ge e^{MS}$,
else non-H (all primes $<2e^{MS}$; $\omega(n)\ge3$; $P_1P_2P_3\le8e^{3MS}$). Descriptor: $P_1$ (H) or the dyadic triple $(P_1,P_2,P_3)$ of the
top three primes (non-H). Class = (descriptor of $b$, descriptor of $a$): at most $(L/\log2+2)^6=e^{o(S)}$ classes, each cycle in exactly one.
For non-H $b$: levels $y_1\ge y_2\ge t_b$; for non-H $a$: $\mu_1\ge\mu_2\ge t_a$ (all $<M$).

**Trivial count (T3).** A non-H member with third-prime level $t$ determines the cycle, and the number of such members in the class is
$\le4P_1P_2\Psi(N_n/(P_1P_2),2P_3)$ ($N_b=x$, $N_a=Xx$). If $t\le\ell_0$: Lemma 0 of [S] (if $t\ge\ell_0-0.1$) or monotonicity of $\Psi$ in $w$
gives saving $\ge\min(s(t),s(\ell_0-0.1))\ge\theta$.

**Case 1: both non-H.** By symmetry of the argument assume $t_a\le t_b$ (else exchange the roles with the mirror of Proposition P).
If $t_b\le\ell_0$: (T3) for $b$. Otherwise $\gamma:=\theta-s(t_b)\in(0,\theta)$, $D_1=\lceil e^{\gamma S}\rceil$, $D_2=2R_3D_1\le e^{(\gamma+t_a)S+O(1)}$.
Proposition P: the class is
$$\le e^{o(S)}x\bigl(e^{-(s(t_b)+\gamma)S}+e^{-(s(t_b)+y_2/2)S}+e^{-(s(t_b)+y_1+y_2-\gamma-t_a)S}\bigr).$$
Exponents: $s(t_b)+\gamma=\theta$; $s(t_b)+\frac{y_2}2-\theta\ge s(t_b)+\frac{t_b}2-\theta=\frac{(t_b-1)^2}{2t_b}+1-\theta\ge4\eta$;
$s(t_b)+y_1+y_2-\gamma-t_a-\theta=2s(t_b)+y_1+y_2-t_a-2\theta\ge\frac1{t_b}+t_b-2\theta\ge2-2\theta=8\eta$ (using $y_1+y_2\ge2t_b$, $t_a\le t_b$).
Saving $\ge\theta$. (`certify_V.py` (5) re-checks these margins in exact rationals.) In the mirror case ($t_b<t_a$) the same with
$a,b$ exchanged: variables $r_1,r_2$, cofactor $\Psi(Xx/(R_1R_2),2R_3)$, window on $b^*$ of ratio $2P_3$ ([L] Lemma F\* with roles exchanged).

**Case 2: $b$ H, $a$ non-H** (as in [F] §5, but with the one-prime counts of [W] in both branches, so Lemma C of [F] is not needed). Let $\mu=t_a$.
(i) $\mu\le M-2\theta-\eta$: Lemma F′ of [F] for $a$ ($k=3$): every cycle has a divisor of $a$ in $(D_1,2R_3D_1]$, $D_1=\lceil e^{\theta S}\rceil$; [W] Lemma 4.1
with $p=P^+(b)\in(P,2P]$, $P\ge e^{MS}/2$: $\le x/D_1+2xR_3D_1/P$, saving $\min(\theta,M-\mu-\theta)\ge\theta$.
(ii) $\mu>M-2\theta-\eta$: [S] Lemma 2 windows with $D_1=E_1=\lceil e^{\theta S}\rceil$ ($D_2,E_2\le e^{3\theta S+o(S)}$; $a>\sqrt x>D_1$). Count 1 ([W] Lemma 4.1):
saving $\min(\theta,M-3\theta-o(1))=\theta$. Count 2 ([W] Lemma 4.2 with $r=P^+(a)$, level $\mu_1\ge\mu$): saving $\min(\theta,\mu-3\theta-o(1))=\theta$,
since $\mu-3\theta>M-5\theta-\eta\ge\theta+\eta$ for $M=10$.
**Case 2′** ($a$ H, $b$ non-H): the mirror (Lemma F′ for $b$, [W] Lemma 4.2 with $r=P^+(a)$, $R\ge e^{MS}/2$; branch (ii) with Count 1 by [W] Lemma 4.1 at
$b$'s top prime, level $\ge t_b>M-2\theta-\eta$). **Case 3: both H:** [S] Lemma 2 with $\delta=\varepsilon=\theta$, [W] Lemmas 4.1/4.2: $\min(\theta,M-3\theta)=\theta$.

**Uniformity and conclusion.** Lemma 0 of [S] is applied only at levels in $[\ell_0-0.1,M]$ with $\log y=L+O(S)$; every other factor ($X$, $K$ of
[S] Lemma 2, $\tau^*$, $1+\log D_2$, ceilings, the number of classes) is $e^{o(S)}$ uniformly; the windows depend only on the class. So
$\#\mathcal C(x)\le\sqrt x+e^{o(S)}x\,e^{-(\theta+o(1))S}$ for every $\theta<1$; a diagonal choice gives Theorem V. $\blacksquare$

*On the size of the modulus.* Lemma 1 is applied only in Case 1, where $b$ is non-H, so $P_1\le2e^{10S}$ and $d\le D_2\le e^{O(S)}$; the range
$4D_2^4(2P_1)^2=e^{O(S)}$ and $\tau^*=\exp(O(S/\log S))=e^{o(S)}$. (A version of the argument that lets $P_1$ be as large as a power of $x$ would first
reduce the box modulo $d^2$ before lifting; it is not needed here.)

## 5. The game and its value

Profiles: per non-H member the levels $(t,y_2,y_1)$ of its top three primes; H members never enter (Cases 2, 3 save $\ge\theta$ for every
$\theta<1$ with $M=10$). Options: TRIV$_n=s(t_n)$; LAT2$_b=s(t_b)+\max(0,\min(\frac{y_{2,b}}2,\frac{y_{1,b}+y_{2,b}-t_a}2))$; LAT2$_a$ the mirror.
$V=\max$ of the four. LAT2 is non-decreasing in $y_1,y_2$, so $\inf V=\inf V_{\rm red}$, $V_{\rm red}(t_b,t_a)=V(t_b,t_b,t_b;t_a,t_a,t_a)$.
**Value.** If $t_a\le t_b$ then $\frac{2t_b-t_a}2\ge\frac{t_b}2$ and LAT2$_b=s(t_b)+\frac{t_b}2=1+\frac{(t_b-1)^2}{2t_b}\ge1$; if $t_b<t_a$, the same for LAT2$_a$.
So $V\ge1$ everywhere, with equality iff ($t_b=1\ge t_a\ge\frac12$) or the mirror: the minimiser is the segment of single-level $b$ at level 1
against any $a$ of third-prime level in $[\frac12,1]$. At $(1,1)$: TRIV $=\frac12$, LAT2 $=1$. **$\theta_V=1$ exactly.**
`certify_V.out`: (1) reduction, 20,000 rational profiles, 0 violations; (2) branch and bound $V_{\rm red}\ge1-10^{-5}$ on $[\frac12,10]^2$, 8,913 boxes, 3,133
leaves $\ge1$ exactly (a box certificate cannot reach exactly 1 because the minimum is attained on a segment); (3) $V_{\rm red}(1,1)=1$;
(4) identity and case split at 20,000 rational points; (5) proof margins. (The certified threshold is $1-10^{-5}$.)
**What binds.** The diagonal exponent of Cilleruelo–Garaev: the fibre saving is $y_2/2$ (from $\sum_dP_1P_2^{1/2}/d$), against the cofactor saving $\frac1{2t}$; at $t=1$
both are $\frac12$. Nothing else binds: windows, non-unit $C$, H members, few large primes are all slack or handled exactly. To pass 1 one needs a per-$d$
fibre bound below $P_1P_2^{1/2}/d$ at $P_1\asymp P_2\asymp e^{S}$ (for instance the conjectural $M^2/q+M^{o(1)}$ of Cilleruelo–Garaev for $q=d^2$),
or a cofactor count beyond $\Psi$. The other options of [F] and [L] (the gap-proposition pairs and Lemma C of [F]) are all $\le1$ at $t_a=t_b=1$, so adding them does not raise the value.

## 6. Inputs (exact list) and what is avoided

| Input | Used for | Status |
|---|---|---|
| [W] Lemmas 1.1, 1.2, 1.3; §4 ($X$, $a\le Xx$) | cycle structure | refereed (C62) |
| [W] Proposition 3.1 via [S] Lemma 2; [W] Lemmas 4.1/4.2 | Cases 2, 2′, 3 only | refereed |
| [K] Lemma 1, $k=2$ (the congruence; elementary) | Proposition P | refereed (C61) |
| [S] Lemma 0 (the upper bound for $\Psi$ = Rankin) | all cofactor counts | refereed (C67) |
| [F] Lemmas F, F′ (free / restricted window) | Cases 1, 2 | refereed (C69, C70) |
| [L] Lemma A ($a^*$, $m\ge2$), Lemma F\* ($k=3$, $M=10$) | Case 1 | refereed (C74) |
| Lemma 1 (§1) | Proposition P | new here; refereed in this review |

Avoided: [K] Lemma 3 and Lemma C of [F] (Estermann/Weil), the short Kloosterman bound of C71, [L] Lemmas L, R, M and Proposition 2. The 2-cycle part uses no
exponential sums at all; the only analytic inputs are Rankin's bound for $\Psi$ and the divisor bound. Lemma 1′ is not used.
*Departures from the sources:* Lemma F\* of [L] is stated with $M=6$; its proof works for any fixed $M$ ($M=10$ here), with $x_0(k,M)$. The Case 2 branch (ii) of [F]
used Lemma C; with $M=10$ the one-prime count of [W] Lemma 4.2 suffices ($\mu-3\theta\ge\theta+\eta$).

## 7. Comparison with Cilleruelo–Garaev

Cilleruelo–Garaev (arXiv 1007.1526), Theorem 1: for a prime $p$, $\gcd(\lambda,p)=1$, $1\le M\le p$, $I_2(M;K,L)=\#\{xy\equiv\lambda,\ x\in[K+1,K+M],\ y\in[L+1,L+M]\}$ satisfies
(3) $I_2<M^{4/3+o(1)}p^{-1/3}+M^{o(1)}$, and (4) **when $K=L$**, $I_2(M;L,L)<M^{3/2+o(1)}p^{-1/2}+M^{o(1)}$. Their proof (after Heath-Brown):
pigeonhole $tK\equiv u_0$, $tL\equiv v_0$, $t\le T^2$ (one $t\le T$ when $K=L$), lift to $(tx+u_0)(ty+v_0)=n_z$, divisor bound per $z$; $n_z=0$ fixes a
variable "since $\lambda\not\equiv0$". So "diagonal position" means **equal shifts**, at any position $L$.
Relation: Lemma 1 is their (4) for composite $q$, with unequal side lengths and a common corner, with explicit constants. Through $(x-A)(y-A)\equiv A^2$ the
reciprocal-sum congruence IS their product congruence with $\lambda=A^2$ and both shifts $-A$ (corner $K=0$), which is why the near-origin box makes the
symmetric-function trick exact. The $(s,t)$-lattice of §2 is the same argument in the coordinates $(n_1+n_2,n_1n_2)$; Dirichlet in one variable is Minkowski in the
two-dimensional lattice. Their (2) (incomplete Kloosterman sums) and (3) are not used. No novelty is claimed for the lemma beyond the composite-modulus check;
novelty against the literature was not checked. The content is its use in the 2-cycle count.

**Comparison with the amicable-number bounds.** The shape $\sqrt{\log x\log_2x}$ is stronger than Pomerance's 2015 amicable bound
$x/\exp((\frac12+o(1))\sqrt{\log x\log_3x})$ (a different problem; not an improvement of his theorem). Pollack (arXiv 2610.05661, 2026) has the far stronger amicable bound
$x\exp(-(\frac12+o(1))\log x\log_3x/\log_2x)$, whose method does not transfer to 2-cycles, because the logarithmic derivative $n'/n$ is additive, not multiplicative like $\sigma(n)/n$.
Nothing here beats the amicable state of the art.

## 8. Three variables: an obstruction, no gain

For $b=m\,p_1p_2p_3$ and $d\mid a$: $\sum\bar p_i\equiv C_d(m)$, i.e. $e_2\equiv Ce_3$ (mod $q$) with $e_2=\sum p_ip_j$, $e_3=p_1p_2p_3$: **linear in
$(e_2,e_3)$ only; $e_1$ does not occur**. On a line $\tau e_2-\sigma e_3=c$, with $u_i=\sigma p_i-\tau$: $u_1u_2u_3-\tau^2(u_1+u_2+u_3)=2\tau^3-\sigma^2c$, a cubic surface; each slice
$u_3=$ const is a hyperbola, so a line carries $\le X_3\cdot2\tau^*$ points. The box for $(e_2,e_3)$ has sides $\asymp X_1X_2$ and $X_1X_2X_3$, area $\asymp X_1^2X_2^2X_3$; the lattice has covolume $q=d^2$; the
optimal line family has $\asymp1+X_1X_2X_3^{1/2}/d$ lines. The two-variable count (fix $p_3$, which is in the cofactor, apply Lemma 1 to $(p_1,p_2)$ with $C-\bar p_3$) gives $X_3(1+X_1X_2^{1/2}/d)$ per $d$.
Since $X_1X_2X_3^{1/2}\ge X_3\cdot X_1X_2^{1/2}\iff X_2\ge X_3$, which always holds, the number of lines alone is at least the two-variable bound: any "lines times points per line"
argument in three variables is capped by the two-variable saving, and the value stays 1 for this family of methods. A gain would need a congruence that is genuinely three-dimensional
(involving $e_1$), or a per-$d$ bound
$\#\{(p_1,p_2)\in(P_1,2P_1]\times(P_2,2P_2]:Cp_1p_2\equiv p_1+p_2\ (d^2)\}\ll d^{o(1)}(P_1P_2/d^2+P_1P_2^{1/2-\kappa}/d+1)$, $\kappa>0$, at
$P_1\asymp P_2\asymp e^S$ (equivalently an improvement of the exponent in (4) above); neither is proved here.

## 9. Explicitness (analysis only; nothing is claimed)

The inputs are explicit apart from the divisor bound and the $\Psi$ estimate; no effective version has been verified, and no effective-number claim is made. Explicit: Lemma 1
($2$, $2\sqrt2$, $+1$, range $4q^2M_1^2$); $\sum_{d\le D}1/d\le1+\log D$; the window constants ($2R_3$, ceilings); $X(x)$ ([W] §6.1); $K=\log(Xx)/\log2$ in [S] Lemma 2; the number of classes
$\le(L/\log2+2)^6$; the threshold $M=10$ and $k=3$; $x_0$ in Lemma F\* (the explicit inequality $\frac L2-((k+1)M+1)S-(k+1)\log2\ge\frac L3$); Lemma A ($a^*\ge a/(p_1+p_2)$).
Not explicit as written: the divisor bound $\tau^*(Y)$ (a worst-case bound loses $e^{O(\log q/\log\log q)}$, which should be replaced by an average of $\tau(|n_z|)$ over $z$ and of $\tau$ over $d$);
Lemma 0 of [S] uses the asymptotic $(1+o(1))u\log u$, and an effective version would use Rankin's bound level by level, losing $e^{O(u)}$; the $o(1)$ margins ($\eta$ and the $e^{o(S)}$ factors) are not quantified.
There is no Lemma C, so no $(2\tau)^k$ factor and no large $k$: the proof uses only top-3 profiles.
