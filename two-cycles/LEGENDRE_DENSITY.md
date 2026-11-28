# The density of squarefree $N$ with $(N/\ell\mid\ell)=1$ for every $\ell\mid N$

Date 2026-11-28. Claim C65. Status: REFEREED (the review is `../reviews/two-cycles-legendre-density/REVIEW.md`; the one
step that was only cited, a weighted Siegel–Walfisz estimate, is written out there as Lemma SW\*; the constant was recomputed; the
count was reproduced by an independent program). The constant in the error term is **ineffective** (Siegel's theorem).

The condition counted here is the Legendre shadow of the local congruences of a prime solution of Erdős #307 (§1). The set of integers
counted is not the set of cycle members, and the theorem does not bear on whether #307 has a solution. It is a density theorem about
a natural set of squarefree integers.

## 0. Result

For squarefree $N$ call $N$ *passing* if $(N/\ell\mid\ell)=1$ for every odd prime $\ell\mid N$ (Legendre symbol of $N/\ell$ modulo $\ell$).
Let $S(X)=\#\{N\le X\ \text{squarefree, passing}\}$.

**Theorem.** $S(X)=C\,\dfrac{X}{(\log X)^{1/2}}+O\!\Bigl(\dfrac{X}{(\log X)^{3/4}}\Bigr)$, with
$$C=\Gamma(\tfrac12)^{-1}\cdot\tfrac32\cdot\bigl(\tfrac12\bigr)^{1/2}\prod_{p>2}\Bigl(1+\frac1{2p}\Bigr)\Bigl(1-\frac1p\Bigr)^{1/2}=0.549818\ldots$$
(primes to $10^7$). So the passing integers have density zero, of order $X/\sqrt{\log X}$: on average a squarefree $N$ passes with
probability $2^{-\omega_{\rm odd}(N)}$ times a type sign (§3).

Numerically the convergence is slow, because the secondary term has relative size $(\log X)^{-1/4}$: $S(10^9)=156{,}970{,}160$ is
$1.30$ times $C X/\sqrt{\log X}$, while the diagonal sum $D(X)$ of §3 is within $0.7\%$ of it (`count_qr.out`).

## 1. Where the condition comes from

Let $P,Q$ be disjoint finite sets of primes with a solution of #307: $\bigl(\sum_P 1/p\bigr)\bigl(\sum_Q 1/q\bigr)=1$. Put $a=\prod P$, $b=\prod Q$,
$U=P\cup Q$, $N=ab$, and $A(P)=\sum_{p\in P}a/p$, $A(Q)=\sum_{q\in Q}b/q$ (so $A(P)=b$ and $A(Q)=a$).

**Lemma 1.** For every $\ell\in U$: $a/\ell\equiv b\pmod\ell$ if $\ell\in P$, and $b/\ell\equiv a\pmod\ell$ if $\ell\in Q$. Equivalently
$\prod_{q\in U\setminus\ell}q^{s_q}\equiv1\pmod\ell$ with $s_q=+1$ on $P$ and $-1$ on $Q$. Consequently $(N/\ell\mid\ell)=1$ for every odd $\ell\in U$.

*Proof.* For $\ell\in P$: $b=A(P)=\sum_{x\in P}a/x\equiv a/\ell\pmod\ell$, every other term being divisible by $\ell$. The case $\ell\in Q$ is symmetric.
Multiplying $a/\ell\equiv b$ by $b$ gives $N/\ell\equiv b^2$, so $(N/\ell\mid\ell)=1$. $\square$

So the passing condition is the image of the full congruences under the quadratic character, and it is the only character image that does not
depend on the split $(P,Q)$. The statement of the Theorem concerns the squarefree $N$ alone.

## 2. An exact identity

Write $N=2^{\delta}N_o$ with $N_o$ odd, squarefree. For $\ell\mid N_o$ let $e(q,\ell)\in\mathrm{GF}(2)$ with $(q\mid\ell)=(-1)^{e(q,\ell)}$.
For squarefree $N$,
$$\mathbf 1_{\rm pass}(N)=2^{-\omega(N_o)}\sum_{d\mid N_o}\ \prod_{\ell\mid d}\Bigl(\frac{N/\ell}{\ell}\Bigr),$$
since each factor $\bigl(\tfrac{N/\ell}{\ell}\bigr)\in\{\pm1\}$ and $\prod_{\ell}\frac{1+\chi_\ell}2=2^{-\omega}\sum_{d}\prod_{\ell\mid d}\chi_\ell$.
For $N=de$ (so $e=N/d$), quadratic reciprocity gives
$$\prod_{\ell\mid d}\Bigl(\frac{N/\ell}{\ell}\Bigr)=\Bigl(\frac ed\Bigr)\varepsilon(d),\qquad \varepsilon(d)=\prod_{q\ne\ell\mid d}\Bigl(\frac q\ell\Bigr)=(-1)^{\binom{\alpha(d)}2},$$
where $\alpha(d)$ is the number of primes $\equiv3\pmod4$ dividing $d$ (the pairs $(q\mid\ell)(\ell\mid q)=-1$ exactly when both are $\equiv3\bmod4$). Hence
$$S(X)=\sum_{\substack{d\ \text{odd},\ de\le X\\ \mu^2(de)=1}}2^{-\omega(d)-\omega(e_o)}\,\varepsilon(d)\Bigl(\frac ed\Bigr),\qquad e_o=\text{odd part of }e.$$

## 3. Proof of the Theorem

**(a) $d=1$.** The diagonal $D(X)=\sum_{N\le X}\mu^2(N)2^{-\omega(N_o)}$ has Dirichlet series $(1+2^{-s})\prod_{p>2}(1+p^{-s}/2)=\zeta(s)^{1/2}G(s)$, with
$G(s)=(1+2^{-s})(1-2^{-s})^{1/2}\prod_{p>2}(1+p^{-s}/2)(1-p^{-s})^{1/2}$ holomorphic for $\Re s>1/2$. Selberg–Delange (Tenenbaum, II.5) gives
$D(X)=C X(\log X)^{-1/2}\bigl(1+O(1/\log X)\bigr)$ with $C=G(1)/\Gamma(\tfrac12)$, the constant of the Theorem.

**(b) $e\in\{1,2\}$.** The sum is $\sum\mu^2(N)2^{-\omega(N_o)}\varepsilon(N_o)(2\mid N_o)^{\delta}$. Write $\varepsilon(d)=\Re\bigl((1-i)\,i^{\alpha(d)}\bigr)$. The function $i^{\alpha(d)}$ is
multiplicative with mean value $(1+i)/2$ on primes, so the odd-$N$ part has exponent $z=(1+i)/4$ and is $\ll X(\log X)^{\Re z-1}=X(\log X)^{-3/4}$ (Selberg–Delange with a complex exponent).
For even $N$ the prime mean of $i^{[p\equiv3\,(4)]}(2\mid p)$ is $0$, giving $\ll X/\log X$. This type term is a genuine secondary term, slowly decaying.

**(c) $d>1$ and $e_o>1$.** Fix a large constant $A$ and split by size.

* *$1<d\le(\log X)^A$.* The map $e\mapsto(e\mid d)$ is a non-principal character mod $d$, and
  $\sum_{e\le X/d}\mu^2(e)2^{-\omega(e_o)}(e\mid d)\ll_{A,B}(X/d)(\log X)^{-B}$ uniformly (Lemma SW\* of the review, a weighted Siegel–Walfisz estimate; a form for primes is in Fouvry–Klüners 2007, Lemma 13, not re-read).
* *$d>(\log X)^A$ and $1<e_o\le(\log X)^A$.* By reciprocity $(e\mid d)=(d\mid e_o)\psi_0(d)$ with $\psi_0$ a character mod 8. The $d$-sum is
  $\sum\mu^2(d)2^{-\omega(d)}i^{\alpha(d)}\psi(d)$ (and its conjugate) with $\psi$ of conductor divisible by $e_o>1$. Its Euler product is
  $L(s,\psi)^{(1+i)/4}L(s,\psi\chi_4)^{(1-i)/4}$ times a holomorphic factor, with $\psi$ and $\psi\chi_4$ both non-principal; Lemma SW\* gives $\ll X(\log X)^{-B}$.
* *$d,e_o>(\log X)^A$.* Cut $(d,e_o)$ into boxes of ratio $1+\Delta$, $\Delta=1/\log X$. For a box inside the hyperbola $de\le X$, the Jacobi-symbol double oscillation of Fouvry–Klüners 2007,
  Lemma 15 (18) (from the large sieve and Heath-Brown, *A mean value estimate for real character sums*, Acta Arith. 72 (1995), Cor. 4) gives
  $\ll_\epsilon D'E'(D'^{-1/2+\epsilon}+E'^{-1/2+\epsilon})\le X(\log X)^{-A/3}$ per box, and there are $(\log X)^4$ boxes. The boxes meeting $de=X$ lie in
  $X/(1+\Delta)^2<de\le X(1+\Delta)^2$; since $\sum_{de=N}2^{-\omega(N)}=1$ they contribute $\ll\Delta X=X/\log X$. The coefficients have modulus $\le1$
  ($\varepsilon(d)$, $(2\mid d)^{\delta}$ and $2^{-\omega}$ are absorbed), and $\gcd(d,e)>1$ gives $(e\mid d)=0$, so $\mu^2(de)$ costs nothing.

The ranges overlap in at most $(\log X)^{2A}$ pairs. Choosing $A$ large, $S(X)=D(X)+O\bigl(X(\log X)^{-3/4}\bigr)$, and (a) gives the Theorem. $\blacksquare$

## 4. Remarks

* **Type correction.** Let $H(X)=\sum_N\mu^2(N)2^{-\omega(N_o)}\bigl(1+(-1)^{\binom{\alpha}2+\delta\beta}\bigr)$ with $\beta=\#\{\ell\mid N:\ell\equiv\pm3\bmod8\}$. Numerically $S/H=0.99934$ at $10^9$
  while $S/D=1.29$. That the passing $N$ satisfy the type law $\binom{\alpha}2+\delta\beta\equiv0\pmod2$ is exact: there were no violations among the $1.57\cdot10^8$ passing $N\le10^9$.
  Given the type law, the pass rate by $w=\omega_{\rm odd}(N)$ is $0.4995,\ 0.2488,\ 0.1256\approx2^{-(w-1)}$.
* **Scope.** The result is about integers; it is not a bound for solutions of #307 and not a statement about cycle members.
* **Ineffectivity.** The implied constant in the error term depends on Siegel's theorem (Lemma SW\*).

## 5. Numerics

`count_qr.c` computes $S(X)$, $D(X)$, $H(X)$ and the consistency law for $X\le10^9$ (output `count_qr.out`; about 95 s at $10^9$). The review's independent
count by a different program (`s_count.py`) gives $S(10^5)=22{,}352$, matching the table, and recomputes the constant (`ref_check.py`).

| $X$ | $S$ | $D$ | $S/D$ | $S/H$ | $D/(CX/\sqrt{\log X})$ |
|---|---|---|---|---|---|
| $10^6$ | 200,562 | 149,301.5 | 1.343 | 0.99537 | 1.0093 |
| $10^8$ | 16,861,177 | 12,909,146.2 | 1.306 | 0.99871 | 1.0077 |
| $10^9$ | 156,970,160 | 121,623,916.3 | 1.291 | 0.99934 | 1.0070 |

## 6. Prior work

The closest object found is the set of "special discriminants" in the negative Pell problem (Fouvry–Klüners, Ann. of Math. 172 (2010)), which is also of order $X/\sqrt{\log X}$ but is a different set; the
double-oscillation input is taken from their paper. No earlier study of this exact set was found in a brief search (not MathSciNet).

## References

- É. Fouvry, J. Klüners, *On the 4-rank of class groups of quadratic number fields*, Invent. Math. 167 (2007) 455–513; Lemma 15 (18) was checked against the source by the reviewer, Lemma 13 was not.
- É. Fouvry, J. Klüners, *On the negative Pell equation*, Ann. of Math. 172 (2010) 2035–2104.
- D. R. Heath-Brown, *A mean value estimate for real character sums*, Acta Arith. 72 (1995) 235–275, Cor. 4.
- G. Tenenbaum, *Introduction to analytic and probabilistic number theory*, II.5 (Selberg–Delange).
- Siegel's theorem on the exceptional zero (the source of the ineffective constant).
