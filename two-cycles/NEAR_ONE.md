# Density bounds for 2-cycles with every constant below 1

Date 2026-11-28. Claims C72 (Theorem T, constant $\sqrt{2/3}$) and C73 (Theorem S‴, every constant below 1). Status: REFEREED (Theorem T in two passes, Theorem S‴ in two independent full passes; the reviews are in
`../reviews/two-cycles-near-one/`). The reviews found no gap; they list cosmetic points only.

The set counted, $\{n:n''=n\ne n'\}$, is conjecturally empty (it is the set of members of prime solutions of Erdős #307), so these are upper bounds for a set believed to be empty. They do not decide #307.

**Both results are wholly ineffective.** They are asymptotic statements: the number $k$ of variables in the counts grows like $2^{O(1/(1-c))}$ (about $2^{7054}$ at $c=0.9$), so neither the $o(1)$ nor the range of $x$ is
anywhere near computable. The constant $1$ is the natural limit of the method (the cost $\frac1{2y}$ of the classes of members built from primes near $e^{yS}$ meets the smoothness ceiling $\frac y2$ at $y=1$).

Both rest on the bound for short Kloosterman sums to cube-free moduli of `../kloosterman/CUBEFREE.md` (C71), through Lemma 3′ below, so their status is no better than that of C71 and of the
Weil-type input quoted there from a secondary source.

Notation as in [S] (`SMOOTH_COFACTORS.md`) and `FREE_WINDOWS.md`: $\ell,p,q,r$ primes; $P^+(n)$ the largest prime factor; $\omega,\tau$ as usual; $\log_2=\log\log$, $\log_3=\log\log\log$ (never a base-2 logarithm; dyadic counts are
written with $\log2$); $\Psi(y,w)=\#\{n\le y:P^+(n)\le w\}$; for squarefree $n$, $\sigma(n)=\sum_{\ell\mid n}1/\ell$; $N(x)=\#\{n\le x:n''=n\ne n'\}$; $L=\log x$, $S=\sqrt{L\log_2x}$. [W] is `WINDOW.md`, [K] is `SUBEXP.md`,
[S] is `SMOOTH_COFACTORS.md`, [F] is `FREE_WINDOWS.md`, [Q] is `../kloosterman/CUBEFREE.md`.
$\mathcal C(x)$ is the set of 2-cycles $\{a,b\}$ with $b<a$, $b\le x$; $N(x)\le2\#\mathcal C(x)$; $\sigma(b)\le X=X(x)\ll\log_3x$ and $a\le Xx$ ([W] §4). "Saving $s$" for a set of cycles means its size is
$\le x\,e^{-(s+o(1))S}$, with $o(1)$ uniform in the stated parameters. The *level* of a dyadic number $P=2^i$ is $\log P/S$.

## 0. Statements

**Theorem T (C72).** For every $c<\sqrt{2/3}$, $N(x)\le x\exp\bigl(-(c+o(1))\sqrt{\log x\log_2x}\bigr)$ as $x\to\infty$.

**Theorem S‴ (C73).** For every $c<1$, $N(x)\le x\exp\bigl(-(c+o(1))\sqrt{\log x\log_2x}\bigr)$ as $x\to\infty$.

($\sqrt{2/3}=0.8165$. In the normalisation $c=\sqrt{\theta/2}$ these are $\theta=\frac43$ and $\theta=2$. The best earlier value is $0.7762517$ without the Kloosterman input of C71 (C70), $\frac23$ with the older count (C68).)
Theorem S‴ implies Theorem T; T is kept because its Case 5 uses only the Estermann-type count of [S] Lemma 5.1 on the diagonal, whereas S‴ needs the smoothness of the gap-proposition divisors (Lemma 3) there.

## 1. Inputs

| Input | Used for | Status |
|---|---|---|
| [W] Lemmas 1.1, 1.3, 2.1, Proposition 3.1, Lemmas 4.1–4.2, §4 | cycle structure; the congruence for one prime; the gap proposition; the one-prime counts; the setting $X$, $a\le Xx$ | refereed (C62, Lean for the window theorem) |
| [K] Lemmas 1, 2, 3 | the $k$-prime congruence; the pointwise bound for one incomplete sum (Case A of Corollary 4 of [Q]); the $k$-variable count | refereed (C61) |
| [S] Lemma 0 ($\Psi$ in the range used), Lemma 2 (asymmetric windows), Lemma 5.1 (restated as Lemma E) | the saving $\frac1{2\alpha}$; the windows; the $k$-variable count | refereed (C67, C68) |
| [F] Lemma F (free window), Lemma A (trivial profile count) | re-proved below as Lemmas 1 and 2 | refereed (C69, C70) |
| [Q] Corollary 4 | the sup-norm bound inside Lemma 3′ | refereed (C71) |
| Lemma 3′, Lemma 3, Lemma K (below) | the $k$-variable count with a smooth modulus; the smoothness of gap-proposition divisors | refereed (this note, C72–C73) |
| [Ψ] smooth numbers, Estermann [E], Weil–Bombieri [WB] | through [S] Lemma 0, [K] Lemma 2, [Q] | cited, standard, constants from secondary statements; robust |

## 2. The $k$-variable count with a smooth modulus (Lemma 3′)

**The input (Corollary 4 of [Q], regime of primes up to $N^{1-\varepsilon}$).** Fix $\eta\in(0,\frac12]$, $\varepsilon\in(0,1)$, put $k_0=\lceil4/(\eta\varepsilon)\rceil$ and $\delta^*=\eta\,2^{-k_0}/(k_0+2)$. Let $d$ be squarefree
with every prime factor $\le P^{1-\varepsilon}$, $P\ge d^{2\eta}$, and for $h\in\mathbb Z$ let $S(h)=\sum_{n\in(P,2P],\,(n,d)=1}e(h\,\bar n/d^2)$ ($\bar n$ mod $d^2$), $q_1=d^2/\gcd(h,d^2)$.
Then, uniformly in $h$, $|S(h)|\le P\,d^{o(1)}(q_1^{-1}+q_1^{-\delta^*})$ as $d\to\infty$, the $o(1)$ depending on $\eta,\varepsilon$. The exponent $2^{-1/\eta}$ of the other regime of [Q] Corollary 3 is **not** used.
The factor $q_\flat$ of [Q] Theorem 1 is inside the $d^{o(1)}$ (it is $O(1)$).

**Step 0 (uniform form).** For every $\nu>0$ there is $C_0=C_0(\eta,\varepsilon,\nu)$ such that, for every squarefree $d\ge1$, every $P\ge1$ with $P\ge d^{2\eta}$ and every prime of $d$ at most $P^{1-\varepsilon}$, and every $h$,
$$|S(h)|\le C_0\,P\,d^{\nu}\,(q_1^{-1}+q_1^{-\delta^*}).\tag{0}$$
*Proof.* [Q] Corollary 4 gives $d_0(\nu)$ with (0) for $C_0=1$ when $d\ge d_0$. Its proof uses three things beyond $d$ large: the factors $\tau(d)^2$ and $C_{k_0}(q_1)^{2^{-k_0}}$, which depend on $d$ only, and "$P\ge P_0(\varepsilon)$" in
Case B; enlarge $d_0$ so that $d\ge d_0$ forces $P\ge d^{2\eta}\ge P_0(\varepsilon)$. So the bound is uniform in $P$ and $h$. For $d<d_0$: $|S(h)|\le P\le d_0^2\,P\,q_1^{-1}$ because $q_1\le d^2<d_0^2$. Take $C_0=d_0^2$. $\square$


**Lemma 3′.** Fix $\eta\in(0,\frac12]$ and $\varepsilon\in(0,1)$; let $k_0,\delta^*$ be as in [Q] Corollary 4, and let $k$ be an
integer with
$$k\ \ge\ 2+\frac{1-\eta}{\delta^*}.\tag{K}$$
For every $\nu>0$ there is $C=C(\eta,\varepsilon,k,\nu)$ with the following property. Let $d\ge1$ be squarefree, $C^\flat\in\mathbb Z/d^2$,
$P_{\min}\ge1$, integers $P_1,\dots,P_k\ge P_{\min}$, $I_i=(P_i,2P_i]$, and suppose
- **(H1)** every prime factor of $d$ is $\le P_{\min}^{1-\varepsilon}$;
- **(H2)** $d^{2\eta}\le P_{\min}$.

Then
$$M:=\#\Bigl\{(n_1,\dots,n_k):\ n_i\in I_i,\ (n_i,d)=1,\ \sum_{i=1}^k\bar n_i\equiv C^\flat\ (\mathrm{mod}\ d^2)\Bigr\}\ \le\ C\,d^{\nu}\,\frac{P_1\cdots P_k}{d^2}.$$
The $n_i$ need not be prime or distinct; there is no upper restriction on the box sizes $P_i$ (only $P_i\ge P_{\min}$).
Explicitly one may take $C=4\cdot(2C_0(\eta,\varepsilon,\nu'))^{k-2}\cdot\sup_d3^{\omega(d)}d^{-\nu/2}$ with $\nu'=\nu/(2k)$.

*Remarks on the hypotheses.* (H1)–(H2) are exactly the hypotheses of [Q] Corollary 4 for every box simultaneously (since
$P_i\ge P_{\min}$). (K) is the only condition on $k$: any fixed $\delta^*>0$ suffices. Numerically $k$ is astronomical:
$\eta=\frac1{16}$, $\varepsilon=0.025$ give $k_0=2560$, $\delta^*\approx2^{-2560}/(16\cdot2562)$, $k\approx10^{775}$; $\eta=\frac1{22}$,
$\varepsilon=\frac1{12}$ give $k_0=1056$, $\delta^*\approx2^{-1071}$. Every statement using Lemma 3′ is therefore asymptotic only.

**Proof.**

*Orthogonality.* With $q=d^2$ and $S_i(h)=\sum_{n\in I_i,(n,d)=1}e(h\bar n/q)$,
$M=q^{-1}\sum_{h\bmod q}e(-hC^\flat/q)\prod_iS_i(h)$. Group the $h$ into classes by $t=t(h)=q/\gcd(h,q)$; $t$ runs over the
divisors of $q$ (squarefree, square and mixed $t$ all occur), class $t$ has $\varphi(t)$ elements, and $t=1$ is $h=0$. Hence
$$M\le\frac1q\sum_{t\mid q}\Bigl(\max_{h\in\text{class }t}\prod_{i\ge3}|S_i(h)|\Bigr)\sum_{h\in\text{class }t}|S_1(h)S_2(h)|.\tag{1}$$

*Sup-norm factors ($i\ge3$).* By (0) with $\nu'$ (applicable to each box by (H1), (H2), $P_i\ge P_{\min}$) and $t^{-1}\le t^{-\delta^*}$:
$|S_i(h)|\le2C_0P_id^{\nu'}t^{-\delta^*}$ for $h$ in class $t$. So the max in (1) is $\le(2C_0d^{\nu'})^{k-2}t^{-g}\prod_{i\ge3}P_i$ with
$g:=(k-2)\delta^*\ge1-\eta$ by (K).

*Parseval per class ($i=1,2$).* For $h$ in class $t$ write $h=(q/t)h'$ with $\gcd(h',t)=1$; then $S_i(h)=\sum_{n\in I_i,(n,d)=1}e(h'\bar n/t)$,
where $\bar n$ mod $q$ reduces to the inverse of $n$ mod $t$. Extending to all $h'$ mod $t$ and putting
$N_c=\#\{n\in I_i:(n,d)=1,\ \bar n\equiv c\ (\mathrm{mod}\ t)\}\le\#\{n\in I_i:n\equiv\bar c\ (t)\}\le P_i/t+1$, $\sum_cN_c\le P_i$:
$$\sum_{h\in\text{class }t}|S_i(h)|^2\le\sum_{h'\bmod t}\Bigl|\sum_cN_ce(h'c/t)\Bigr|^2=t\sum_cN_c^2\le t\,(P_i/t+1)P_i=P_i^2(1+t/P_i).$$
By Cauchy–Schwarz, $\sum_{\text{class }t}|S_1S_2|\le P_1P_2(1+\sqrt{t/P_1})(1+\sqrt{t/P_2})\le4P_1P_2\max(1,t/P_{\min})$.

*Assembly.* Inserting in (1):
$$M\le\frac{\prod_iP_i}{q}(2C_0d^{\nu'})^{k-2}\sum_{t\mid q}4\,t^{-g}\max(1,t/P_{\min}).$$
Each term is $\le4$: if $t\le P_{\min}$ it is $4t^{-g}\le4$; if $t>P_{\min}$ and $g\ge1$ it is $4t^{1-g}/P_{\min}\le4$; if $t>P_{\min}$ and
$1-\eta\le g<1$, then $t\le q=d^2\le P_{\min}^{1/\eta}$ by (H2), so $t^{1-g}\le P_{\min}^{(1-g)/\eta}\le P_{\min}$. The number of terms
is $\tau(q)=3^{\omega(d)}=d^{o(1)}$. Hence $M\le4\cdot3^{\omega(d)}(2C_0)^{k-2}d^{\nu(k-2)/(2k)}\prod P_i/d^2\le C\,d^\nu\prod P_i/d^2$. $\blacksquare$



## 3. Lemmas


**Lemma 1 (free window; Lemma F of [F], with its proof).** Let $n$ be squarefree, $T\ge2$, and let $n_T$ be the product of the primes
of $n$ that are $\le T$. For every real $D$ with $1\le D<n_T$, $n$ has a divisor $d$ in $(D,TD]$ with $d\mid n_T$ (so every prime
of $d$ is $\le T$).
*Proof.* Let $q_1<\dots<q_t$ be the primes of $n_T$, $\pi_j=q_1\cdots q_j$; $\pi_0=1\le D<\pi_t$. Take $j<t$ maximal with $\pi_j\le D$.
Then $D<\pi_{j+1}=\pi_jq_{j+1}\le TD$. $\square$


**Lemma 2 (trivial profile count; Lemma A of [F]).** Let $n\in\{a,b\}$, $N_b=x$, $N_a=Xx$, and $(P_1,\dots,P_k)$ dyadic. The
cycles of $\mathcal C(x)$ whose $n$ has its $k$ largest primes $q_1>\dots>q_k$ with $q_j\in(P_j,2P_j]$ number at most
$\prod_jP_j\cdot\Psi(N_n/\prod_jP_j,\,2P_k)$.
*Proof.* $n$ determines the cycle; $n=q_1\cdots q_km$ with $\le P_j$ choices of $q_j$, $m\le N_n/\prod P_j$ and every prime of $m$ below
$q_k\le2P_k$. $\square$


**Lemma 3 (the divisors of [W] Proposition 3.1 are smooth).** Let $\{a,b\}\in\mathcal C(x)$, $D_1,E_1\ge1$ integers, $D_1<a$, $T_a,T_b>1$,
$k_a\ge\#\{q\mid a:q>T_a\}$, $k_b\ge\#\{q\mid b:q>T_b\}$, $X\ge\sigma(b)$, and $Xk_a/T_a+k_b/T_b\le1/(D_1E_1)$. Then $a$ has a $T_a$-smooth
divisor in $(D_1,T_aD_1]$ or $b$ has a $T_b$-smooth divisor in $(E_1,T_bE_1]$. In particular (the choice of [S] Lemma 2 $T_a=2XKD_1E_1$,
$T_b=2KD_1E_1$, $K=\log(Xx)/\log2$): every cycle with $a>D_1$ has a $T_a$-smooth divisor of $a$ in $(D_1,D_2]$, $D_2=T_aD_1$, or a
$T_b$-smooth divisor of $b$ in $(E_1,E_2]$, $E_2=T_bE_1$.
*Proof.* Suppose neither. Let $s_a$ be the product of the primes of $a$ that are $\le T_a$. If $s_a>D_1$, Lemma 1 (with $T=T_a$) gives a
$T_a$-smooth divisor in $(D_1,T_aD_1]$; so $s_a\le D_1$, and $A:=a/s_a$ has all primes $>T_a$, $A>1$ (as $a>D_1$), $\sigma(A)\le k_a/T_a$.
Likewise $b=s_bB$, $s_b\le E_1$, $\sigma(B)\le k_b/T_b$. From here the proof of [W] Proposition 3.1 runs verbatim: with $\delta_0=1-\sigma(s_a)\sigma(s_b)$
and $\sigma(a)\sigma(b)=1$ ([W] Lemma 1.1), $\delta_0=\sigma(A)\sigma(b)+\sigma(s_a)\sigma(B)>0$; $\delta_0$ has a positive integer numerator over $s_as_b$, so
$\delta_0\ge1/(D_1E_1)$; and $\delta_0<Xk_a/T_a+k_b/T_b\le1/(D_1E_1)$, strictly, because $A>1$ has at least one prime and every prime of
$A$ exceeds $T_a$, so $\sigma(A)<k_a/T_a$, while $\sigma(b)\le X$, $\sigma(s_a)\le\sigma(a)<1$ and $\sigma(B)\le k_b/T_b$. Contradiction. (The choice of [S] Lemma 2
satisfies the hypothesis with equality, as in [S].) (The smoothness of the divisor is a by-product of the greedy step; it is not used in Theorem T, only in Theorem S‴.) $\square$


**Lemma E ($k$-variable count, Estermann; [S] Lemma 5.1 restated).** Fix $\ell_0>0$, $\xi>0$, $M_0$, and an integer $k\ge3$ with
$(k-1)\min(2\xi,\ell_0/2)\ge2$. Let $(P_1,\dots,P_k)$ be dyadic with $e^{\ell_0S}\le P_k\le\dots\le P_1\le e^{M_0S}$ and $1\le D_1<D_2$
($D_1$ an integer) with $P_k\ge D_2e^{2\xi S}$. The cycles whose $b$ has its $k$ largest primes in these boxes and whose $a$ has a
divisor in $(D_1,D_2]$ number at most $\prod P_j\,\Psi(x/\prod P_j,2P_k)\,e^{o(S)}(1/D_1+e^{-2S})$; the same with $a,b$ exchanged
($x\to Xx$, [K] Lemma 1's second congruence).
*Proof.* As the proof of [S] Lemma 5.1 (restated in [F] as Lemma C), with $z$ replaced by $e^{\ell_0S}$ and the bound $e^{8S}$ on the window top replaced by $e^{O(S)}$: the map cycle $\mapsto(m;q_1,\dots,q_k)$ is
injective, $m<x/\prod P_j$, $P^+(m)<2P_k$; for fixed $m$ the $q_i$ satisfy $\sum\bar q_i\equiv C_d(m)\pmod{d^2}$ for some squarefree
$d\in(D_1,D_2]$ ([K] Lemma 1); [K] Lemma 3 with $Y=\lfloor P_k^{1/2}\rfloor$ (its hypothesis $YW_q(Y)\le P_k$ holds since
$\log d=O(S)$ and $P_k\ge e^{\ell_0S}$): per $d$, main term $\le\zeta(2)(2\tau(d))^k\prod P_j/d^2$, and each factor $i\ge3$ of the error is
$\le2P_k^{-1/2}+D_2e^{o(S)}/P_k\le e^{-\min(\ell_0/2,2\xi)S+o(S)}$, while $\sum_{d\le D_2}(P_1^{-1/2}+\frac1d)(P_2^{-1/2}+\frac1d)\le2D_2/P_k+2/D_1$.
That proof uses $P^+(b)\le e^{4S}$ only through $\prod P_j=x^{o(1)}$ and $\log D_2=O(S)$, both true here for fixed $k$, $M_0$. $\square$


**Lemma K ($k$-variable count, smooth modulus; from Lemma 3′).** Fix $\eta\in(0,\frac12]$, $\varepsilon\in(0,1)$, $k$ satisfying (K) of
Lemma 3′ ($k\ge2+(1-\eta)/\delta^*$, $\delta^*=\eta2^{-k_0}/(k_0+2)$, $k_0=\lceil4/(\eta\varepsilon)\rceil$), and $\nu\in(0,\frac12)$. Let $(P_1,\dots,P_k)$
be dyadic, $P_k\le\dots\le P_1$, $T\ge2$ and $1\le D_1<D_2$ with $T\le P_k^{1-\varepsilon}$ and $D_2^{2\eta}\le P_k$. The cycles whose $b$
has its $k$ largest primes in these boxes and whose $a$ has a $T$-smooth divisor in $(D_1,D_2]$ number at most
$$2C\,\Psi(x/\textstyle\prod P_j,\,2P_k)\prod P_j\cdot D_1^{\nu-1},\qquad C=C(\eta,\varepsilon,k,\nu)\text{ of Lemma 3′};$$
also at most $2C\,x\,D_1^{\nu-1}$. The same with $a,b$ exchanged ($x\to Xx$).
*Proof.* As in Lemma E, for fixed $m$ the tuple $(q_1,\dots,q_k)$ satisfies $\sum\bar q_i\equiv C_d(m)\pmod{d^2}$ for some squarefree $T$-smooth
$d\in(D_1,D_2]$ coprime to $b$. For such $d$, (H1) of Lemma 3′ holds with $P_{\min}=P_k$ (primes $\le T\le P_k^{1-\varepsilon}$) and (H2) holds
($d^{2\eta}\le D_2^{2\eta}\le P_k$); so the number of tuples is $\le C\prod P_j\,d^{\nu-2}$. Sum: $\sum_{d>D_1}d^{\nu-2}\le D_1^{\nu-1}/(1-\nu)\le2D_1^{\nu-1}$. The
number of $m$ is $\le\Psi(x/\prod P_j,2P_k)\le x/\prod P_j$. $\square$


## 4. Parameters and the cases common to both theorems

All statements are for $x\ge x_0$ depending on the parameters. The parameters are fixed in terms of the target constant $c$ and do not depend on $x$.

*For Theorem T.* Fix $c\in(0.7,\sqrt{2/3})$ and $\varepsilon\in(0,\frac1{12}]$ with $(1-2\varepsilon)\sqrt{2/3}>c+\varepsilon$ (possible since $c<\sqrt{2/3}$). Put
$$\ell_0=\tfrac1{2c},\quad A=10,\quad\eta=\tfrac1{2A+2}=\tfrac1{22},\quad k_0=\lceil4/(\eta\varepsilon)\rceil,\quad\delta^*=\eta2^{-k_0}/(k_0+2),\quad\nu=\varepsilon/10,$$
$\xi=\varepsilon\ell_0/4$, and an integer $k\ge\max\bigl(2+(1-\eta)/\delta^*,\ 1+2/\min(2\xi,\ell_0/2)\bigr)$, so both Lemma K and Lemma E apply with this $k$. (At $\varepsilon=\frac1{12}$: $k_0=1056$, $\delta^*\approx2^{-1071}$.)

*For Theorem S‴* the parameters are those of §6. Cases 1–4 below are set up with margin: they discard $b\le xe^{-2S}$, use a gap $\ge4$ and tops $\le e^{14S}$, so that the same Cases 1–4 serve every target below 1.

### Cases (the order matters)

Discard the cycles with $b\le xe^{-2S}$: at most $xe^{-2S}$ of them ($b$ determines the cycle). For the others $a>b>xe^{-2S}$.
Let $P_1=2^{i}$, $R_1=2^{j}$ be the dyadic sizes of $P^+(b)$, $P^+(a)$, with levels $\alpha_1,\mu_1$.

**Case 1: $\alpha_1>10$ and $\mu_1>10$.** Lemma 3 ([S] Lemma 2) with $D_1=E_1=\lceil e^{2S}\rceil$ ($<a$): $D_2,E_2\le e^{6S+o(S)}$. Cycles with a
divisor of $a$ in $(D_1,D_2]$: [W] Lemma 4.1 with $P=P_1$: $\le x/D_1+xD_2/P_1$, saving $\min(2,10-6)=2$. The others: [W] Lemma 4.2 with
$R=R_1$: $\le Xx/E_1+XxE_2/R_1$, saving 2. Class = $(P_1,R_1)$.

**Case 2: not Case 1, and $|\alpha_1-\mu_1|\ge4$.** If $\alpha_1\ge\mu_1+4$: by Lemma 1 for $a$ ($T=2R_1\ge P^+(a)$, $D=D_1:=\lceil e^{2S}\rceil<a=a_T$),
every cycle of the class has a divisor of $a$ in $(D_1,2R_1D_1]$; [W] Lemma 4.1: $\le x/D_1+2xR_1D_1/P_1\le xe^{-2S}+4xe^{(\mu_1+2-\alpha_1)S}$,
saving $\ge2$. If $\mu_1\ge\alpha_1+4$: Lemma 1 for $b$ ($T=2P_1$, $D_1<b$ because $b>xe^{-2S}>2e^{2S}$), [W] Lemma 4.2, saving $\ge2$.

*Consequence of Cases 1–2.* Otherwise $\alpha_1,\mu_1\le14$ (if one exceeds 10 the other is $\le10$ and the gap is $<4$). So every
prime of $a$ and of $b$ is $<2e^{14S}$, hence $\omega(n)\ge\log(xe^{-2S})/(14S+1)>2k$ for $n\in\{a,b\}$ and $x\ge x_0$. Let
$P_1\ge\dots\ge P_k$ (resp. $R_1\ge\dots\ge R_k$) be the dyadic sizes of the $k$ largest primes of $b$ (resp. $a$), with levels
$\alpha_k,\mu_k$; $\prod P_j,\prod R_j\le e^{k(14S+1)}=x^{o(1)}$. The class is now the pair of $k$-profiles together with the two bits
of Case 4: at most $(3L)^{2k}\cdot4=e^{o(S)}$ classes. **Cases 3–5 are valid only after Cases 1–2**: they use $\omega(n)>k$, the
bound $e^{14S}$ on all primes, and $\prod P_j=x^{o(1)}$.

**Case 3: $\alpha_k\le\ell_0$ or $\mu_k\le\ell_0$.** Say $\alpha_k\le\ell_0$. Lemma 2 for $b$ and monotonicity of $\Psi$ in $w$:
$\le\prod P_j\,\Psi(x/\prod P_j,\,2e^{\ell_0S})$, and [S] Lemma 0 at level $\ell_0$ (with $\log(x/\prod P_j)=L+O(S)$) gives saving $\frac1{2\ell_0}=c$.
For $a$ the same with $Xx$.

**Case 4: not Cases 1–3, and $a_\le>P_k^A$ or $b_\le>R_k^A$**, where $a_\le$ is the product of the primes of $a$ that are $\le P_k^{1-\varepsilon}$
and $b_\le$ that of the primes of $b$ that are $\le R_k^{1-\varepsilon}$. Say $a_\le>P_k^A$ (this is a bit of the class). By Lemma 1 for $a$ with
$T=P_k^{1-\varepsilon}$, $D=P_k^A$: $a$ has a $T$-smooth divisor in $(P_k^A,P_k^{A+1-\varepsilon}]$. Lemma K with $D_1=P_k^A$, $D_2=P_k^{A+1-\varepsilon}$:
$D_2^{2\eta}=P_k^{(A+1-\varepsilon)/(A+1)}\le P_k$. Count $\le2CxP_k^{-A(1-\nu)}$, saving $\ge A(1-\nu)\ell_0\ge4.9>1>c$ (as $\nu\le\frac1{100}$ and $\ell_0=\frac1{2c}>\frac12$). The case
$b_\le>R_k^A$ is the mirror (variables the $k$ largest primes of $a$, divisor of $b$, $x\to Xx$).


## 5. Theorem T: Case 5, coverage and conclusion

**Case 5: none of Cases 1–4.** *Forcing.* $a_\le\le P_k^A\le e^{14AS+A}$, so $a/a_\le\ge xe^{-2S}e^{-14AS-A}$, and every prime of $a/a_\le$ lies in
$(P_k^{1-\varepsilon},2e^{14S})$; hence $a/a_\le$ has $\ge(L-(2+14A)S-A)/(14S+1)>k$ primes, all $>P_k^{1-\varepsilon}$, so the $k$-th largest
prime of $a$ exceeds $P_k^{1-\varepsilon}$: $2R_k>P_k^{1-\varepsilon}$, i.e. $\mu_k\ge(1-\varepsilon)\alpha_k-o(1)$. Symmetrically
$\alpha_k\ge(1-\varepsilon)\mu_k-o(1)$. Both exceed $\ell_0$ (not Case 3).
*Windows.* Put $y=\alpha_k$, $\gamma=\frac y3(1-2\varepsilon)$, $D_1=E_1=\lceil e^{\gamma S}\rceil$ and [S] Lemma 2's $D_2=2XKD_1^2E_1$, $E_2=2KD_1E_1^2$, both
$\le e^{3\gamma S+o(S)}=e^{y(1-2\varepsilon)S+o(S)}$. Every cycle has a divisor of $a$ in $(D_1,D_2]$ or of $b$ in $(E_1,E_2]$ (Lemma 3; $a>D_1$).
*Count 1 (Lemma E for $b$).* $P_k=e^{yS}\ge D_2e^{(2\varepsilon y-o(1))S}\ge D_2e^{2\xi S}$ (as $2\varepsilon y\ge2\varepsilon\ell_0=8\xi$). With [S] Lemma 0 at level
$y\in[\ell_0,14]$: $\le xe^{-(\frac1{2y}+o(1))S}(e^{-\gamma S}+e^{-2S})$, saving $\ge\min(\frac1{2y}+\frac y3(1-2\varepsilon),\,2)$.
*Count 2 (Lemma E for $a$).* $R_k\ge e^{((1-\varepsilon)y-o(1))S}\ge E_2e^{(\varepsilon y-o(1))S}\ge E_2e^{2\xi S}$. Saving $\ge\frac1{2\mu_k}+\gamma$, and
$\mu_k\le\frac{y}{1-\varepsilon}+o(1)$ gives $\frac1{2\mu_k}\ge\frac{1-\varepsilon}{2y}-o(1)$.
*Value.* Both savings are $\ge(1-2\varepsilon)\bigl(\frac1{2y}+\frac y3\bigr)-o(1)\ge(1-2\varepsilon)\sqrt{2/3}-o(1)>c$, since $\min_y(\frac1{2y}+\frac y3)=\sqrt{2/3}$ at
$y=\sqrt{3/2}$. (With $\gamma=y/3$ exactly the window top would reach $P_k$; the factor $1-2\varepsilon$ is needed.)

**Coverage.** Every cycle with $b>xe^{-2S}$ is in Case 1 or 2, or, failing both, has the $k$-profiles above and is in Case 3, 4 or
5 (Cases 4 and 5 are complementary given not 3). Every bound is uniform over its class; the number of classes is
$e^{o(S)}$ (dyadic pairs in Cases 1–2: $\le3L^2$).


**Conclusion of Theorem T.** $\#\mathcal C(x)\le xe^{-2S}+e^{o(S)}\,x\,e^{-(c+o(1))S}$, hence $N(x)\le x\exp(-(c+o(1))S)$ for every $c<\sqrt{2/3}$: for given $c$ choose
$\varepsilon$ as in §4 (so $\varepsilon\to0$ as $c\uparrow\sqrt{2/3}$; the limit is taken only here). With $\varepsilon$ fixed at $\frac1{12}$ the argument gives only
$\sqrt{2(1-\varepsilon)(1-2\varepsilon)/3}\approx0.714$ (so $\varepsilon$ cannot be fixed). A diagonal choice $c=c(x)\uparrow\sqrt{2/3}$ gives the $o(1)$ form. $\blacksquare$

**Uniformity.** [S] Lemma 0 is used for levels in $[\ell_0,14]$ with $\log y=L+O(kS)$; $X$, $K$, $\tau(d)^k$, $3^{\omega(d)}$, $(3L)^{2k}$, the
constants $C(\eta,\varepsilon,k,\nu)$ are $e^{o(S)}$ or $O_{c}(1)$. The $o(1)$ is not explicit and, through $k$ and $C$, is astronomically
slow.

## 6. Theorem S‴: every constant below 1

Everything is as in §§2–4 (Lemmas 1, 2, 3, K; Cases 1–4 and the coverage, which were set up with margin for any target below 1), with the following changes. Only Case 5 is replaced.

**Parameters.** Fix $c\in(0.8,1)$, $\xi=(1-c)/8$, $\varepsilon=\xi$, $\ell_0=\frac1{2c}$, $A=10$, $\eta=\frac1{22}$, $k_0=\lceil4/(\eta\varepsilon)\rceil$, $\delta^*=\eta2^{-k_0}/(k_0+2)$, an integer $k\ge2+(1-\eta)/\delta^*$, and $\nu=\xi/4$.
(For $c=0.9$: $\varepsilon=0.0125$, $k_0=7040$, $k\approx2^{7054}$.) Discard $b\le xe^{-2S}$ (at most $xe^{-2S}$ cycles, saving $2>c$). Lemma E is not used.

**Cases 1–4** exactly as in §4: savings $2$, $2$, $\frac1{2\ell_0}=c$, and $\ge A(1-\nu)\ell_0\ge4.9>c$. (Case 4's hypothesis of Lemma K, $D_2^{2\eta}=P_k^{(A+1-\varepsilon)/(A+1)}\le P_k$, holds with $\eta=\frac1{22}$.)

**Case 5′ (replaces Case 5).** Not Cases 1–4. The forcing is as in Case 5: $\mu_k\ge(1-\varepsilon)\alpha_k-o(1)$ and $\alpha_k\ge(1-\varepsilon)\mu_k-o(1)$, both levels $>\ell_0$ and $\le14$.
Put $m=\min(\alpha_k,\mu_k)$, $\delta=c-\frac1{2\alpha_k}>0$, $\varepsilon'=c-\frac1{2\mu_k}>0$, $D_1=\lceil e^{\delta S}\rceil$, $E_1=\lceil e^{\varepsilon'S}\rceil$, $T_a=2XKD_1E_1$, $T_b=2KD_1E_1$, $D_2=T_aD_1$, $E_2=T_bE_1$.
By Lemma 3, every cycle of the class has a $T_a$-smooth divisor of $a$ in $(D_1,D_2]$ or a $T_b$-smooth divisor of $b$ in $(E_1,E_2]$.
- *Smoothness.* $\log T_a,\log T_b=(\delta+\varepsilon')S+o(S)$ and $\delta+\varepsilon'=2c-\frac1{2\alpha_k}-\frac1{2\mu_k}\le2c-\frac{1-\varepsilon}{m}+o(1)$ (as $\max(\alpha_k,\mu_k)\le\frac m{1-\varepsilon}+o(1)$). Since $m+\frac1m\ge2$,
  $(1-\varepsilon)m-(\delta+\varepsilon')\ge(1-\varepsilon)(m+\tfrac1m)-2c-o(1)\ge2(1-\varepsilon)-2c-o(1)=14\xi-o(1)>0.$ So $T_a\le P_k^{1-\varepsilon}$ and $T_b\le R_k^{1-\varepsilon}$: hypothesis (H1) of Lemma 3′ holds for both counts.
- *Size.* $D_2,E_2\le e^{(2\delta+\varepsilon')S+o(S)}\le e^{3cS+o(S)}$, and $2\eta\cdot3c<\frac3{11}<\frac12<\ell_0<m$: so $D_2^{2\eta}\le P_k$ and $E_2^{2\eta}\le R_k$, hypothesis (H2).
- *Count 1* (Lemma K for $b$, $T=T_a$) with [S] Lemma 0 at level $\alpha_k\in[\ell_0,14]$: at most $2Cx\,e^{-(\frac1{2\alpha_k}+o(1))S}D_1^{\nu-1}$, saving $\ge\frac1{2\alpha_k}+(1-\nu)\delta\ge c-\nu c$.
  *Count 2* (Lemma K for $a$, $T=T_b$, $x\to Xx$): saving $\ge c-\nu c$.

**Coverage and conclusion.** As in §4, Cases 4 and 5′ are complementary given not Case 3, and there are $e^{o(S)}$ classes. Hence $\#\mathcal C(x)\le xe^{-2S}+e^{o(S)}xe^{-(c(1-\nu)+o(1))S}$ with $\nu=\xi/4$ and
$c(1-\nu)\ge c-(1-c)/32$. Given a target $c_0<1$, apply this with $c$ chosen so that $c-(1-c)/32\ge c_0$; then let $c_0\uparrow1$. $\blacksquare$

**Uniformity.** The parameters $k,k_0,\delta^*,\eta,\nu,\varepsilon,A,\ell_0$ and the constant $C(\eta,\varepsilon,k,\nu)$ depend on $c$ only, never on $x$. The $x$-dependent quantities are $K=\log(Xx)/\log2$ (only an upper bound for $\omega$, never a number
of variables), $X\ll\log_3x$ and the class count $(3L)^{2k}$, all $e^{o(S)}$ for fixed $k$. The order of limits is $x\to\infty$ at fixed $c$, then $c\uparrow1$.

**The binding class.** Members of both kinds built from primes near $e^{S}$ ($y=1$). There the trivial count saves $\frac12$, and each gap-proposition count saves $\frac12+\gamma$ where the smoothness $T\approx D_1E_1=e^{2\gamma S}$ must stay below the variables' primes $e^{S}$,
i.e. $\gamma<\frac12$; the three tie at $1$ exactly in the limit $\varepsilon\to0$, $c\to1$. For fixed $c<1$ the margin is $14\xi>0$.

## 7. What is complete, and remarks

- **Complete proofs here:** Lemma 3′ (from [Q] Corollary 4), Lemmas 1, 2, 3, K, the case analysis and coverage, the optimisation of Case 5, Case 5′. **Proof by reference:** Lemma E is the proof of [S] Lemma 5.1 with the changes stated.
  **Cited:** [Q] (hence the Weil-type bound of Cochrane–Pinner, from a secondary source), [W], [K], [S], [Ψ], [E].
- **Ineffective.** $k\ge2+(1-\eta)/\delta^*\approx2^{k_0}$ with $k_0=\lceil88/\varepsilon\rceil$; at $c=0.9$ this is about $2^{7054}$, and the $o(1)$ hides the requirement $\log x\gg(kS)^2$-type. Nothing is claimed about any computable $x$ (for those, see C63).
- **Shape.** Unchanged: $x\exp(-c\sqrt{\log x\log_2x})$; every exponent is $\frac1{2y}$ plus terms linear in $y$. The constant 1 is the limit of the method: the largest-prime classes of cost $\frac1{2y}$ meet the smoothness ceiling $\frac y2$ at $y=1$.
- **Consistency with the barrier of C60.** That statement limits arguments that use only the size conditions on frames, not the divisibility $\Delta\mid mk'+k^2$ and its congruences. The proofs here are congruence-based throughout (the class of $\sum\bar q_i$ modulo $d^2$), so there is no conflict.
- **Comparison.** The shape $\sqrt{\log x\log_2x}$ is stronger than Pomerance's 2015 amicable bound $x/\exp((\frac12+o(1))\sqrt{\log x\log_3x})$ (a different problem; not an improvement of his theorem). Pollack (arXiv 2610.05661, 2026) has the far stronger amicable bound
  $x\cdot\exp(-(\frac12+o(1))\log x\log_3x/\log_2x)$, whose method does not transfer to 2-cycles, because the logarithmic derivative n′/n is additive (Leibniz rule), not multiplicative like σ(n)/n. Nothing here beats the amicable state of the art.
- **Novelty.** Novelty and priority were checked only as stated in `../kloosterman/CUBEFREE.md` §6 for the exponential-sum input; a search of the arXiv (last six months) and of the Stack Exchange sites on 2026-11-28 found no bound of this kind for 2-cycles of the arithmetic derivative.
