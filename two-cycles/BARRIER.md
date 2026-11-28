# A barrier for frame-counting arguments: many admissible near-miss frames

Date 2026-11-28. Claim C60. Status: REFEREED (a limitation of a class of methods, not a statement about cycles). The review is
`../reviews/two-cycles-barrier/REVIEW.md`; its independent scripts are `check_seed.py` and `toy_chain.py` there. Numerical evidence:
`nearmiss_count.py` (output `nearmiss_count.out`), run with `python3 -I`, numpy needed.

Builds on `NOTES.md` (Lemma 1 and the structure of a 2-cycle) and `SHARPER.md` (Proposition 4, the frame bound and its injectivity).
Notation: $\ell,q$ are primes, $\sigma(n)=\sum_{\ell\mid n}1/\ell$, $P^+$ is the largest prime factor, $\log_2=\log\log$.

**This is a theorem about a class of counting arguments, not about 2-cycles.** It gives no lower bound for the number of 2-cycles.
2-cycles are conjectured not to exist (Ufnarovski–Åhlander), and nothing here bears on that. It does not limit the pattern-sieve results
of `NOTES.md`, `SHARPER.md` and `LOG_POWERS.md`, congruence-based methods, or any argument that uses the divisibility $\Delta\mid mk'+k^2$.

## 0. Statement

**Definition 1 (admissible frames).** Let $x\ge 2$ and $P_1,P_2\ge2$. A pair $(m,k)$ of integers $\ge2$ is an
*admissible frame for the box* $(x;P_1,P_2)$ if all of the following hold:
1. $m,k$ are squarefree and $\gcd(m,k)=1$;
2. $\delta:=1-\sigma(m)\sigma(k)>0$ (equivalently $\Delta:=mk-m'k'=mk\,\delta>0$);
3. the real numbers
   $$p^*:=\frac{mk'+k^2}{\Delta}=\frac{\sigma(k)+k/m}{\delta},\qquad r^*:=\frac{m'k+m^2}{\Delta}=\frac{\sigma(m)+m/k}{\delta}$$
   satisfy $p^*\in(P_1,2P_1]$ and $r^*\in(P_2,2P_2]$;
4. $P^+(m)<p^*$, $P^+(k)<r^*$, and $m\,p^*\le x$;
5. $\sigma(m)+1/p^*>1$.

