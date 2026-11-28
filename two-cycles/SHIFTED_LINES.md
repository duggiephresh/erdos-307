# The lines $n'=n+c$: structure, a Jacobi law, and a count of non-trivial solutions

Date 2026-11-28. Claim C66. Status: REFEREED (the review is `../reviews/shifted-lines/REVIEW.md`; every step re-derived, the exact scan
of §6 reproduced by an independent program). Not Lean-checked, except that the reciprocity laws used in Proposition C are the Lean-checked rows C38 and C39.

This note is independent of #307 except through the cases $c=\pm1$ (Giuga numbers and primary pseudoperfect numbers). Nothing is claimed about the finiteness
or infiniteness of $E_c$ for any single $c$.

**Credit, exactly.** The structure of Theorem A is the content of Ufnarovski–Åhlander (J. Integer Seq. 6 (2003), Theorems 4, 5, 6) and a parallel
statement of Grau, Oller-Marcén and Sadornil, *On $\mu$-Sondow numbers* (arXiv 2111.14211; Acta Math. Hungar. 168 (2022)), Prop. 5, which proves the same valuation identity
$\nu_p(n)=\nu_p(\mu)+1$ for the congruence class $S_\mu$ (the two results are parallel, not nested: non-trivial $E_c$ is not contained in $S_{-c}$ once $\gcd(n,c)>1$).
The determined-slot pinning of Proposition B(1) and the local congruence of Proposition C(1) are in Bonfioli (prop:lines, prop:lineanatomy; also prop:gap and cor:gos),
for squarefree $n$. The mod 8 law is his prop:mod8 on the line, and the parity law is his prop:parityfloor. The bound $\omega(n)\ge9$ and
$n\ge3\cdot5\cdot7\cdot11\cdot13\cdot17\cdot19\cdot23\cdot29$ in the Mass corollary is Kovič (2012), Prop. 29 (for $(a/b)'=p^2$), and is classical for odd Giuga numbers.
What is possibly new: Theorem D (the exponent $\tfrac35$, uniformly in $c$, with non-squarefree $n$ included), and the Jacobi law for general $c$ as a statement (routine). The explicit
form $n=\mathrm{rad}(n)\gcd(n,c)$ is folklore level.

## Notation
n′ is the arithmetic derivative: n′ = n·L(n), where L(n) = Σ_ℓ v_ℓ(n)/ℓ. Leibniz holds: (ab)′ = a′b + ab′.
For c ∈ ℤ, E_c = {n ≥ 1 : n′ = n + c}. Throughout, c ≠ 0 (E_0 = {p^p} is UÅ 2003, Thm 6).
**Trivial solutions**: n = p^p·r with p prime, r ≥ 1 and r′ = c/p^p (so p^p | c). They are solutions for
every r, because (p^p r)′ = p^p r′ + p^p r (Leibniz plus (p^p)′ = p^p; this is UÅ Thm 4).

## Theorem A (structure of E_c)
Let c ≠ 0 and n ∈ E_c.
1. n is trivial if and only if p^p | n for some prime p.
2. If n is non-trivial, then for every prime ℓ | n: v_ℓ(n) = v_ℓ(c) + 1, and v_ℓ(n) ≤ ℓ − 1.
   Equivalently, **n = rad(n)·gcd(n, c)**, and every prime ℓ | n satisfies v_ℓ(c) ≤ ℓ − 2.
3. gcd(n, n′) = gcd(n, c). A non-trivial n is squarefree if and only if gcd(n, c) = 1.
4. The trivial solutions form ⋃_{p^p | c} {p^p r : r′ = c/p^p}. This set is empty if c < 0 or no p^p divides c,
   infinite if and only if c = p^p for some prime p (then it contains p^p·q for all primes q), and finite
   otherwise.

*Proof.* (1) "If": Leibniz gives (p^p r)′ − p^p r = p^p r′ for any r, so n′ − n = c forces r′ = c/p^p.
"Only if" is the definition.
(2) Let ℓ^e ∥ n, n = ℓ^e m. Then n′ = ℓ^{e−1}(e·m + ℓ·m′). If ℓ ∤ e, v_ℓ(n′) = e − 1 < e = v_ℓ(n), so
v_ℓ(c) = v_ℓ(n′ − n) = e − 1 (this is UÅ Thm 5's computation). If ℓ | e, then e ≥ ℓ, so ℓ^ℓ | n and n is
trivial by (1). So for non-trivial n, e = v_ℓ(c) + 1 with ℓ ∤ e, and ℓ^ℓ ∤ n gives e ≤ ℓ − 1. Then
v_ℓ(gcd(n, c)) = min(v_ℓ(c) + 1, v_ℓ(c)) = v_ℓ(c) = e − 1, which is the identity n = rad(n)·gcd(n, c).
(3) gcd(n, n′) = gcd(n, n + c) = gcd(n, c); squarefree ⇔ gcd(n, c) = 1 is immediate from (2).
(4) c/p^p = r′ ≥ 0, and r′ = 0 only for r = 1 (giving c = 0), so c > 0 is needed. If d = c/p^p = 1, r is prime
(r′ = 1 ⇔ r prime). If d ≥ 2, r is composite and r′ ≥ 2√r (Barbeau 1961), so r ≤ d²/4: finitely many. ∎

**Corollaries (exact correspondences).**
- c = 1: no p^p divides 1, so E_1 = {n squarefree : Σ_{p|n} 1/p = 1 + 1/n}: the Giuga numbers whose "Giuga
  value" Σ1/p − 1/n equals 1. (Grau–Oller-Marcén, arXiv:1103.2298, Prop. 3: n is Giuga ⇔ n′ = an + 1 for
  some a ∈ ℕ; Lava's OEIS conjecture "Giuga = E_1" is the statement that a = 1 always.)
- c = −1: E_{−1} = {1} ∪ PPN, where PPN = primary pseudoperfect numbers (k > 1, Σ_{p|k} 1/p + 1/k = 1,
  A054377). The extra element is n = 1 (1′ = 0 = 1 − 1).
- c = p^p: the non-trivial solutions are exactly the squarefree n with p ∤ n and Σ_{q|n} 1/q = 1 + p^p/n.
  (UÅ already note that a solution divisible by p is divisible by p^p.) The other trivial ones besides p^p·q
  (q ≠ p) are just n = p^{p+1} (= p·p^p).
- c even: every non-trivial n ∈ E_c is **odd** (v_2(n) = v_2(c) + 1 ≤ 2 − 1 forces v_2(c) = 0).
- c = 2^k (k ≥ 1): every non-trivial n is odd, squarefree, coprime to c, with Σ1/q = 1 + 2^k/n.

## Proposition B (rigidity: n is pinned by a cofactor)
Let n ∈ E_c be non-trivial.
1. For any prime q | n with q ∤ c (so q ∥ n), put m = n/q. Then q(m′ − m) = c − m, m′ ≠ m, so
   q = (c − m)/(m′ − m): **n is determined by m**.
2. For distinct primes q1, q2 | n not dividing c, put M = n/(q1q2), A = M′ − M. Then A ≠ 0,
   N := M² + A·c ≠ 0 and (A q1 + M)(A q2 + M) = N. Hence M determines n up to at most 2τ(|N|) choices.
3. Consequently E_c contains no infinite non-trivial family of the form {m·q : q prime} (m fixed), nor of the
   form {M q1 q2} with M fixed and (q1, q2) varying.

*Proof.* (1) n′ = m′q + m (q ∤ m), so m′q + m = mq + c. If m′ = m, then c = m and m = r^r (UÅ Thm 6),
so r^r | n: trivial. (2) n′ = M′q1q2 + M(q1 + q2) = Mq1q2 + c gives A q1q2 + M q1 + M q2 = c; multiply by A.
If A = 0 then M = r^r, trivial. If N = 0 then (say) A q1 + M = 0; but A q1 + M = m′ − m for m = n/q2 = M q1,
so m′ = m, impossible by (1). (3) follows from (1), (2). ∎

## Proposition C (local congruences and the reciprocity law)
Let n ∈ E_c be non-trivial; write b = Π_{q | n, q ∤ c} q (the squarefree part of n prime to c), so n = (n/b)·b
with n/b = gcd(n,c)·rad(gcd(n,c)) ≤ c².
1. For every prime q | b: n/q ≡ c (mod q), i.e. n ≡ cq (mod q²). So for d | b, n lies in a single residue
   class mod d² determined by (c, d).
2. (Jacobi law) Let b_o be the odd part of b and A = #{q | b_o : q ≡ 3 mod 4}. Then
   **(−1)^{A(A−1)/2} = ( c·(n/b)·2^{[2 | b]} / b_o )** (Jacobi symbol).
3. (mod 8 law, n odd and coprime to c, i.e. n odd squarefree): with ω = ω(n), A as above, s = (−1)^A:
   **ω ≡ 1 + (c − 1)n + 2A + s (mod 8)**. In particular ω ≡ c + 1 (mod 2).
4. (parity, any odd n ∈ E_c) Ω(n) ≡ c + 1 (mod 2).

*Proof.* (1) n′ = Σ_ℓ v_ℓ(n)·n/ℓ ≡ n/q (mod q) since every other term is divisible by q; and n′ ≡ c (mod q).
(2) By (1), Π_{y | b_o, y ≠ q} y = b_o/q ≡ c·(n/b)^{−1}·2^{−[2|b]} (mod q) for each q | b_o. Apply the reciprocity sum rule
(C38, `Erdos307.K1.recip_sum_rule`: for pairwise coprime odd S with Π_{y≠x} y ≡ c_x mod x, (−1)^{a(a−1)/2} = Π (c_x/x));
(u^{−1}/q) = (u/q). (3) n′ = Σ_{q|n} n/q = n + c is C39 (`Erdos307.K1.card_mod8_general`) with v = 1. (4) Each n/ℓ is
odd, so n′ ≡ Σ v_ℓ = Ω(n) (mod 2), and n′ = n + c ≡ 1 + c. ∎

**Mass corollary.** Let c > 0 be even and n ∈ E_c non-trivial with gcd(n, c) = 1. Then n is odd squarefree with
Σ_{q|n} 1/q > 1, so ω(n) ≥ 9 (any 8 odd primes have Σ1/q ≤ 0.99896), ω(n) odd, and
n ≥ 3·5·7·11·13·17·19·23·29 = 3,234,846,615. For c = 2^k (k ≥ 1) this covers every non-trivial solution:
**E_{2^k} has no non-trivial element below 3,234,846,615** (for k = 2 the trivial family 4q exists).

## Theorem D (counting)
For x ≥ x₀ and every integer c with 0 < |c| ≤ x^{1/20}:
**#{n ≤ x : n ∈ E_c non-trivial} ≤ x^{3/5}·exp(O(log x / log log x))**, the O-constant absolute.

*Proof.* It suffices to bound n ∈ (X/2, X] for X ∈ [x^{3/5}, x] (the n ≤ x^{3/5} contribute ≤ x^{3/5}; sum over
dyadic X). Fix such n, non-trivial. Let b be as in Prop. C, so b ≥ n/c² ≥ X/(2c²) ≥ X^{4/5} (using
c² ≤ x^{1/10} ≤ X^{1/6}, which is more than the c² ≤ X^{1/5}/2 that is needed).
- ω(b) ≤ 1: b = 1 is impossible (b ≥ X^{4/5}); if b = q1, Prop. B(1) with m = n/q1 ≤ c² gives ≤ c² values.
- Otherwise let q1 > q2 be the two largest primes of b.
  **Case I, q1q2 ≥ X^{2/5}.** M = n/(q1q2) ≤ X^{3/5}. By Prop. B(2), each M gives ≤ 2τ(|N|) values of n, with
  0 < |N| ≤ M² + |c|·|M′ − M| ≤ X³ (M′ ≤ M log₂M), so τ(|N|) ≤ exp(O(log X/log log X)). Total
  ≤ X^{3/5}·exp(O(log X/ log log X)).
  **Case II, q1q2 < X^{2/5}.** Then q2 < X^{1/5}, q1 < X^{2/5}, and b/q1 ≥ X^{4/5}/X^{2/5} = X^{2/5}; all primes
  of b/q1 are < X^{1/5}. Multiply the primes of b/q1 in decreasing order; the first partial product e with
  e ≥ X^{2/5} satisfies e < X^{3/5}. By Prop. C(1) (d = e), the number of n ≤ X attached to a given e is
  ≤ X/e² + 1. Summing over X^{2/5} ≤ e < X^{3/5}: ≤ X/(X^{2/5} − 1) + X^{3/5} ≤ 3X^{3/5}.
Adding (c² ≤ x^{1/10}) and summing over dyadic X gives the claim. ∎

*Remarks.* (a) The trivial solutions for c = p^p number ≍ x/(p^p log x): Theorem D is about the rest.
(b) The exponent is the balance of Case I (x^{1−θ}) and Case II (x^{1/2+θ/4}) at θ = 2/5. Case II uses only the
"weak Giuga" congruence (p² | n − cp), for which Luca–Pomerance–Shparlinski (2009, §1.2) note O(x^{2/3}) is
easy; Case I uses the exact equation (Prop. B(2)), which a weak-Giuga argument does not have. The LPS
O(x^{1/2}/(log x)²) for Giuga's-conjecture counterexamples uses the Carmichael condition p − 1 | n − 1
(residue classes mod d²λ(d)); members of E_c (even E_1, the Giuga numbers of A007850) have no such condition,
so that step does not transfer. x^{1/2+o(1)} for E_c is NOT proved here.

## 6. Data

`scan_ec_nt.c` lists every non-trivial $n\le2\cdot10^8$ with $0<|n'-n|\le300$ (1,027 rows, `ec_nt_200M_300.txt`); `analyze.py` checks the valuation rule $v_\ell(n)=v_\ell(c)+1\le\ell-1$,
the identity $n=\mathrm{rad}(n)\gcd(n,c)$, the Jacobi law (998 of 998 applicable rows), the mod 8 law (157 of 157) and the parity law, with no failures.
The review's own scanner (`myscan.c`, with a different derivative routine and the test "$p^p\mid n$" for triviality) gives the same 1,027 rows byte for byte after sorting; 357 rows are
non-squarefree, 299 have $c>0$ and 728 have $c<0$. For $c=\pm1$ the data are $E_1\cap[1,2\cdot10^8]=\{30,858,1722,66198\}$ and $E_{-1}=\{1,2,6,42,1806,47058\}$.
For $c=2^k$ ($k\ne2$, $k\le8$) there is no non-trivial solution up to $2\cdot10^8$.

## What is not proved

- $x^{1/2+o(1)}$ (or any bound below $x^{3/5+o(1)}$) for non-trivial $E_c$.
- Finiteness or infiniteness of $E_c^{\rm non\text{-}triv}$ for any single $c$ ($c=1$ and $c=-1$ contain Giuga's problem and the problem of primary pseudoperfect numbers).

## References

- V. Ufnarovski, B. Åhlander, *How to differentiate a number*, J. Integer Seq. 6 (2003), Art. 03.3.4, Theorems 4, 5, 6, Corollary 2.
- J. M. Grau, A. M. Oller-Marcén, J. Sadornil, *On $\mu$-Sondow numbers*, arXiv 2111.14211; Acta Math. Hungar. 168 (2022).
- J. M. Grau, A. M. Oller-Marcén, *Giuga numbers and the arithmetic derivative*, arXiv 1103.2298 (Prop. 3: $n$ is Giuga iff $n'=an+1$ for some $a\in\mathbb N$).
- J. Kovič, *The arithmetic derivative and antiderivative*, J. Integer Seq. 15 (2012), Art. 12.3.8 (Props. 25, 29).
- F. Luca, C. Pomerance, I. Shparlinski, *On Giuga numbers*, Int. J. Math. Math. Sci. 2009 (counterexamples to Giuga's conjecture; the "weak Giuga" count $O(x^{2/3})$ is noted in §1.2 there).
- E. J. Barbeau, *Remarks on an arithmetic derivative*, Canad. Math. Bull. 4 (1961) (the bound $r'\ge2\sqrt r$ for composite $r$).
- `CLAIMS.md` rows C38 and C39 (the reciprocity sum rule and the general mod 8 law).
