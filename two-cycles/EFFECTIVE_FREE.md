# Effective bounds for 2-cycles, third form (Theorem E″): free windows

Date 2026-11-28. Claim C63 (Theorem E″). Status: REFEREED, computational (an independent exact recompute; the review is
`../reviews/two-cycles-effective-free/REVIEW.md`). Builds on `EFFECTIVE.md` (Theorem E′, C63), `WINDOW.md` (C62) and Lemma F of
`FREE_WINDOWS.md` (C69). Code: `effective_free/lemS3.py` (certified Lemma S), `effective_free/effective3.py` (driver: optimiser +
certifier), `effective_free/test_lemS3.py` (exhaustive check). Outputs in `effective_free/`: `run100_e2.out`, `run200_e2.out`
(the claimed rows, with the Brun–Titchmarsh form of `EFFECTIVE.md`), `test_lemS3.out`, and the instance files `inst_100_e2.json`,
`inst_200_e2.json` (every window used, as exact integers, for an independent recheck).

**Claimed values (C63):** N(10^100) ≤ 10^95.52 and N(10^200) ≤ 10^191.68 (the referee's exact recompute of the instances in
`inst_100_e2.json`, `inst_200_e2.json`; the driver's own certified values are 95.58 and 191.85). These use only inputs already
accepted for C63 (Brun–Titchmarsh in the form 4P/(dφ(d) log(2P/d²)) of `EFFECTIVE.md` Lemma B). Values computed with the
short-interval form of Yamada (arXiv:2312.16090, Theorem 2; a preprint) are smaller, but are not claimed here.

Notation as in `WINDOW.md` and `EFFECTIVE.md` (written E′ below): ## 0. What changed relative to Theorem E′

1. **Free windows (Lemma F of `FREE_WINDOWS.md`) as separate count instances.** For each dyadic index $i$ of $p$ there may be, besides the
   Prop-3.1 window of E′, a second Count-1 window $(D,\,D\cdot2^{J_F(i)+1}]$ with its own $D$; it catches every cycle of
   every pair $(i,j)$ with $j\le J_F(i)$, with no coupling to the other member. Symmetrically for Count 2. (E′'s W1/W2
   were the special case in which the Prop-3.1 window itself happens to be wide enough.)
2. **Asymmetric Prop-3.1 windows** (separate parameters for the $a$-side and the $b$-side; E′ used one formula for both).
3. **The F_b condition corrected and relaxed:** a $b$-window $(E_1,E_2]$ needs only $E_1<b$; we use $E_1\le2^{i+1}$ or
   $E_1\le2^j/X$ (E′'s W2 required $XE_1\le2^j$).
4. **Brun–Titchmarsh.** The claimed rows use E′'s form $4P/\log(2P/d^2)$ (`--bt=e2`). The driver also supports Yamada's
   short-interval form (arXiv:2312.16090, Thm 2), factor $2P/(\log(P/d^2)+0.8601)$ (`--bt=yam`); values with that form are not
   claimed.
5. **Certified numerics throughout** (one-sided interval arithmetic; §2), log space (no overflow at $10^{1000}$), exact
   coverage checks, interval final sums. Lemma S uses the tighter divisor $v_{k-1}$ and $\lambda$ up to 40.
6. No patches: every pair is covered by (F_a), (F_b) or (P31) (asserted exactly in the run).

Nothing else of E′ changes: smooth cofactors, Lemma S, the $\sigma$-buckets, the smooth parts.

## 1. Theorem E″

**Theorem E″.** Let $x=10^K$, integers $t_0,t_0'\ge1$, and for each $i\in[t_0,I]$ a finite set $\mathcal A_i$ of integer windows
$(D_1,D_2]$, $1\le D_1<D_2$, and for each $j\in[t_0',J]$ a finite set $\mathcal B_j$ of integer windows $(E_1,E_2]$. Suppose the
**coverage condition** holds: for every pair $(i,j)\in[t_0,I]\times[t_0',J]$ at least one of
- **(F_a)** some $(D_1,D_2]\in\mathcal A_i$ has $D_1\le\max(2^{i+1},2^j)$ and $D_2\ge2^{j+1}D_1$;
- **(F_b)** some $(E_1,E_2]\in\mathcal B_j$ has ($E_1\le2^{i+1}$ or $XE_1\le2^j$) and $E_2\ge2^{i+1}E_1$;
- **(P31)** some $(D_1,D_2]\in\mathcal A_i$ with $D_1\le\max(2^{i+1},2^j)$ and some $(E_1,E_2]\in\mathcal B_j$ satisfy
  $\bigl(X k_aD_1/D_2+k_bE_1/E_2\bigr)D_1E_1\le1$, where $k_a=\max\{k\ge0:(D_2/D_1)^k<Xx\}$, $k_b=\max\{k\ge0:(E_2/E_1)^k<x\}$.

Then
$$N(x)\le2\Bigl[\mathrm{Sm}_b+\mathrm{Sm}_a+\sum_{i=t_0}^{I}\sum_{(D_1,D_2]\in\mathcal A_i}M_1(2^i)\,S'(2^i;D_1,D_2)
+\sum_{j=t_0'}^{J}\sum_{(E_1,E_2]\in\mathcal B_j}M_2(2^j)\,S'(2^j;E_1,E_2)\Bigr],$$
with $\mathrm{Sm}_b,\mathrm{Sm}_a,M_1,M_2$ exactly as in E′ §§3–4 (bounded by Lemma S) and $S'$ the Lemma B′ bound (§3).

*Proof.* Split $\mathcal C(x)$ as E′ §5: $p\le2^{t_0}$ ($\le\mathrm{Sm}_b$), else $r\le2^{t_0'}$ ($\le\mathrm{Sm}_a$), else the cycle has a unique pair
$(i,j)$ with $t_0\le i\le I$, $t_0'\le j\le J$ ($p\le b\le x$, $r\le a\le Xx$). Facts used for such a cycle: $b$ is not prime (`WINDOW.md` §1),
so $m\ge2$ and $b\ge2p>2^{i+1}$; $a>b$; $a\ge r>2^j$; $a=b\sigma(b)\le Xb$, so $b\ge a/X>2^j/X$.
- If (F_a) holds: $D_1<a$ (as $a>2^{i+1}$ and $a>2^j$), and $T:=2^{j+1}\ge r=P^+(a)$, $T\ge2$. By Lemma F (`FREE_WINDOWS.md` §2, use (i): $n=a$),
  $a$ has a divisor in $(D_1,TD_1]\subseteq(D_1,D_2]$. So the cycle is counted by the Count-1 instance $(i;D_1,D_2)$.
- If (F_b) holds: $E_1<b$ (as $b>2^{i+1}$ and $b>2^j/X$), $T:=2^{i+1}\ge p=P^+(b)$; Lemma F gives a divisor of $b$ in
  $(E_1,E_2]$: counted by the Count-2 instance $(j;E_1,E_2)$.
- If (P31) holds: `WINDOW.md` Proposition 3.1 with $T_a=D_2/D_1$, $T_b=E_2/E_1$, $X\ge\sigma(b)$; $D_1<a$ as above; $k_a$ bounds the number of
  primes of $a$ above $T_a$ (each is $>T_a$ and their product is $\le a\le Xx$, so $T_a^k<Xx$), likewise $k_b$ with $b\le x$
  (the strict inequality $T^k<\cdot$ holds because the product of $k$ primes $>T$ exceeds $T^k$). (3.1) is the displayed
  inequality multiplied by $D_1E_1>0$. So $a$ has a divisor in $(D_1,D_2]$ or $b$ has one in $(E_1,E_2]$.

Each Count-1 instance $(i;D_1,D_2)$ counts at most $M_1(2^i)S'(2^i;D_1,D_2)$ cycles with $p\in(2^i,2^{i+1}]$ whose $a$ has a divisor in
the window, whatever $j$ is (E′ Lemma C, refereed, with Lemma B replaced by Lemma B′); same for Count 2 (E′ Lemma C, mirror,
with the $\sigma$-buckets). Every cycle of every pair is counted by at least one instance; summing all instances (not a
union over pairs) bounds the third class. $\square$

*Remarks.* (i) Every instance is charged once, however many pairs it covers; this is why the free window costs only one
term per index: for fixed $i$ the free windows wanted by the pairs $(i,j)$, $j\le J_F(i)$, are nested, and the widest serves all.
(ii) (F_a) is the free window of `FREE_WINDOWS.md` with $T$ the top of the dyadic block of $r$; E′'s W1 is the case $(D_1,D_2]$ = the Prop-3.1 window.
(iii) Pairs with $i>I$ or $j>J$ are empty.

## 2. Certified numerics (what is computed how)

**Rounding model** (one-sided interval arithmetic: upper endpoints of nonnegative quantities). IEEE-754 $+,\times,/$ are
correctly rounded; a sum or dot product of $n$ nonnegative doubles in any order has relative error $\le\gamma_n\le1.01nu$, $u=2^{-53}$
(Higham, *Accuracy and Stability*, Thm 3.1/§4.2), plus at most $2^{-1075}$ absolute per operation under gradual underflow.
After every such operation the code multiplies by $\mathrm{up}(n)=(1+(n+4)2^{-52})(1+2^{-50})^2$ and adds $(n+4)2^{-1060}$, which
dominates both errors including its own rounding. All maps in Lemma S are monotone with nonnegative coefficients, so by
induction every stored value bounds the exact quantity from above. Overflow/invalid raise. Transcendental constants:
$e^{-mh}$, $e^h-1$, $e^{-h}$, $\log2$, $\log Y_0$, $e^{\lambda/p}$ ($p\le1000$) are mpmath interval endpoints (150 bits) rounded outward to
doubles; $e^{y}\le1+y+y^2/2+0.19y^3$ for $0\le y\le0.1$ (used for $e^{\lambda/p}$, $p>1000$, $\lambda\le40$; remainder $\le\frac{y^3}6e^{y}\le0.1842y^3$);
$\log p$ for primes $\le10^7$ from numpy, **verified** against 100-bit mpmath for every prime (`verify_logs`, relative error $\le2^{-51}$),
then inflated/deflated by $(1\pm2^{-50})(1+2^{-50})^{\pm1}$. The grid step $h$ is a power of 2 ($1/64$ for $K\le300$, $1/32$ above), so $v_k=kh$
and all bin tests ($mh\le\log p$, $kh\ge\log t$) are exact comparisons of doubles. Logs of results: mpmath intervals.
**Lemma S** (E′ §1, with the recursion of its review): $F(t)\le\bigl(\sum_{j=1}^{k-1}hG_j+\Sigma_k\bigr)/v_{k-1}$ for $t\in(e^{v_{k-1}},e^{v_k}]$, $k\ge2$
(re-derived in `lemS3.py`'s docstring order: $\int_1^tF\,ds/s\le\sum_{j=1}^{k-1}hG_j+(\log t-v_{k-1})F(t)$). Primes $\le1000$ by the exact
knapsack, primes in $(1000,10^7]$ binned, primes in $(10^7,y]$ by partial summation with $\vartheta(t)<1.01624t$ (Rosser–Schoenfeld 1962, Thm 9) and
$\vartheta(10^7)$ from below. The long cell sums for large primes use exact block sums of positive terms (no prefix differences).
**Coverage:** exact integer arithmetic (Python big integers; $X$ as a Fraction), every pair, asserted.
**$S'$:** exact integer prefix sums of $\lceil2^{61}f(d)\rceil$, $f(d)=\mu^2(d)/(d\varphi(d))$, $d\le2^{24}$ (as in the review of E′), E′'s
Lemma B.2 tail beyond, mpmath intervals for the factors; the squarefree count beyond $2^{24}$ is bounded by the exact count of
integers prime to $4,9,25$.
**Final sum:** mpmath interval arithmetic; the claimed number is the upper endpoint of $\log_{10}$, rounded up to 2 decimals.
**Not certified (and not needed):** the parameter search (float model of $S$); it only chooses the windows, which are then
verified and evaluated exactly.

## 3. Lemma B′ (primes in one class mod $d^2$, short interval)

For $P=2^i$, integers $1\le D_1<D_2$ and any residues $c_d$:
$$\sum_{\substack{D_1<d\le D_2\\\mu^2(d)=1}}\#\{p\in(P,2P]:p\equiv c_d\ (d^2)\}\le\sum_{\substack{D_1<d\le d^*\\\mu^2(d)=1}}B(P,d)
+\frac P{\max(d^*,D_1)}+\#\{\text{sqfree }d\in(\max(d^*,D_1),D_2]\},$$
and the number of distinct primes counted on the left is $\le P$. Here, for the claimed rows, $B(P,d)=4P/(d\varphi(d)\log(2P/d^2))$ with
$d^*=\min(D_2,\lfloor\sqrt{2P}/e^2\rfloor)$: this is E′ Lemma B (the Montgomery–Vaughan form of Brun–Titchmarsh, as accepted for C63).
*Proof.* As E′ Lemma B. If $\gcd(c_d,d)>1$ the class has no prime $>d$, and $d\le d^*<P$. For $d>d^*$: $P/d^2+1$ integers and
$\sum_{d>d^*}d^{-2}<1/d^*$. $\square$
*Variant (not used for any claimed value).* Yamada, arXiv:2312.16090 (v1, 26 Dec 2023, a preprint), Theorem 2: for coprime integers
$k\ge1$, $a$ and positive reals $x,y$ with $y>k$, $\pi(x,x+y;k,a)<2y/(\varphi(k)(\log(y/k)+0.8601))$. With $x=y=P$, $k=d^2<P$ it gives
$B(P,d)=2P/(d\varphi(d)(\log(P/d^2)+0.8601))$ with $d^*=\min(D_2,\lfloor\sqrt P/e^2\rfloor)$; the driver option `--bt=yam` uses it.

## 4. Choice of the instances (free parameters; not part of the proof)

For each $x$ the driver chooses (float model, then everything is re-verified exactly):
- $a$-side Prop-3.1 windows $\log D_1(i)=\max(0,\min(\theta_a i\log2+c_a,\ i\log2-1))$, $\log(D_2/D_1)=\max(\log 2,\varphi_a i\log2+c'_a)$, and the
  same on the $b$-side with $(\theta_b,\varphi_b,c_b,c'_b)$ (floors applied; integer windows);
- the pairs not covered by these windows through (F_a), (F_b), (P31) are split by $j-i\le\delta$ (to a free $a$-window at $i$) or
  $j-i>\delta$ (to a free $b$-window at $j$), followed by a greedy local exchange; the free window at $i$ is
  $(D,\,D\,2^{J_F(i)+1}]$ with $J_F(i)$ the largest $j$ handed to it and $D\le2^{i+1}$ minimising the model cost; at $j$ it is
  $(E,\,E\,2^{I_F(j)+1}]$ with $E\le2^j/X$;
- $t_0,t_0'$, and all parameters, by coordinate descent plus 400 random local steps (120 for $K\ge500$, `--fast`).
The exact window lists are written to `inst_K_<bt>.json`; the certifier asserts the coverage condition for every pair
(counts in each `run*.out`).

## 5. Sanity check of Lemma S against exhaustive counts (`test_lemS3.py` → `test_lemS3.out`)
Exact weighted sums $\sum e^{\lambda\sigma(n)}$ over squarefree $2^s$-smooth $n\le t$ from a full sieve to $2\cdot10^7$, for 9 pairs $(t,s)$
($s=5,\dots,24$; $s=24$ exercises the large-prime partial-summation branch with $Y_0=10^7$), $\lambda\in\{0,3,8,15,30\}$, and 5 branch
configurations $(p_s,Y_0)\in\{(1000,10^7),(10,10^7),(10,10^3),(1000,2000),(2,100)\}$ (small $Y_0$ forces the large-prime branch).
**225/225 bounds hold.** Production setting $(1000,10^7)$: ratio bound/exact between 1.0025 and 1.05.

## 6. Results

**Theorem E″ (numbers).** With the instances in `inst_100_e2.json` and `inst_200_e2.json` (coverage asserted exactly; Brun–Titchmarsh
in E′'s form), the right side of §1 is, upper endpoints of the interval sums, rounded up to 2 decimals:

| $x$ | driver (`run*_e2.out`) | independent exact recompute (review) | **claimed** | C63 (E′) |
|---|---|---|---|---|
| $10^{100}$ | 95.58 | 95.5194 | **$N\le10^{95.52}$** | 96.29 |
| $10^{200}$ | 191.85 | 191.6797 | **$N\le10^{191.68}$** | 192.59 |

The independent recompute is lower because it uses the exact smoothness bound $y=2^{i+1}$ for every index, where the driver uses a
coarser (valid) $y$-grid; on identical inputs the two implementations agree to $10^{-4}$ decades. Coverage: at $10^{100}$, 83,738
pairs, 0 uncovered. Values at other sizes ($10^{60}$, $10^{80}$, $10^{150}$, $10^{300}$, $10^{500}$) were computed only with Yamada's
form and are not claimed; E′'s values there stand.

**Remaining loss (where the bound now sits).** The two families of Prop-3.1 windows make most of the bound; so the bound is held by
**near-diagonal pairs** ($P\approx R$), where only Proposition 3.1 helps and its windows must satisfy $D_2\gtrsim2Xk_aD_1^2E_1$,
$E_2\gtrsim2k_bD_1E_1^2$ ($k_a,k_b\approx12$–$16$): the one-prime count then saves only about $(P/(2Xk))^{1/4}$ per count on the
diagonal. Further progress needs a better near-diagonal count, not more bookkeeping. A pure-free scheme (no Prop 3.1) is far
worse, since the free gain vanishes on the diagonal.

**What is proved vs evaluated.** Proved: Theorem E″ (§1) for any instances satisfying the coverage condition; Lemma S, B′ as
cited. Evaluated, certified: the coverage condition for the listed instances (exact), every term (one-sided interval
arithmetic, §2), the final sums (mpmath intervals). Not certified, not claimed: the float model used to choose parameters.

## 7. Options not used

- **Two-variable lattice count (`LATTICE.md`, Lemma L / Proposition 2).** Its explicit form carries $2\tau^*(q)$, $q=d^2$, which at
  these window sizes is about $10^{8}$–$10^{27}$ (estimate); it cannot pay for itself at 100–300 digits.
- **The $k$-prime count (C61), CEP asymptotics, $o(1)$ terms:** not explicit.
- **Patches (`WINDOW.md` Theorem 2 pair windows):** not needed (0 uncovered pairs).
- **Not implemented (estimates only):** $\sigma$-bucket-dependent windows, 0.1–0.3 decades; corner refinement, $\le0.2$ decades; a
  longer parameter search, maybe 0.1–0.3 decades.

## 8. Rigour

1. **Rounding model** = one-sided interval arithmetic implemented as "IEEE result times up(n), plus $(n+4)2^{-1060}$", not a
   directed-rounding library (binary64, round-to-nearest, gradual underflow, no fast-math). The claimed numbers do not depend on
   it: the review recomputed Lemma S in exact integer arithmetic with directed rounding and summed in interval arithmetic.
2. **Coverage** is exact and asserted; the JSON dumps of every window allow an independent recheck and resummation.
3. **E′ Lemma C with free windows:** an instance's count does not depend on why the cycle has a divisor in the window, so
   Lemma F plugs in directly; the only new hypotheses are $D_1<a$ and $E_1<b$, proved in §1 from $b\ge2p$, $a>b$, $a>2^j$, $b\ge a/X$.
4. Thresholds $1-2^{-i}$ and $\max(0,1/s_{q+1}-2^{-j})$ are rounded down before the Chernoff factor $e^{-\lambda s_0}$ (correct direction);
   $\log(x/2^i)$ and $\log(xs_{q+1}/2^i)$ are rounded up.
