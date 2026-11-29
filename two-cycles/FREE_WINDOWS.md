# Free divisor windows: two density bounds for 2-cycles, for every $\theta<0.6706796$ and every $\theta<0.7762517$

Date 2026-11-28. Claims C69 (one-prime counts) and C70 (with the $k$-variable count of C61). Status: REFEREED (the review is
`../reviews/two-cycles-free-windows/REVIEW.md`; the certificate is `../reviews/two-cycles-free-windows/certify.py`).

The set counted, $\{n:n''=n\ne n'\}$, is conjecturally empty (it is the set of members of prime solutions of Erdős #307), so
these are upper bounds for a set believed to be empty. They do not decide #307.

Notation as in [S] (`SMOOTH_COFACTORS.md`): $\ell,p,q,r$ primes; $P^+(n)$ the largest prime factor; $\log_2=\log\log$ (never a
base-2 logarithm); $\Psi(y,w)=\#\{n\le y:P^+(n)\le w\}$; $N(x)=\#\{n\le x:n''=n\ne n'\}$; $L=\log x$, $S=\sqrt{L\log_2x}$.
"Saving $s$" for a quantity $Q$ means $Q\le x\,e^{-(s+o(1))S}$, with $o(1)\to0$ uniformly in the stated parameters.
$\mathcal C(x)$ is the set of 2-cycles $\{a,b\}$ with $b<a$, $b\le x$; $N(x)\le2\#\mathcal C(x)$; $\sigma(b)\le X\ll\log_3x$ and
$a\le Xx$ ([W] §4). The **level** of a size $P$ is $\log P/S$. [W] is `WINDOW.md`, [K] is `SUBEXP.md`.

## 0. Results

For $u,v>0$ put $A=\frac1{2u}$, $B=\frac1{2v}$, $t^+=\max(t,0)$ and
$$V_1(u,v)=\max\Bigl(A,\ B,\ A+\tfrac{(u-v)^+}2,\ B+\tfrac{(v-u)^+}2,\ \min\bigl(\tfrac{u+3A+B}4,\tfrac{v+A+3B}4\bigr)\Bigr),$$
$$V_k(u,v)=\max\Bigl(A,\ B,\ A+(u-v)^+,\ B+(v-u)^+,\ \min\bigl(\tfrac{u+2A+B}3,\tfrac{v+A+2B}3\bigr)\Bigr),$$
$$c_1^*=\inf_{u,v>0}V_1(u,v),\qquad c_k^*=\inf_{u,v>0}V_k(u,v).$$

**Certified enclosures** (exact rational branch and bound, §6): $0.6706796\le c_1^*\le0.6706798$ and
$0.7762517\le c_k^*\le0.7762519$.

**Theorem F.** For every $\theta<c_1^*$, in particular for every $\theta<0.6706796$,
$N(x)\le x\exp\bigl(-\theta\sqrt{\log x\,\log_2x}\bigr)$ for $x\ge x_0(\theta)$. Inputs: [W], [S] Lemmas 1–2 and the smooth-number
bound only (no Kloosterman bound).

**Theorem F′.** For every $\theta<c_k^*$, in particular for every $\theta<0.7762517$, the same bound holds. Inputs: those of
Theorem F plus the $k$-variable count of [K] (Lemma 5.1 of [S], restated as Lemma C below).

The theorems are stated for every $\theta$ below the certified lower value; nothing below depends on closed forms for $c_1^*$,
$c_k^*$. For comparison, [S] has $\sqrt{3/8}\approx0.612$ (Theorem S) and $2/3$ (Theorem S′). The new ingredient is that the
divisor window is obtained by greedy multiplication of the primes of a member (Lemma F), not from the gap proposition.

## 1. Inputs

- **[W] Lemma 1.1, Lemma 1.3, Proposition 3.1, Lemmas 4.1–4.2, §4** as listed in [S] §1. Lemma 1.3 holds for every squarefree
  $d\mid a$ (resp. $d\mid b$), however $d$ was found; the class $c_d(m)\bmod d^2$ depends only on $(m,d)$.
- **[S] Lemma 0** (the saving $\frac1{2\alpha}$ of $\Psi(y,w)$ for $\log y=L+O(S)$, $\log w=\alpha S+O(1)$, $\alpha$ in a compact
  subset of $(0,\infty)$), **Lemma 1** (smooth-cofactor count: at most $\Psi(x/P,2P)(P/D_1+D_2)$ and at most
  $(x/P)(P/D_1+D_2)$; mirror $\Psi(Xx/R,2R)(R/E_1+E_2)$), **Lemma 2** (windows $D_2=2XK D_1^2E_1$, $E_2=2KD_1E_1^2$, $K=\log(Xx)/\log2$,
  valid for every cycle with $a>D_1$; $2XK=e^{o(S)}$).
- **[K] Lemmas 1, 3** for Theorem F′, in the form of [S] Lemma 5.1, which is restated as Lemma C in §3.
- **Trivial profile count (Lemma A).** For $k\ge1$ let $b$ have its $k$ largest primes $q_1>\dots>q_k$ with $q_i\in(P_i,2P_i]$.
  Since $b$ is determined by $(m;q_1,\dots,q_k)$, $b=mq_1\cdots q_k$, $P^+(m)<q_k\le2P_k$, the number of such $b\le y$ is at most
  $\prod_jP_j\,\Psi(y/\prod_jP_j,2P_k)$. The same for $a\le Xx$ (a cycle is determined by either member).

Levels used in Lemma 0 lie in $[\ell_0-0.1,M]$ with $\ell_0-0.1>0$; below the range use the monotonicity of $\Psi(y,w)$ in $w$.

## 2. The free window

**Lemma F.** Let $n$ be squarefree, $T\ge2$, and $n=n_1n_2$ with $P^+(n_2)\le T$. For every real $D$ with $1\le D<n_2$, $n$ has a
divisor in $(D,TD]$.

*Proof.* Let $q_1<\dots<q_t$ be the primes of $n_2$ and $\pi_j=q_1\cdots q_j$, $\pi_0=1\le D<n_2=\pi_t$. Take $j<t$ maximal with
$\pi_j\le D$. Then $D<\pi_{j+1}=\pi_jq_{j+1}\le DT$ and $\pi_{j+1}\mid n_2\mid n$. $\square$

*Uses.* (i) $n_2=n$, $T=P^+(n)$: $n$ has a divisor in $(D,D\,P^+(n)]$ for every $D<n$.
(ii) **Restricted window.** If $q_1(n)>q_2(n)>\cdots$ are the primes of $n$ and $j\ge1$, then $n_2=n/(q_1\cdots q_{j-1})$ has
$P^+(n_2)=q_j$: $n$ has a divisor in $(D,q_jD]$ for every $D<n/(q_1\cdots q_{j-1})$. The window ratio is the $j$-th largest prime,
not the largest, as soon as the top $j-1$ primes have product $x^{o(1)}$.

Nothing couples the two members: every cycle of a class receives the window, so one count bounds the class. The window is a
divisor of one member, to be combined with variables taken from the *other* member (the divisor is a dummy variable in the
union over $d$ of [S] Lemma 1; Lemma 1.3 of [W] needs only squarefreeness of $d$).

## 3. Lemma C (the $k$-variable count)

**Lemma C.** Let $\ell_0>0$, $\eta>0$, $\eta_1=\min(2\eta,\ell_0/2)$, $k\ge3$ an integer, and $P_1\ge\dots\ge P_k\ge e^{\ell_0S}$ dyadic
sizes with $\prod_jP_j=x^{o(1)}$. Let $1\le D_1<D_2$ ($D_1$ an integer) with $P_k\ge D_2e^{2\eta S}$ and $D_2\le e^{8S}$. The number of
cycles in $\mathcal C(x)$ whose $b$ has $k$-profile $(P_1,\dots,P_k)$ and whose $a$ has a divisor in $(D_1,D_2]$ is at most
$$\prod_jP_j\,\Psi\bigl(x/\textstyle\prod_jP_j,\,2P_k\bigr)\,e^{o(S)}\bigl(1/D_1+e^{-(k-1)\eta_1S}\bigr);$$
the same with $a,b$ exchanged ($x\to Xx$).

This is [S] Lemma 5.1 with the hypothesis $P_1\le Z=e^{4S}$ (and $P_k>z$) removed in favour of the hypotheses above. Its proof
([S] §5, via [K] Lemmas 1 and 3 with $Y=\lfloor P_k^{1/2}\rfloor$) uses only: the injection cycle $\mapsto(m;q_1,\dots,q_k)$ with
$P^+(m)\le2P_k$; $P_i\ge P_k$ for every $i$; $P_k\ge D_2e^{2\eta S}$; $P_k\ge e^{\ell_0S}$; $D_2\le e^{8S}$ (for $\tau(d)=e^{o(S)}$).
No upper bound on $P_1$ enters, apart from the evaluation of $\Psi$ by Lemma 0, where $\log(x/\prod P_j)=L+O(S)$ suffices.

## 4. Proof of Theorem F (one-prime counts)

Fix $\theta<c_1^*$, put $\eta=(c_1^*-\theta)/4$, $\ell_0=\frac1{2\theta}$, $M=10$. Discard cycles with $b\le\sqrt x$ (at most $\sqrt x$).
Every other cycle has $p=P^+(b)\in(P,2P]$, $r=P^+(a)\in(R,2R]$ for unique dyadic $P,R$; this pair is its **class**
($\le3L^2=e^{o(S)}$ classes). Levels $\lambda=\log P/S$, $\mu=\log R/S$; $A=\frac1{2\lambda}$, $B=\frac1{2\mu}$. Counts below
bound the cycles of the class. Every $D_1,E_1$ used is $\le e^{(\theta+1)S}<\sqrt x$.

**Trivial counts.** The class has at most $P\,\Psi(x/P,2P)$ and at most $R\,\Psi(Xx/R,2R)$ elements, saving $\min(A,\cdot)$ resp.
$\min(B,\cdot)$ by Lemma 0 and monotonicity (for levels $\le M$). **(T)** If $\lambda\le\ell_0$ or $\mu\le\ell_0$ the class saves
$\ge\theta$. Assume $\lambda,\mu>\ell_0$, so $A,B<\theta$.

**Case 1: $\lambda,\mu\le M$.** $V_1(\lambda,\mu)\ge c_1^*=\theta+4\eta$, so one of the five terms is $\ge\theta+4\eta$; $A,B<\theta$
excludes the first two.

- **(F→b)** $A+\frac{\lambda-\mu}2\ge\theta+4\eta$ (so $\lambda>\mu$). Put $\gamma=\theta-A>0$, $D_1=\lceil e^{\gamma S}\rceil$, $D_2=2RD_1$.
  By Lemma F(i) for $a$ ($T=P^+(a)\le2R$, $D_1<a$) every cycle of the class has a divisor of $a$ in $(D_1,D_2]$. [S] Lemma 1:
  class $\le P\Psi(x/P,2P)(1/D_1+D_2/P)\le x\,e^{-(A+o(1))S}\bigl(e^{-\gamma S}+4e^{(\gamma+\mu-\lambda)S}\bigr)$, and
  $\lambda-\mu-\gamma\ge2(\theta+4\eta-A)-\gamma=\gamma+8\eta$. Saving $\ge A+\gamma=\theta$.
- **(F→a)** $B+\frac{\mu-\lambda}2\ge\theta+4\eta$: the mirror (Lemma F(i) for $b$, $E_1<b$, second half of [S] Lemma 1, a factor $X=e^{o(S)}$).
- **(LP)** $\min(\frac{\lambda+3A+B}4,\frac{\mu+A+3B}4)\ge\theta+4\eta$. Put $\delta=\theta-A$, $\varepsilon=\theta-B$, $D_1=\lceil e^{\delta S}\rceil$,
  $E_1=\lceil e^{\varepsilon S}\rceil$, with the windows of [S] Lemma 2: $D_2\le e^{(2\delta+\varepsilon)S+o(S)}$, $E_2\le e^{(2\varepsilon+\delta)S+o(S)}$.
  Every cycle is in Count 1 ([S] Lemma 1) or Count 2. Count 1 $\le x\,e^{-(A+o(1))S}(e^{-\delta S}+e^{(2\delta+\varepsilon-\lambda)S+o(S)})$, and
  $\lambda-2\delta-\varepsilon=\lambda-3\theta+2A+B\ge\delta+16\eta$: saving $\theta$. Count 2 likewise from
  $\mu\ge4\theta+16\eta-A-3B$: $\mu-2\varepsilon-\delta\ge\varepsilon+16\eta$.

**Case 2: $\lambda>M\ge\mu$** ($b$ has a huge top prime). If $\mu\le M-2\theta-\eta$: Lemma F(i) for $a$ with $\gamma=\theta$, $D_2=2RD_1$ and
the second bound of [S] Lemma 1 (cofactor counted trivially, $\le x/P$ values of $m$): class $\le x/D_1+2xRD_1/P$, saving
$\min(\theta,\lambda-\mu-\theta)\ge\theta$. If $\mu>M-2\theta-\eta$ ($>4\theta+\eta$): the (LP) windows with $\delta=\varepsilon=\theta$ and both trivial-cofactor
bounds: Count 1 $\le x/D_1+xD_2/P$, saving $\min(\theta,\lambda-3\theta-o(1))=\theta$; Count 2 $\le Xx/E_1+XxE_2/R$, saving $\min(\theta,\mu-3\theta-o(1))=\theta$.
**Case 2′: $\mu>M\ge\lambda$**: the mirror. **Case 3: $\lambda,\mu>M$**: the (LP) windows with $\delta=\varepsilon=\theta$ and both trivial-cofactor bounds, saving $\theta$.

**Uniformity.** Lemma 0 is used only for levels in $[\ell_0-0.1,M]$ with $\log y=L+O(S)$; all other factors ($X$, $K$, the ceilings,
the constant 4) are $e^{o(S)}$, and the choices depend only on the class. Hence $\#\mathcal C(x)\le\sqrt x+3L^2\,x\,e^{-(\theta+o(1))S}$ for every
$\theta<c_1^*$, and $N(x)\le2\#\mathcal C(x)$ gives Theorem F. $\blacksquare$

## 5. Proof of Theorem F′ ($k$-prime counts)

Fix $\theta<c_k^*$; $\eta=(c_k^*-\theta)/4$, $\ell_0=\frac1{2\theta}$, $\eta_1=\min(2\eta,\ell_0/2)$, an integer $k\ge3$ with $(k-1)\eta_1\ge\theta$, $M=6$.
Discard $b\le\sqrt x$. A member $n$ is **H** if $P^+(n)\ge e^{MS}$. Otherwise it is **non-H**: all its primes are $<2e^{MS}$, $\omega(n)>k$ (as
$n>\sqrt x$), and $\prod_{j\le k}P_j(n)\le e^{(kM+1)S}=x^{o(1)}$. Its **level** is $\log P_k(n)/S\in(0,M)$, the level of its $k$-th largest
prime. The descriptor of $n$ is $P^+(n)$ (dyadic) for H and the dyadic $k$-profile for non-H; a class is the pair of descriptors of $b$ and $a$
($\le(3L)^{2k}=e^{o(S)}$ classes). For non-H members write $\lambda=$ level of $b$, $\mu=$ level of $a$, $A=\frac1{2\lambda}$, $B=\frac1{2\mu}$.

**Lemma F′ (restricted window for non-H).** If $a$ is non-H with $k$-profile $(R_1,\dots,R_k)$, then for every $D\le e^{(M+1)S}$, $a$ has a
divisor in $(D,2R_kD]$. *Proof.* Lemma F(ii) with $j=k$: $n_2=a/(r_1\cdots r_{k-1})\ge\sqrt x/x^{o(1)}>D$ and $P^+(n_2)=r_k\le2R_k$. $\square$
The same holds for non-H $b$.

**(T)** If some non-H member has level $\le\ell_0$: Lemma A and Lemma 0 give saving $\ge\theta$. Assume not; so $A,B<\theta$.

**Case 1: both non-H.** $V_k(\lambda,\mu)\ge\theta+4\eta$.
- **(F→b)** $A+\lambda-\mu\ge\theta+4\eta$. $\gamma=\theta-A>0$, $D_1=\lceil e^{\gamma S}\rceil$, $D_2=2R_kD_1\le e^{(\mu+\gamma)S+o(S)}\le e^{8S}$. By Lemma F′ every
  cycle of the class has a divisor of $a$ in $(D_1,D_2]$. Lemma C for $b$ (variables: the top $k$ primes of $b$): $P_k\ge e^{\ell_0S}$ (as $\lambda>\ell_0$) and
  $P_k/D_2\ge e^{(\lambda-\mu-\gamma-o(1))S}\ge e^{2\eta S}$ (since $\lambda-\mu-\gamma\ge4\eta$). With Lemma 0, the class is
  $\le x\,e^{-(A+o(1))S}(e^{-\gamma S}+e^{-(k-1)\eta_1S})$: saving $\ge\theta$.
- **(F→a)** the mirror (Lemma F′ for $b$, Lemma C for $a$, $x\to Xx$).
- **(LP)** $\min(\frac{\lambda+2A+B}3,\frac{\mu+A+2B}3)\ge\theta+4\eta$. $\delta=\theta-A$, $\varepsilon=\theta-B$ and the windows of [S] Lemma 2.
  Count 1 (Lemma C for $b$): $\lambda-(2\delta+\varepsilon)=\lambda-3\theta+2A+B\ge12\eta$, so $P_k/D_2\ge e^{2\eta S}$; $D_2\le e^{3\theta S+o(S)}\le e^{8S}$; saving $\ge\theta$.
  Count 2 (Lemma C for $a$): $\mu-(2\varepsilon+\delta)\ge12\eta$; saving $\ge\theta$.

**Case 2: $b$ H, $a$ non-H.** If $\mu\le M-2\theta-\eta$: Lemma F′ for $a$ with $\gamma=\theta$, $D_2=2R_kD_1$ and [W] Lemma 4.1 (cofactor trivial):
$\le x/D_1+xD_2/P$, saving $\min(\theta,M-\mu-\theta-o(1))\ge\theta$. Otherwise $\mu>M-2\theta-\eta>3\theta+3\eta$: the (LP) windows with $\delta=\varepsilon=\theta$;
Count 1 by [W] Lemma 4.1: saving $\min(\theta,M-3\theta)=\theta$; Count 2 by Lemma C for $a$ ($R_k/E_2\ge e^{(\mu-3\theta-o(1))S}\ge e^{2\eta S}$): saving $\ge\varepsilon=\theta$.
**Case 2′** is the mirror. **Case 3: both H:** the (LP) windows with $\delta=\varepsilon=\theta$, [W] Lemmas 4.1–4.2: saving $\min(\theta,M-3\theta)=\theta$.

**Conclusion.** As in §4 (Lemma 0 on levels $[\ell_0-0.1,M]$ with $\log y=L+O(kMS)$; $\tau(d)^k$, $X$, $K$ are $e^{o(S)}$):
$\#\mathcal C(x)\le\sqrt x+e^{o(S)}x\,e^{-(\theta+o(1))S}$ for every $\theta<c_k^*$. $\blacksquare$

## 6. The five terms and their certification

**The terms.** With $\delta=\theta-A$, $\varepsilon=\theta-B$ the feasibility conditions of the (LP) windows are $\lambda\ge4\theta-3A-B$,
$\mu\ge4\theta-A-3B$ (one prime) and $\lambda\ge3\theta-2A-B$, $\mu\ge3\theta-A-2B$ ($k$ primes); these are exactly the two branches of the
fifth term of $V_1$, $V_k$. The first two terms are the trivial counts (Lemma A), the third and fourth the free-window counts (F→b), (F→a).
The proofs of §§4–5 use only that, for every pair of levels, one of the five terms is $\ge c^*$ (by definition of $c^*$).

**Certificate** (`../reviews/two-cycles-free-windows/certify.py`, output `certify.out`). Exact rational arithmetic
(`fractions.Fraction`), no floating point in the certificate:
- Outside $[0.6,12]^2$: if $\min(u,v)\le0.6$ then $\max(A,B)\ge1/1.2>0.83$; if both are $\ge3$ the fifth term is $\ge0.75$ ($V_1$), $\ge1$ ($V_k$);
  if one is $\ge12$ and the other $\le3$ the third or fourth term is $\ge4.5$ ($V_1$), $\ge9$ ($V_k$). $V(u,v)=V(v,u)$.
- On $[0.6,12]^2$: branch and bound. On each box every monotone piece of each of the five terms is bounded below separately, and a box is
  discarded when the bound reaches the target.
- Result: $V_1\ge0.6706796130$ on all of $[0.6,12]^2$ (433,045 boxes) and $V_k\ge0.7762517018$ (291,747 boxes). Upper bounds are exact
  evaluations at rational points: $V_1\le0.6706797130$, $V_k\le0.7762518018$. Hence the enclosures of §0.

`../reviews/two-cycles-free-windows/game2.py` (output `game2.out`) evaluates $V_1$, $V_k$ in floating point and gives a weaker Lipschitz-grid
lower bound ($0.670201$, $0.775944$); it is not used.

## 7. Remarks

1. **Scope of C67 Proposition 5.** Proposition 5 of [S] (and the corresponding statement for Theorem S′) concerns divisor windows from the gap
   proposition [W] Proposition 3.1. It does not cover the free windows of Lemma F, which are not subject to the coupling between the two members.
2. **What is not claimed.** The values $c_1^*$, $c_k^*$ are infima of the explicit functions $V_1$, $V_k$; no claim is made that these are the
   best constants obtainable from other combinations of the counts, and no closed form is used.
3. **Shape.** Every term is a combination of $\frac1{2y}$ and terms linear in the levels, so the bounds keep the shape
   $\exp(-c\sqrt{\log x\log_2x})$; only the constant changes. As for C67–C68, the shape is stronger than Pomerance's 2015 amicable bound and far
   weaker than Pollack's 2026 amicable bound, whose method does not transfer, because the logarithmic derivative n′/n is additive (Leibniz rule), not multiplicative like σ(n)/n.
