# Review of the free-window density bounds for 2-cycles (C69, C70), two passes

Date 2026-11-28. Independent review of `two-cycles/FREE_WINDOWS.md`: Theorem F, $N(x)\le x\exp(-\theta\sqrt{\log x\log_2x})$ for every
$\theta<0.6706796$ (C69), and Theorem F′, the same for every $\theta<0.7762517$ (C70). [W] is `two-cycles/WINDOW.md`, [K] is
`two-cycles/SUBEXP.md`, [S] is `two-cycles/SMOOTH_COFACTORS.md`.
Pass 1 reviewed the free (greedy) window as a method, against the smooth-cofactor note [S]; pass 2 reviewed the written note in full, including
the certificate. Files here: `certify.py` / `certify.out` (exact rational branch and bound, written independently of the note's script; about
2 minutes, needs numpy), `game2.py` / `game2.out` (the note's floating-point evaluation of the five-term functions; not used by any proof).

**Final verdicts: Lemma F and Lemma F′ VERIFIED. Lemma C beyond the range of [S] Lemma 5.1 VERIFIED. Case structure and the five terms VERIFIED.
Numerics VERIFIED and sharpened. Theorems F and F′ VERIFIED.** The theorems are for every $\theta$ below the certified lower value; the closed
forms of the infima are not needed and not claimed.

| Part | Verdict |
|---|---|
| 1. Lemma F / F′ (free and restricted windows) and their use | VERIFIED |
| 2. Lemma C with $P^+$ up to $2e^{6S}$ | VERIFIED ($P^+\le e^{4S}$ is not used) |
| 3. Case structure, the five terms, margins | VERIFIED; the theorems hold over all profiles |
| 4. Numerics (certificate) | VERIFIED: $0.6706796\le c_1^*\le0.6706798$, $0.7762517\le c_k^*\le0.7762519$ |
| 5. Scope statement (Proposition 5 of [S] covers gap-proposition windows only) | VERIFIED |

# Pass 1: the free window as a method

**1. The greedy divisor exists.** Let $a$ be squarefree with primes $q_1<\dots<q_t$, $q_t=P^+(a)\le2R$, and $D_1<a$. Take the first partial
product $\pi_j>D_1$. Then $\pi_j\le\pi_{j-1}q_j\le2R\,D_1$.
- Every member has a divisor in every window $(D_1,2RD_1]$ with $D_1<a$. This is the reverse reading of the window lemma of [W] (Lemma 2.1 there).
  It needs no smoothness hypothesis and no gap proposition: the dyadic class fixes $R$.
- $D_1<a$ holds, since $D_1\le e^{O(S)}<\sqrt x<a$.

**2. The congruence holds for this divisor.** [W] Lemma 1.3 applies to every squarefree $d\mid a$.
- $d$ may contain $r$ ([W] Remark (ii)); $\gcd(d,b)=1$; $\gcd(d,m')=1$ is automatic.
- The class $c_d(m)$ depends only on $(m,d)$, not on how $d$ was found. The hypothesis $p=P^+(b)$ is used only for injectivity and for
  $\#m\le\Psi(x/P,2P)$, not in the congruence.
- So the count $\Psi(x/P,2P)(P/D_1+2RD_1)$ holds verbatim ([S] Lemma 1 with $D_2=2RD_1$). The mirror bound (the greedy divisor of $b$, variable $r$) is
  $\Psi(Xx/R,2R)(R/E_1+2PE_1)$. The $k$-prime version holds provided $D_2\le P_ke^{-2\eta S}$.

**3. No double counting.** Each pair $(P,R)$ uses one $D_1$. The union over $d$ is per $m$, and the count is an upper bound for every cycle of
the pair, because every cycle of the pair has a divisor in that window; the cycle's own divisor is one of the summed $d$. The pairs are disjoint.

**4. What it gives.** With $p$ at level $\alpha$ and $r$ at level $\beta$, the saving is $s(\alpha)+\max(0,(\alpha-\beta)/2)$, unbounded as $\alpha\to\infty$.
There is no new hybrid: if the ratio $T_a$ of the gap proposition is at least $2R$, the greedy window already covers every cycle. The exponent shape
is unchanged.

**Scope.** Proposition 5 of [S] is VERIFIED as a statement about gap-proposition windows; it is not a ceiling for arguments that use free windows.

# Pass 2: the written note

All of [W] Lemmas 1.1–1.3, 4.1, 4.2, [S] Lemmas 0–2 and 5.1, [K] Lemmas 1, 3, 4 were read as cited. The certificate is independent code.

## 1. Lemma F′, the restricted window: VERIFIED

Let $n_2=n/(q_1\cdots q_{j-1})$, its primes in ascending order. Take the largest partial product $\pi_j\le D$; then $\pi_{j+1}\le Dq_{j+1}\le D\,P^+(n_2)$.
This needs only $D<n_2$. For a non-H member $q_1<2e^{6S}$, so $q_1\cdots q_{k-1}=x^{o(1)}$ and $n_2\ge\sqrt x\,x^{-o(1)}>e^{7S}\ge D$.

**Is the divisor usable?** $d\mid a$ is squarefree ($a$ is squarefree, [W] Lemma 1.1), so $\gcd(d,b)=1$ and $\gcd(d,m')=1$. [W] Lemma 1.3 and [K] Lemma 1
hold for every squarefree $d\mid a$ (resp. $d\mid b$); in both, the class depends only on (cofactor, $d$). The fibre count is a union over all $d$ in the
window per fixed cofactor, so any divisor in the window suffices.

**Do the removed primes and the counting variables interact?** No. Every count pairs a window on one member with variables from the *other* member:
(F→b) window on $a$ (built from the primes of $a$ up to $r_k$), variables the top $k$ primes of $b$; (F→a) the reverse; (LP) the gap-proposition windows with
the same pairing. No count takes a window and variables from the same member. Removing the top $k-1$ primes of $a$ only shrinks the set of primes the divisor
is built from; it has no effect on the variables of $b$, whose congruence is [K] Lemma 1 with $m=b/(q_1\cdots q_k)$.

**Split profiles.** A member with a very large top prime and a low $k$-th prime has window ratio $q_k$ (its $k$-th prime), not its top prime. A model that
takes the top prime as the ratio describes a weaker window rule; it is not the method and gives no bound on it. In the theorem a split-profile member is simply
a class whose $k$-th level is $\lambda$, covered by $V_k(\lambda,\mu)\ge c_k^*$.

## 2. Lemma C beyond the range of [S] Lemma 5.1: VERIFIED

The proof of [S] Lemma 5.1 (and of the $k$-variable count of [K]) uses: the injective map to $(m;q_1,\dots,q_k)$ with $P^+(m)<q_k\le2P_k$; [K] Lemma 1;
[K] Lemma 3 with $YW_q(Y)\le\min P_i=P_k$ (the factors use $P_i\ge P_k$); $P_k\ge D_2e^{2\eta S}$ and $D_2\le e^{8S}$ (for $\tau(d)=e^{o(S)}$). [K] Lemma 3 has
no upper constraint on the $P_i$. The bound on $P_1$ matters only in Lemma 0, which needs $\log(x/\prod P_j)=L+O(kS)$; this holds for $P_1<2e^{6S}$, $k$ fixed.
Lemma 0 is applied for levels in $[\ell_0-0.1,6]$ (the correction of [S] to the lower ends of the level ranges).

## 3. Case structure and the five terms: VERIFIED

**Each term is a rigorous count.** With $A=1/(2\lambda)$, $B=1/(2\mu)$:
- $A$, $B$: the trivial counts (one prime; Lemma A at depth $k$).
- $A+(\lambda-\mu)/2$ (one prime): [S] Lemma 1 with $D_2=2RD_1$ and $\gamma=\theta-A$; the margin is $\lambda-\mu-\gamma\ge\gamma+8\eta$. Checked.
- $A+(\lambda-\mu)$ ($k$ primes): Lemma C; it needs $P_k/D_2\ge e^{2\eta S}$, and $\lambda-\mu-\gamma\ge4\eta$ gives this. Checked.
- LP: with $\delta=\theta-A$, $\varepsilon=\theta-B$ and the windows of [S] Lemma 2 (top exponents $2\delta+\varepsilon$, $2\varepsilon+\delta$), the feasibility conditions are
  $\lambda\ge4\theta-3A-B$, $\mu\ge4\theta-A-3B$ (one prime) and $\lambda\ge3\theta-2A-B$, $\mu\ge3\theta-A-2B$ ($k$ primes): exactly the minimum terms of $V_1$ and $V_k$.
  The margins ($16\eta$, $12\eta$) are checked.
- Thresholds: (T) covers levels $\le\ell_0$ (Lemma 0 plus monotonicity of $\Psi$ in $w$ below $\ell_0-0.1$). In the H cases the savings $\min(\theta,M-\mu-\theta)$ and
  $\min(\theta,M-3\theta)$ are checked for $M=10$ and $M=6$; the case $\mu\le M-2\theta-\eta$ is checked; the conditions of Lemma C in Case 2 ($R_k/E_2\ge e^{2\eta S}$ once $\mu>4.4$)
  are checked; the class count is $e^{o(S)}$.

**Does the theorem depend on any heuristic reduction?** No. Classes are defined by the dyadic top primes (Theorem F) or by the $k$-profiles and H/non-H type (Theorem F′). Every class is
handled, and only the levels $\lambda$, $\mu$ (top, resp. $k$-th prime) enter, through $V(\lambda,\mu)\ge\inf V$, which holds by definition for all $(\lambda,\mu)$.

## 4. Numerics: VERIFIED and sharpened

`certify.py` is independent of `game2.py`. Branch and bound on $[0.6,12]^2$; on each box every monotone piece of each of the five terms is bounded below separately, in
`fractions.Fraction`; there is no floating point in the certificate. Outside the box the reductions of `FREE_WINDOWS.md` §6 apply, and they were checked:
$\min(u,v)\le0.6$ gives $\max(A,B)\ge0.833$; a level $\ge12$ with the other $\le3$ gives the free term $\ge4.5$ (resp. 9); both $\ge3$ gives the LP term $\ge0.75$ (resp. 1).

**Results** (`certify.out`). $V_1\ge0.6706796130$ everywhere (433,045 boxes); $V_k\ge0.7762517018$ (291,747 boxes). Upper bounds from exact rational evaluation at a point near
the optimum: $0.6706797130$ and $0.7762518018$. So $0.6706796\le c_1^*\le0.6706798$ and $0.7762517\le c_k^*\le0.7762519$. At the minimiser the third (free) and fifth (the $a$-side LP branch)
terms tie; the trivial terms are slack ($0.381$ and $0.436$ for $B$). The floating-point Lipschitz bounds of `game2.py` ($0.670201$, $0.775944$) are correct but weaker; the Lipschitz constants
($|\partial_\lambda|\le2.39$, $|\partial_\mu|\le1.39$ on $\lambda\ge\mu\ge0.6$) were checked.

## 5. Minor

- The note's $\ell_0-0.1$ lower end for Lemma 0 is needed and used.
- State the constants as "every $\theta<c^*=\inf V$, with $0.7762517\le c_k^*\le0.7762519$" rather than as bare decimals (done in the note).

# Part C of the earlier smooth-cofactor review (the free window as a lead)

The free-window lemma was first checked as a possible extension of the smooth-cofactor note [S]: the greedy divisor exists, the congruence holds for any squarefree divisor, there is
no double counting; verdict LEGITIMATE (see Pass 1 above). That check was a model computation, not a proof of the constants; the proofs are in `FREE_WINDOWS.md`.