Write $\mathfrak F(x;P_1,P_2)$ for the set of admissible frames. Conditions 2–5 are the real-number conditions on $(m,k)$ that
the cycle equations impose, together with the size and largest-prime constraints of the box; condition 1 is the two integer conditions
(squarefree, coprime) that every cycle satisfies. Left out is the integrality of $p^*$ (the divisibility $\Delta\mid mk'+k^2$)
and everything that follows from it: primality of $p^*,r^*$, $p^*\ne r^*$, $p^*\nmid k$, and every congruence condition (parity, mod-8 and mod-16 laws,
Legendre conditions, the congruences $a\equiv b/\ell$). So the definition is the set of conditions used by frame-counting arguments, minus integrality and its consequences.

(The identity $(\sigma(m)+1/p^*)(\sigma(k)+1/r^*)=1$ holds for every pair with $\delta>0$; see Lemma 1. So 5 also gives
$\sigma(k)+1/r^*<1$.)

**Lemma 1 (frames contain the cycles).** Let $\{a,b\}$ be a 2-cycle with $b<a$, $b\le x$, $p:=P^+(b)\in(P_1,2P_1]$ and
$r:=P^+(a)\in(P_2,2P_2]$. Write $b=mp$, $a=kr$. Then $(m,k)\in\mathfrak F(x;P_1,P_2)$, with $p^*=p$ and $r^*=r$, and the map
$\{a,b\}\mapsto(m,k)$ is injective.

**Theorem B (many admissible frames).** Let $\alpha,\beta\in(0,1)$, put $\mu:=\min(\alpha,\beta)$, and assume
$$7\,(1-\max(\alpha,\beta))>12\,\mu .\tag{H}$$
(H) holds whenever $\alpha+\beta+\mu<1$, since then $1-\max(\alpha,\beta)>2\mu$. On the diagonal $\alpha=\beta=t$, (H) means $t<7/19$.
Then there are constants $C=C(\alpha,\beta)$ and $x_0(\alpha,\beta)$ such that for $x\ge x_0$
$$\sum_{\substack{P_1,P_2\ \text{dyadic}\\ P_1\in[x^\alpha(\log x)^{-C},\,x^\alpha(\log x)^{C}]\\ P_2\in[x^\beta(\log x)^{-C},\,x^\beta(\log x)^{C}]}}\#\mathfrak F(x;P_1,P_2)\ \ge\ x^{\,2-\alpha-\beta-\mu}\,\exp\bigl(-4(\log_2x)^2\bigr).$$
("Dyadic" means $P_i\in\{2^j\}$.) There are $O((\log_2x)^2)$ dyadic pairs, so some single box $(x;P_1,P_2)$ in the range has
$$\#\mathfrak F(x;P_1,P_2)\ \ge\ x^{\,2-\alpha-\beta-\mu}\exp(-5(\log_2x)^2)=x^{\,2-\alpha-\beta-\mu-o(1)}.$$

**Corollary C (the barrier).** Fix $0<t<1/3$. For every large $x$ there is a box with $P_1,P_2=x^{t+o(1)}$ such that
$\#\mathfrak F(x;P_1,P_2)\ge x^{2-3t-o(1)}=x^{1+(1-3t)-o(1)}$. Consequently, any argument that bounds the number of 2-cycles in a
box by the number of pairs satisfying conditions that every admissible frame satisfies (in particular: injectivity of
$\{a,b\}\mapsto(m,k)$ plus the size, coprimality, largest-prime and near-miss constraints) cannot give a bound below
$x^{2-3t-o(1)}$ for that box. Since that exceeds $x^{1+\eta}$ ($\eta=1-3t>0$), such an argument cannot even give the
trivial bound $x$ there, let alone $x^{1-\varepsilon}$. More generally, in the box $(\alpha,\beta)$ the frame method is
limited to $x^{2-\alpha-\beta-\mu-o(1)}$ throughout the region $\alpha+\beta+\mu<1$. This is the count one expects heuristically for near-miss pairs in the box (a bounded density of $\sigma(m)\sigma(k)$ near $1$ at scale $x^{-\mu}$); Theorem B proves the matching lower bound only.

The analytic inputs are only these: Huxley's prime number theorem in short intervals, the prime number theorem, and Mertens. No
limit-law (Erdős–Wintner) or anticoncentration input is used. The target value $1$ causes no difficulty for a lower bound;
it only forces the frames to be large (Lemma 8). "Large $x$" includes the explicit threshold of Lemma 4 (the Huxley step needs $Q\gtrsim3.3\cdot10^{15}$).

## 1. Proof of Lemma 1

By Lemma 1 of `NOTES.md`, $a,b$ are squarefree, coprime and $\sigma(a)\sigma(b)=1$, and $\sigma(b)>1$ because $b<a$. Neither $a$ nor $b$ is prime
(Proposition 4 of `SHARPER.md`), so $m,k\ge2$, and they are squarefree and coprime (1). By the proof of Proposition 4 of `SHARPER.md`, $kr-m'p=m$ and $mp-k'r=k$, and
$\Delta=mk-m'k'\ne0$, and the map $\{a,b\}\mapsto(m,k)$ is injective. Solving the $2\times2$ system by Cramer's rule gives
$p=(mk'+k^2)/\Delta$ and $r=(m'k+m^2)/\Delta$. Since $m'=m\sigma(m)$ and $k'=k\sigma(k)$, we get $\Delta=mk\delta$, which gives the
second expressions in 3. Since $p,r>0$ and $mk'+k^2>0$, we get $\Delta>0$ (2). Conditions 3 and 4 hold by hypothesis and because
$P^+(m)<p$ etc. Condition 5 is $\sigma(b)>1$.

*Identity.* Put $A=\sigma(k)+k/m$ and $B=\sigma(m)+m/k$. Then $AB-\sigma(k)B-\sigma(m)A=1-\sigma(m)\sigma(k)=\delta$. Dividing by $AB/\delta=p^*r^*\delta$
gives $\delta=\sigma(k)/p^*+\sigma(m)/r^*+1/(p^*r^*)$, i.e. $(\sigma(m)+1/p^*)(\sigma(k)+1/r^*)=1$. $\square$

## 2. Cited results (exact statements)

* **[Hux] Huxley's theorem.** M. N. Huxley, *On the difference between consecutive primes*, Invent. Math. 15 (1972) 164–170.
  For each fixed $\varepsilon>0$, $\pi(y)-\pi(y-h)=(1+o(1))\,h/\log y$ as $y\to\infty$, uniformly for $y^{7/12+\varepsilon}\le h\le y$.
  We use $\varepsilon=1/24$ in the form: there is an absolute $y_0$ such that $\pi(y)-\pi(y-h)\ge h/(2\log y)$ for $y\ge y_0$ and
  $y^{5/8}\le h\le y$. (The statement was checked against two secondary sources, the 2024 arXiv paper 2407.05651 and the
  2025 arXiv paper 2512.02174, which quote it in this form; Huxley's paper itself was not read. Guth–Maynard (2024) improve
  $7/12$ to $17/30$. Any fixed exponent $<2/3$ suffices here.)
* **PNT.** $\pi(2Y)-\pi(Y)\ge Y/(2\log Y)$ for $Y\ge Y_0$.
* **Mertens.** $\sum_{\ell\le y}1/\ell=\log_2y+M+O(1/\log y)$.

## 3. Parameters and the four lemmas

Fix $\alpha,\beta$ satisfying (H); constants such as $Q_*$ and $x_0$ depend on $(\alpha,\beta)$. Let $\theta:=3/4$, and note $\theta/(1-\theta^2)=12/7$ and $\theta^2/(1-\theta^2)=9/7$. Put
$$P:=x^{\mu},\qquad c_m:=\frac{1-\alpha}{\mu},\quad c_k:=\frac{1-\beta}{\mu},\qquad \eta:=\tfrac12\bigl(\min(c_m,c_k)-\tfrac{12}7\bigr)>0\ \text{(by (H))}.$$
$Q_*$ denotes a sufficiently large constant; it depends on $(\alpha,\beta)$ (through $\mu$ and the number $K_m+K_k\approx1/\mu$ of fillers). Its requirements are collected as they arise:
$Q_*\ge\max(y_0,\,277,\,90^3)$, $Q_*\ge3.3\cdot10^{15}$ (the step $0.348\,Q^{2/3}\ge(2Q)^{5/8}$ of Lemma 4), $Q_*>0.89/D_s$ (Lemma 5), and the Mertens and Huxley thresholds below. Let
$$Q_j:=P^{\theta^j}\ (j\ge0),\qquad L:=\max\{j:\ Q_j\ge Q_*\}.$$
So $Q_0=P$, $Q_{j-1}=Q_j^{4/3}$ exactly, $Q_L\in[Q_*,Q_*^{4/3})$, and $L\le\log(\log P/\log Q_*)/\log(4/3)+1\le 3.5\log_2x$ for large $x$.
The **blocks** $\mathcal Q_j:=(Q_j,2Q_j]$ ($1\le j\le L$) are pairwise disjoint, because $2Q_j<Q_j^{4/3}=Q_{j-1}$. Pins with $j$ odd go into
$m$, pins with $j$ even into $k$.

**Windows.** $W_j:=[0.6/Q_j,\ 0.9/Q_j]$ for $0\le j\le L$.

**Lemma 4 (one pin).** Let $Q\ge Q_*$ and $Q':=Q^{4/3}$. Let $M,K$ be coprime squarefree integers with $\sigma(M)\in[1,1.06]$,
$\sigma(K)\in[0.94,1]$ and $D:=1-\sigma(M)\sigma(K)\in[0.6/Q,0.9/Q]$. Let $c:=\sigma(K)$ (pin into $M$) or $c:=\sigma(M)$ (pin into $K$),
so $c\in[0.94,1.06]$. Then every prime $q$ with $D-c/q\in[0.6/Q',0.9/Q']$ lies in $(Q,2Q)$, and the number of such primes $q$
not dividing $MK$ is at least $Q^{2/3}/(6\log 2Q)-\omega_Q(MK)$, where $\omega_Q(n):=\#\{\ell\mid n:\ell\in(Q,2Q)\}$.
After the pin, the new deficit is exactly $D-c/q$, since $(\sigma(M)+1/q)\sigma(K)=\sigma(M)\sigma(K)+\sigma(K)/q$, and likewise on the other side.

*Proof.* The condition is $q\in I:=[\,c/(D-0.6/Q'),\ c/(D-0.9/Q')\,]$ (both denominators are positive, see below, and $q\mapsto D-c/q$ is
increasing). Since $Q^{1/3}\ge90$, we have $D-0.9/Q'\ge 0.6/Q-0.9/Q^{4/3}\ge0.59/Q$. Hence:
- the left end is $\ge c/D\ge0.94Q/0.9>Q$;
- the right end is $\le1.06Q/0.59<1.8Q$;
- the length is $|I|=\dfrac{0.3\,c/Q'}{(D-0.6/Q')(D-0.9/Q')}\ge\dfrac{0.3c}{Q'D^2}\ge\dfrac{0.3\cdot0.94}{0.81}\,Q^{2-4/3}\ge0.348\,Q^{2/3}.$

Let $y$ be the right end of $I$, so $y\in(Q,2Q)$, and let $h:=|I|$. For $Q\ge Q_*$ (this step needs $Q\ge3.3\cdot10^{15}$) we have $h\ge0.348Q^{2/3}\ge(2Q)^{5/8}\ge y^{5/8}$ and $h<y$. So [Hux] gives
$\pi(y)-\pi(y-h)\ge h/(2\log y)\ge Q^{2/3}/(6\log2Q)$. Removing the primes dividing $MK$ in $(Q,2Q)$ gives the claim. $\square$

**Lemma 5 (base pair).** Let $s_k:=\prod_{7\le\ell\le271}\ell$. By exact rational computation (55 primes; `check_seed.py` in `../reviews/two-cycles-barrier/` repeats it),
$\frac{31}{30}\sigma(s_k)<1\le\frac{31}{30}(\sigma(s_k)+\frac1{277})$, and $D_s:=1-\frac{31}{30}\sigma(s_k)=0.0024130\ldots$, $\sigma(s_k)=0.96540\ldots$
For every $Q\in[Q_*,Q_*^{4/3}]$ there is a squarefree $k_0$ with $s_k\mid k_0$, $\gcd(k_0,30)=1$, all prime factors of $k_0/s_k$ in
$G_Q:=(4Q,\,Q^{4/3}/2)$, and, with $m_0:=30$,
$$D_0:=1-\sigma(m_0)\sigma(k_0)\in[0.62/Q,\ 0.89/Q],\qquad \sigma(m_0)=\tfrac{31}{30},\qquad \sigma(k_0)\in[0.9654,\ 30/31).$$
In particular, no prime factor of $m_0k_0$ lies in any block $\mathcal Q_j$ when $Q=Q_L$: the primes $\le271$ are $<Q_L$, and
$G_{Q_L}$ lies strictly between $\mathcal Q_L$ and $\mathcal Q_{L-1}=(Q_L^{4/3},2Q_L^{4/3}]$. Also $m_0k_0\le\exp(2Q_*^{16/9})$.

*Proof (greedy).* Run through the primes $\ell\in G_Q$ in increasing order, starting from $K:=s_k$ (so the deficit starts at $D_s$),
and adjoin $\ell$ to $K$ iff the deficit stays $\ge0.62/Q$ afterwards. Adjoining $\ell$ lowers the deficit by
$\frac{31}{30\ell}<0.26/Q$, since $\ell>4Q$. So, as long as the deficit is $>0.89/Q$, every prime is adjoined, because $0.89-0.26>0.62$.
The deficit never drops below $0.62/Q$. By Mertens, $\frac{31}{30}\sum_{\ell\in G_Q}1/\ell\to\frac{31}{30}\log\frac43>0.29>D_s$ as $Q\to\infty$,
so for $Q\ge Q_*$ the deficit reaches $\le0.89/Q$ before $G_Q$ is exhausted. It starts at $D_s>0.89/Q$, because $Q_*>0.89/D_s$.
Since the deficit stays positive, $\sigma(k_0)<30/31$. $\square$

**Lemma 6 (fillers).** Let $K\ge1$, $Y$ large, and $E$ a set of $\le e$ primes. The integers $n=\ell_1\cdots\ell_K$ with distinct
primes $\ell_i\in(Y,2Y]\setminus E$ lie in $(Y^K,2^KY^K]$. There are at least $(Y/(2\log Y)-e-K)^K/K!\ge Y^K/(K!(3\log Y)^K)$ of
them for $Y\ge Y_0(e,K)$. For each such $n$, $\sigma(n)\le K/Y$. (Immediate from PNT.)

**Filler sizes.** Let $A_m:=\sum_{j\le L,\ j\text{ odd}}\theta^j\le12/7$ and $A_k:=\sum_{j\le L,\ j\text{ even}}\theta^j\le9/7$, and
$\Pi_m^{\rm nom}:=P^{A_m}=\prod_{j\text{ odd}}Q_j$, $\Pi_k^{\rm nom}:=P^{A_k}$. Fix $C_0$ (chosen in §4). Let
$$X_m:=x^{1-\alpha}(\log x)^{-C_0},\quad X_k:=x^{1-\beta}(\log x)^{-C_0},\quad F_m:=\frac{X_m}{m_0\Pi^{\rm nom}_m},\quad F_k:=\frac{X_k}{k_0\Pi^{\rm nom}_k}.$$
Then $v_m:=\log F_m/\log P=c_m-A_m-o(1)\ge2\eta-o(1)\ge\eta$, and likewise $v_k\ge\eta$; also $v_m\le c_m$ and $v_k\le c_k$. Put
$K_m:=\lceil v_m/0.8\rceil$ and $Y_m:=F_m^{1/K_m}=P^{v_m/K_m}$. If $v_m\le0.8$ then $K_m=1$ and $v_m/K_m=v_m\ge\eta$. Otherwise
$v_m/K_m>0.4$. So $Y_m\in[P^{\min(\eta,0.4)},P^{0.8}]$ and $K_m\le c_m/0.8+1$. The same holds for $k$. The fillers are $n_m$ from Lemma 6
with $(K_m,Y_m)$ and $n_k$ with $(K_k,Y_k)$, avoiding the primes of $m_0k_0$ (automatic, since they are $<Q_*^{2}<Y$) and, for
$n_k$, the primes of $n_m$.

## 4. Proof of Theorem B

**Construction.** Let $x$ be large and let $(m_0,k_0)$ be the base pair of Lemma 5 with $Q=Q_L$. A *valid tuple* is
$(n_m,n_k,q_L,q_{L-1},\dots,q_1)$ built in this order:
1. $n_m,n_k$ fillers as above. The state is $M=m_0n_m$, $K=k_0n_k$. Its deficit is $D_0-O(P^{-\min(\eta,0.4)})\in[0.6/Q_L,0.9/Q_L]=W_L$,
   because $Q_L<Q_*^{4/3}$ is bounded while the shift is $\le(K_m+K_k+1)\cdot 1.1/\min(Y_m,Y_k)\to0$.
2. For $j=L,L-1,\dots,1$: $q_j$ is a prime, not dividing the current $MK$, with the new deficit in $W_{j-1}$. It is adjoined to $M$
   if $j$ is odd and to $K$ if $j$ is even.

The final pair is $(m,k)=(M,K)$.

**The hypotheses of Lemma 4 hold at every step.** For step $j$ apply Lemma 4 with $Q=Q_j$, $Q'=Q_{j-1}=Q_j^{4/3}$:
- by induction, the deficit before step $j$ is in $W_j$;
- every pin satisfies $q_i>Q_i$, and the $Q_i$ grow super-geometrically, so $\sum_{i}1/q_i\le\sum_{i\le L}1/Q_i\le2/Q_*$;
- fillers add $\le K/Y=o(1)$;
- hence throughout, $\sigma(M)\in[31/30,\,31/30+0.01]\subset[1,1.06]$ and $\sigma(K)\in[0.9654,\,0.978]\subset[0.94,1]$, using Lemma 5.

By Lemma 4, $q_j\in(Q_j,2Q_j)\subset\mathcal Q_j$. The current $MK$ has no prime in $\mathcal Q_j$ except possibly filler primes, because
base primes avoid the blocks and earlier pins lie in other, disjoint blocks. So $\omega_{Q_j}(MK)\le K_m+K_k$, and the number of
choices for $q_j$ is
$$\ge \frac{Q_j^{2/3}}{6\log2Q_j}-(K_m+K_k)\ \ge\ \frac{Q_j^{2/3}}{7\log 2Q_j}.$$

**The final pair is an admissible frame.**
- (1) Squarefree and coprime by construction.
- (2), (3) The final deficit is $\delta\in W_0=[0.6/P,0.9/P]$. So $p^*=(\sigma(k)+k/m)/\delta>\sigma(k)/\delta\ge0.94P/0.9>P$, and similarly
  $r^*>1.03P/0.9>P$.
- *Sizes.* $\Pi_m:=\prod_{j\text{ odd}}q_j\in[\Pi_m^{\rm nom},2^L\Pi_m^{\rm nom}]$, so $m=m_0n_m\Pi_m\in(X_m,\,2^{K_m+L}X_m]$, and likewise
  $k\in(X_k,2^{K_k+L}X_k]$. Hence $k/m\in x^{\alpha-\beta}[2^{-K_m-L},2^{K_k+L}]$. Since $2^L\le(\log x)^{2.5}$, $K_m,K_k=O(1)$ and
  $\sigma(m),\sigma(k)\in[0.94,1.06]$, the formulas in 3 give
  $p^*\in[x^\alpha(\log x)^{-3},x^\alpha(\log x)^{3}]$ and $r^*\in[x^\beta(\log x)^{-3},x^\beta(\log x)^{3}]$ in both cases $\alpha\ge\beta$ and $\alpha<\beta$:
  - if $\alpha\ge\beta$ then $P=x^\beta$, $p^*\asymp(1+k/m)x^\beta$ and $r^*\asymp(1+m/k)x^{\beta}$;
  - if $\alpha<\beta$, symmetrically.

  So condition 3 holds for one of the dyadic pairs $(P_1,P_2)$ in the range, with $C=4$.
- (4) Every prime of $m$ or $k$ is $\le\max(2Y,2Q_1,Q_*^{2})\le2P^{0.8}<P<\min(p^*,r^*)$. Also
  $mp^*\le2^{K_m+L}X_m\,x^\alpha(\log x)^3\le x$ once $C_0\ge6$.
- (5) $\sigma(m)\ge31/30>1$.

**Multiplicity.** Fix $x$, so $(m_0,k_0)$ is fixed. Given a final pair $(m,k)$, a valid tuple producing it is determined by
choosing, for each odd $j$, which prime of $m/m_0$ in $\mathcal Q_j$ is $q_j$ (the rest of $m/m_0$ is $n_m$), and similarly for $k$.
Block $\mathcal Q_j$ contains the pin and $f_j$ filler primes, with $\sum f_j\le K_m$. So there are at most
$\prod(1+f_j)\le2^{K_m}$ choices on the $m$ side and $\le 2^{K_m+K_k}=O(1)$ in all.

**Counting.** The number of valid tuples is at least
$$N_{\rm fill}(m)\,N_{\rm fill}(k)\prod_{j=1}^L\frac{Q_j^{2/3}}{7\log2Q_j}.$$
- Since $Q_j^{2/3}=Q_j\cdot Q_j^{-1/3}=Q_j\cdot Q_j/Q_{j-1}$, we get
  $\prod_jQ_j^{2/3}=\Pi^{\rm nom}_m\Pi^{\rm nom}_k\cdot Q_L/P\ge\Pi^{\rm nom}_m\Pi^{\rm nom}_k/P$.
- By Lemma 6, $N_{\rm fill}(m)\ge F_m/(K_m!(3\log P)^{K_m})$, and similarly for $k$.

Hence
$$\#\{\text{valid tuples}\}\ \ge\ \frac{X_mX_k}{m_0k_0\,P}\cdot\frac{1}{K_m!K_k!(3\log P)^{K_m+K_k}}\cdot\prod_{j\le L}\frac1{7\log 2P}.$$
Now $X_mX_k/P=x^{2-\alpha-\beta-\mu}(\log x)^{-2C_0}$ and $m_0k_0=O(1)$. Also
$(7\log2P)^{L}\le\exp\bigl(3.5\log_2x\cdot(\log_2x+O(1))\bigr)\le\exp(3.6(\log_2x)^2)$. Dividing by the multiplicity $O(1)$ and absorbing the powers of
$\log x$ gives at least $x^{2-\alpha-\beta-\mu}\exp(-4(\log_2x)^2)$ distinct admissible frames, each lying in one of the dyadic boxes
of the stated range. The pigeonhole statement follows. $\blacksquare$

*Proof of Corollary C.* Take $\alpha=\beta=t<1/3$; (H) holds since $t<7/19$. If $S\supseteq\mathfrak F(x;P_1,P_2)$, then by Lemma 1
$\#\{\text{cycles in the box}\}\le\#\mathfrak F\le\#S$, and $\#S\ge x^{2-3t-o(1)}$ by Theorem B. $\square$

## 5. Remarks, limits, and what is not proved

1. **Which methods are limited.** Exactly those whose bound for a box would also be a valid upper bound for
   $\#\mathfrak F(x;P_1,P_2)$, i.e. arguments using only conditions 1–5 of Definition 1. These include the frame count of Proposition 4 of `SHARPER.md`
   ($x^{2-\alpha-\beta}$) and any refinement by the near-miss condition. In the region $\alpha+\beta+\mu<1$ no such
   argument can go below $x^{2-\alpha-\beta-\mu-o(1)}$, which is $>x$. **Not limited:**
   - arguments that use integrality, $\Delta\mid mk'+k^2$, or its consequences (primality of $p^*$, sieving $p^*$ or $N_p$, as in the pattern sieve of `NOTES.md`, `SHARPER.md` and `LOG_POWERS.md`);
   - congruence-based methods (parity, mod-8/16 laws, Legendre conditions, the congruences $a\equiv b/\ell$), which are consequences of integrality;
   - arguments that combine different boxes with different methods;
   - arguments using properties of cycles that are not frame properties.

   Our frames are special: for example $30\mid m$, they contain one prime in each block, and $s_k\mid k$. So a method that uses an
   extra constraint our frames violate is not covered. The theorem is a lower bound for $\#\mathfrak F$, not for anything about 2-cycles.
2. **Loss.** The loss $\exp(O((\log_2x)^2))$ comes from the $\asymp\log_2x$ pins, each costing $\log Q_j$. Choosing adaptive scales,
   with pins anywhere in $(Q,Q^{1+\eta}]$, so that a positive proportion of integers qualifies at each level, should reduce it to
   $(\log x)^{-C}$. HEURISTIC, not proved.
3. **Range.** Theorem B covers the whole region $\alpha+\beta+\mu<1$, which is where the barrier is non-trivial ($>x$). With Huxley's
   $7/12$, any $\theta\in(12/17,1)$ works in Lemma 4. The constraint (H) comes from fitting the pins into $m$ and $k$.
4. **Upper bound (not proved), and a caution.** The matching upper bound $\#\mathfrak F\ll x^{2-\alpha-\beta-\mu+o(1)}$ is not proved. **A uniform anticoncentration
   route to it is false:** by the Erdős–Kátai limit law (as stated in Koukoulopoulos, Acta Arith. 162 (2014), Thm 1.1), the concentration function of
   $\sum_{\ell\mid n}1/\ell$ at scale $\varepsilon$ is $\asymp1/\log(1/\varepsilon)\gg\varepsilon$ (atoms). So any upper bound for $\#\mathfrak F$ of the expected size must use the
   specific target $1$, the $x$-dependent window and the coprime two-dimensional structure; pinning the largest prime of $m$ alone gives nothing when that prime
   is $\asymp P$, since the window then covers the whole block. Not attempted further.
5. **Target 1 is not an obstruction for lower bounds, but it forces size.** See Lemma 8: any frame with $\delta\le0.01$ has $mk>10^{105}$.

**Lemma 8 (frames are huge).** If $m,k$ are coprime squarefree with $\sigma(m)\sigma(k)\ge0.99$ (so $\delta\le0.01$), then
$\sigma(mk)=\sigma(m)+\sigma(k)\ge2\sqrt{0.99}=1.98997\ldots$ The reciprocals of the first 55 primes (up to 257) sum to $1.98753\ldots$, which
is smaller (computed in floating point; the margin is $2\cdot10^{-3}$). Hence $\omega(mk)\ge56$, and
$mk\ge\prod_{i\le56}p_i>10^{105}$, so $\max(m,k)>10^{52}$.
*Proof.* AM–GM, and the fact that a squarefree $n$ with $\omega(n)=w$ has $\sigma(n)\le\sum_{i\le w}1/p_i$ and $n\ge\prod_{i\le w}p_i$. $\square$
(This explains why direct enumeration finds no coprime near-miss frames at accessible sizes; see §6.)

## 6. Numerics (`nearmiss_count.py`, `nearmiss_count.out`; all numerics here are illustrations, not part of any proof)

Exact enumeration of the box $m,k\in(X,2X]$, squarefree, $P^+<P$, $\sigma(m)>1>\sigma(m)\sigma(k)$, $p^*,r^*\in(P,2P]$, for
$(X,P)=(10^6,100),(4\cdot10^6,158.7)$ ($t=0.25$) and $(3\cdot10^5,220),(10^6,372),(3\cdot10^6,537)$ ($t\approx0.3$).
* **Coprime frames: 0 in every case.** This is forced, by the argument of Lemma 8. Here $m,k\le8\cdot10^6<2\cdot3\cdots19$, so
  $\omega(m),\omega(k)\le7$ and $\sigma(m)+\sigma(k)\le\sum_{i\le14}1/p_i<1.68$. But $p^*>P\ge100$ forces $\delta<(1+k/m)/P\le0.03$, and
  AM–GM then needs $\sigma(m)+\sigma(k)\ge2\sqrt{0.97}>1.96$. So the asymptotic regime of
  Theorem B is far beyond direct computation, and **no numerical test of the coprime count is possible at these sizes.**
* **Without the gcd condition:** 14 809; 179 981; 14 738; 68 002; 580 288 frames. Normalised by $\#M\#K/P$ (the "density × window"
  prediction), the ratios are 0.370, 0.326, 0.455, 0.266, 0.360: stable to within a factor of 2 across sizes.
