# Counting prime solutions of #307 by their largest prime

Date 2026-11-28. Claim C55. Status: REFEREED (elementary). The review is `../reviews/two-cycles-sharper/REVIEW.md`, §B.

The count below is an upper bound for a set conjectured to be empty. It does not decide #307.

## Setting

Notation as in `NOTES.md`: $\ell,p$ are primes, $\sigma(Q)=\sum_{p\in Q}1/p$ for a set $Q$ of primes, and $M(Q)=\prod_{p\in Q}p$.
A *solution* is a pair $(P,Q)$ of disjoint finite sets of primes with $\sigma(P)\sigma(Q)=1$. By Lemma 1 of `NOTES.md` and the
equivalence with prime solutions of #307 stated there, solutions correspond to 2-cycles $\{M(P),M(Q)\}$ of $n\mapsto n'$.
Write each solution so that $\sigma(Q)<1<\sigma(P)$; this is possible and unique, because $\sigma(P)\ne\sigma(Q)$ (otherwise
both equal $1$, and a reciprocal sum of distinct primes is never an integer). Each unordered solution is then counted once.

*Determination.* $Q$ determines $P$: $P=\operatorname{supp}\bigl(M(Q)\sigma(Q)\bigr)$. This holds because the cycle relation gives
$M(Q)'=M(Q)\sigma(Q)=M(P)$ (the product of the primes of $P$).

## Lemma (lower tail of a random reciprocal sum)

Let $\beta\in(0,1)$ and let $X=\sum_{p\le y}\xi_p/p$ with $\xi_p$ independent Bernoulli$(\beta)$. Then for each fixed
$\delta\in(0,e^{-1/\beta})$, as $y\to\infty$,
$$\Pr[X<1]\le\exp\bigl(-(\beta\log(1/\delta)-1-o(1))\,y^{\delta}\bigr),\qquad\text{so}\qquad \Pr[X<1]\le\exp\bigl(-y^{e^{-1/\beta}-o(1)}\bigr).$$

*Proof.* Chernoff with $\lambda=y^\delta$: $\Pr[X<1]\le e^\lambda\,\mathbb E\,e^{-\lambda X}=e^\lambda\prod_{p\le y}(1-\beta+\beta e^{-\lambda/p})$.
- Factors with $p\le\lambda$ are $\le1$, so they may be dropped.
- For $p>\lambda$ put $t=\lambda/p<1$. Then $\log(1-\beta(1-e^{-t}))\le-\beta(1-e^{-t})\le-\beta t+\beta t^2/2$.
- Hence $\log\Pr\le\lambda-\beta\lambda\sum_{\lambda<p\le y}\frac1p+\frac{\beta\lambda^2}2\sum_{p>\lambda}\frac1{p^2}$.
- By Mertens (with the Rosser–Schoenfeld error $O(1/\log^2\lambda)$), $\sum_{\lambda<p\le y}1/p=\log(1/\delta)+O(1/\log^2\lambda)$,
  and $\sum_{p>\lambda}p^{-2}\le(1+o(1))/(\lambda\log\lambda)$.
- So $\log\Pr\le-\lambda(\beta\log(1/\delta)-1)+O(\lambda/\log\lambda)$. Let $\delta\uparrow e^{-1/\beta}$ slowly; the exponent
  $\beta\log(1/\delta)-1$ stays positive exactly when $\delta<e^{-1/\beta}$. $\square$

The exponent cannot be pushed past $1/e$ for $\beta=\tfrac12$. Every subset of the primes in $(y^{a},y]$ with $a>1/e$ has
reciprocal sum $<1$ for large $y$, so $\Pr[X<1]\ge2^{-\pi(y^{1/e+o(1)})}$.

## Theorem

Let $\mathcal S(y)$ be the number of solutions with $P\cup Q\subseteq[2,y]$. Then
$$\mathcal S(y)\le\#\{Q\subseteq\text{primes}\le y:\ \sigma(Q)<1\}\le2^{\pi(y)}\exp\bigl(-y^{e^{-2}-o(1)}\bigr).$$

*Proof.* Every solution has a side with $\sigma<1$, namely $Q$, and $Q$ determines $P$. So $\mathcal S(y)$ is at most the number of
subsets $Q$ of the primes $\le y$ with $\sigma(Q)<1$. That number equals $2^{\pi(y)}\Pr[X<1]$, where $X$ is as in the Lemma
with $\beta=\tfrac12$ (a uniform random subset). The Lemma with $\beta=\tfrac12$ gives the exponent $e^{-1/\beta}=e^{-2}$. $\square$

## Comments

1. This beats every bound of the form $2^{\pi(y)}/\pi(y)^c$. It uses only the mass side: $\sigma(Q)<1$ is a large deviation for a
   uniform subset, since $\mathbb E\,X=\frac12\log_2y$.
2. Littlewood–Offord, Sárközy–Szemerédi and Halász-type inverse theorems cannot improve the per-target count. Distinct subsets
   of distinct primes already have distinct reciprocal sums, so for each $Q$ at most one $P$ works. The real question is how many
   targets $1/\sigma(Q)$ are hit, and that is #307 itself.
3. The anticoncentration method of `NOTES.md` and `SHARPER.md` does not apply here: $M(P)$ can be as large as $e^{\theta(y)}$ while its
   primes are $\le y$, whereas the Key Lemma needs the varying prime to range up to about $e^{\sqrt{\log M}}$.
4. Finiteness at fixed cardinalities is a different statement (with tower-type bounds); here finiteness by largest prime is trivial
   ($\le2^{\pi(y)}$) and the content is the saving.