* **Free shell density:** $S(w)/(\#M\#K\,w)$ at $w=0.02$ versus $w=3/P$: $0.655/0.628$, $0.512/0.511$, $0.785/0.812$, $0.484/0.418$,
  $0.569/0.560$. So $\sigma(m)\sigma(k)$ has a roughly constant density just below $1$ down to scale $1/P$ at these sizes (HEURISTIC support for
  the density form of the count; it is not used in the proof).
* *Heuristic constant.* The natural guess for the coprime count is $\#\mathfrak F\approx g\cdot\#M\#K\cdot\frac{c}{P}$, with $g$ the density of the
  product $\sigma(m)\sigma(k)$ at $1^-$ among coprime admissible pairs. That density cannot be estimated at accessible sizes (Lemma 8).
  HEURISTIC; not computed.

## 7. Prior work

Searched (2026-11-28): concentration and small-scale distribution of $\sum_{p\mid n}1/p$; Erdős–Wintner at small scales;
Koukoulopoulos; Bayless–Kinlaw / Lichtman (reciprocal sums of primitive non-deficient numbers); amicable-number upper bounds.
* *Read:* only abstracts and listings. Koukoulopoulos, "On the concentration of certain additive functions", Acta Arith. 162 (2014)
  223–241 (abstract: **upper** bounds on concentration, Erdős–Kátai conjecture for $\sum(\log p)^{-c}$). Lichtman, arXiv 1801.01925 (abstract).
  Secondary statements of Huxley's theorem (arXiv 2407.05651, 2512.02174). Pollack, *Amicable numbers*, arXiv 2610.05661 (2026): a new **upper** bound only; no barrier or
  lower-bound statement in the abstract.
* *Seen cited only:* Erdős–Kátai 1979; Pomerance 1981 / 2015 (amicable numbers); Bayless–Kinlaw (not found by search).
* No result was found that gives **lower** bounds for the number of integers (or pairs) with an additive function in a window of
  power-small width around a fixed target, and no "method barrier" statement for amicable-number upper bounds. The device used
  here, iteratively pinning the largest remaining prime in a short interval with scales $Q_{j-1}=Q_j^{4/3}$, is elementary and very
  likely folklore in related constructions (greedy Egyptian-fraction constructions with primes). **Novelty: unclear; no prior statement of Theorem B was found.** The search was limited;
  a specialist check is advisable before any claim of novelty.
