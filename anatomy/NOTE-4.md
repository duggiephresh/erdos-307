# The closing condition in Erdős #307: equivalent forms, barriers and small-side floors

Status: proposed claims C99–C118 (`CLAIMS.md`; C107 is withdrawn, see §3.4). Nothing here bears on whether #307 has a
solution. Every claimed statement has had two independent referee passes (§3.1 three), with the repairs applied; where a
referee completed a proof, the completed proof is written out here (for §3.1 in Appendix A). The reports are in
`reviews/anatomy-M1/` to `reviews/anatomy-M6/` and, for the first pass on §3.1, `reviews/anatomy-three-prime/`. The
small-side floors of §6.2 and the rigidity of §5.5 are computer-assisted. Each statement carries one label:

| Label here | Meaning | Status in `CLAIMS.md` |
|---|---|---|
| **LEAN** | kernel-checked (cited row) | LEAN |
| **REFEREED** | written proof, re-derived by two independent referees (three for §3.1); repairs applied; proofs completed by a referee are written out here | REFEREED |
| **PROVED** | proof written here by hand; not refereed | PROOF-UNREFEREED |
| **PROVED (sketch)** | the steps are given but not every inequality is written out; not refereed | PROOF-UNREFEREED |
| **COMPUTED** | exact integer or rational computation, reproduced by a script in this folder | EXACT |
| **COMPUTER-ASSISTED** | a proof whose finite part is a computer search; refereed twice, with every search re-run by both referees | REFEREED (computer-assisted) |
| **CONDITIONAL** | follows from a result that is not in this repository and is not certified here | — |
| **HEURISTIC** | a size or probability model; not a theorem | HEURISTIC |
| **CITED** | someone else's result, with what was read | — |

Checks (each output file is kept next to its script; `§10` lists commands and run times):
`identities.py` (sympy: every polynomial identity below; its labels are the section numbers of this note),
`exact_checks.py` (standard library: the exact counts of §§2.4, 2.5, 3, 7), `ec.gp` (PARI/GP: §4), `lattice.gp`,
`charvec973.py`, `rigidity58.py`, `collision59.gp` (§5), `small-side/` (§6.2), and in `toolkit/`: `q2_floor.gp` (§6.1),
`minimal59.py` (§6.3), `closing.py` and `gate.py` (§§1–2). No prior-art search was made for this note beyond the
sources named in §9; no novelty is claimed.

## 1. Setting and the closing condition

P and Q are finite disjoint sets of primes, M = ∏_{p∈P} p, A = M·Σ_{p∈P} 1/p, N = ∏_{q∈Q} q, B = N·Σ_{q∈Q} 1/q,
T = MN, T′ = AN + BM (the arithmetic derivative of T) and the *gap* D = MN − AB. A solution of #307 is a pair with
D = 0; then A = N and B = M (the frame, C2, **LEAN**), so T′ = M² + N².

**1.1 The child gap and the play identity (REFEREED).** Appending a prime p ∉ P ∪ Q to P and a prime q ∉ P ∪ Q ∪ {p}
to Q gives the child gap

    d = Dpq − ANp − MBq − MN,      and      (Dp − MB)(Dq − AN) = T² + D·d.                        (1.1)

The two factors are the gaps of the one-sided children: Dp − MB = D(P ∪ {p}, Q) and Dq − AN = D(P, Q ∪ {q}). So a
landing on a prescribed child gap d is a factorisation of T² + Dd in prescribed classes mod D. If D ≠ 0 and
T² + Dd ≠ 0, the map (p, q) ↦ (Dp − MB, Dq − AN) is injective, so a parent has at most 2τ(|T² + Dd|) landings at d
(ordered factorisations into two integers of either sign). The two factors can have opposite signs: for P = {3, 5, 7},
Q = the 63 primes from 11 to 331, p = 2 and q = 337, D > 0, Dp − MB < 0 and Dq − AN > 0. T² + Dd = 0 only when
(P ∪ {p}, Q) or (P, Q ∪ {q}) is already a solution, and then every q (resp. every p) lands on the same d. The
general-ratio form of (1.1) is `ratio-1-2/HALF-NOTE.md` (2.2).

**1.2 Forced closers (REFEREED).** If d = 0 with p, q prime, the frame applied to (P ∪ {p}, Q ∪ {q}) gives Ap + M = Nq
and Bq + N = Mp; solving,

    p = (N² + MB)/D,      q = (M² + AN)/D.                                                         (1.2)

Conversely, without the frame: if Dp = N² + MB and Dq = M² + AN, the product in (1.1) is N²M² = T², so Dd = 0 and
d = 0. So a parent closes in one step iff D > 0, D | N² + MB and both quotients are primes; the factor pair in (1.1) is
forced to be (N², M²). The remaining conditions are automatic. D > 0 because the quotients are positive. p ∉ P ∪ Q:
if p ∈ P then p | N², and if p ∈ Q then p | MB, so p | B, impossible as B ≡ N/p ≢ 0 (mod p); likewise for q. p ≠ q:
if N² + MB = M² + AN then N(N − A) = M(M − B), and gcd(M, N) = 1 gives N − A = kM and M − B = kN for an integer k;
then D = k(M² + N² − kMN) and Dp = M² + N² − kMN, so p = 1/k, which is not a prime. At D = 1 these are the closing
formulas of C1's certificate.

**1.3 One divisibility suffices (REFEREED).** A(N² + MB) = N(M² + AN) − MD and B(M² + AN) = M(N² + MB) − ND. Hence if
gcd(D, MN) = 1, then D | N² + MB ⇔ D | M² + AN (one direction uses gcd(D, N) = 1, the other gcd(D, M) = 1). If
gcd(D, MN) > 1, **neither** divisibility holds: if a prime ℓ | D divides M, then N² + MB ≡ N² and M² + AN ≡ AN are
nonzero mod ℓ, as A ≡ M/ℓ ≢ 0; if ℓ | N, then N² + MB ≡ MB and M² + AN ≡ M² are nonzero. So for D ≠ 0 the two
divisibilities are always equivalent, and gcd(D, MN) = 1 is necessary for a close.

Checks: `identities.py` §1.1–§1.3; `toolkit/closing.py --selftest` (random parents: the two divisibilities agree
whenever gcd(D, MN) = 1; at ratios other than 1, known solutions are recovered from the divisor enumeration of the
general-ratio identity). Its ratio-1 step (every closing prime pair found by enumerating all divisors of T² is the
forced pair) is vacuous: none of its 300 random parents has a closing pair, as a hit would be a solution of #307. At
ratio 1 the forced-closer formula rests on the algebra above.

## 2. Equivalent forms

**2.1 The square gate and the shift (REFEREED; the gate is Bado's union criterion, §9).** Let S be a non-empty finite
set of primes, T = ∏S, T′ its derivative. Then T′ + 2T = u² and T′ − 2T = v² for integers u > v > 0 if and only if S has
a split S = P ⊔ Q with T′ = M² + N², M = ∏P > N = ∏Q; then M = (u + v)/2, N = (u − v)/2, and the split is unique.

*Proof.* (⇐) T′ ± 2T = (M ± N)². (⇒) u ≡ v (mod 2) because u² − v² = 4T; M = (u + v)/2 and N = (u − v)/2 are
integers with MN = T and M² + N² = T′; T is squarefree, so M and N are coprime products of complementary subsets of S.
Uniqueness: M and N are determined by u and v. ∎

On such a split write E = A − N. From AN + BM = M² + N² we get (A − N)N = (M − B)M, and gcd(M, N) = 1 gives one integer j
with

    A = N + jM,   B = M − jN;      equivalently   (s − j)(t + j) = 1,  s = A/M, t = B/N.                (2.1)

(P, Q) is a solution iff j = 0. The *window*: Σ_{p∈S} 1/p = T′/T = M/N + N/M. If 2 < T′/T < 5/2 then 1 < M/N < 2;
both sides are non-empty in the window (N = 1 would force M < 2), so s, t > 0 and −N/M < j < M/N, so j ∈ {0, 1}.
**(REFEREED)**

**2.2 Shift parity (REFEREED).** Let T be even (a support containing 2) and suppose the gate holds. If N is odd, then
j ≡ T − Σ_{q∈Q} q (mod 8); if M is odd, then j ≡ Σ_{p∈P} p − T (mod 8). In both cases j ≡ ω(odd side) (mod 2).

*Proof (N odd).* jN = M − B = M − N′, and N′ = Σ_{q} N/q ≡ N·Σ_q q (mod 8) because q⁻¹ ≡ q (mod 8). Multiply by
N⁻¹ ≡ N (mod 8): j ≡ MN − Σ q. The case M odd is the same with A − N = jM. ∎

So in the window an even gate whose odd side has an even number of primes **is** a solution, and non-existence of
solutions with 2 ∈ S in the window is equivalent to: every even gate in the window has an odd number of primes on its
odd side. Solutions with 2 ∉ S are not covered by this. (Compare the parity law 2 ∈ P ⇒ |Q| even, C82 item 1,
**LEAN**.)

**2.3 Determinant recovery (REFEREED).** For *any* split of S with gap D (either side may be empty), AN + BM = T′ and
AN·BM = AB·T = (T − D)T, so AN and BM are the roots of

    z² − T′z + T(T − D) = 0.                                                                       (2.2)

The root AN is divisible by every prime of Q and by no prime of P (A ≡ M/p ≢ 0 mod p). Hence (S, D) determines the
split up to exchanging P and Q, and a gap D occurs on S at all only if T′² − 4T(T − D) is a square. Checks:
`identities.py` §2.3; `toolkit/gate.py --selftest` (2,000 random splits recovered from support and gap, and splits
with an empty side).

**2.4 Second-derivative form (REFEREED).** Let M be squarefree and composite, N = M′ squarefree and coprime to M (so
N > 1), P and Q their prime sets. Then M″ = N′ = N·Σ_Q 1/q = M·(Σ_P 1/p)(Σ_Q 1/q), so
k := M″/M = (Σ_P 1/p)(Σ_Q 1/q), and #307 asks for k = 1.

*Lemma (largest-prime congruence).* If M | M″ and q is the largest prime of N = M′, then M″ = M ⇔ M ≡ N/q (mod q).

*Proof.* k is a positive integer, as M | M″ and M″ = N′ > 0 (N > 1). Modulo q, N′ ≡ N/q, so kM ≡ N/q; as q ∤ M,
M ≡ N/q (mod q) ⇔ k ≡ 1 (mod q). Let H_q = Σ_{ℓ≤q} 1/ℓ over primes ℓ ≤ q; Σ_Q 1/q′ ≤ H_q. If M ≥ N then
Σ_P 1/p = N/M ≤ 1 and k ≤ H_q. If M < N ≤ ∏_{ℓ≤q} ℓ then M has r < π(q) prime factors (r ≥ π(q) would give
M ≥ ∏_{ℓ≤q} ℓ ≥ N); any r distinct primes have reciprocal sum at most that of the first r primes, so Σ_P 1/p ≤ H_q and
k ≤ H_q². Finally H_q ≤ ½ + ½ log q: for odd n ≥ 3, 1/n ≤ ½∫_{n−2}^{n} dx/x, so the odd primes contribute at most
½ log q. Hence 1 ≤ k ≤ max(H_q, H_q²) ≤ max((1 + log q)/2, (1 + log q)²/4) < q + 1, and k ≡ 1 (mod q) forces k = 1. ∎

(The bound H_q² < q + 1 also follows from Rosser–Schoenfeld's H_q < log log q + B + 1/log²q, B = 0.2615 (CITED, §9;
stated there for q ≥ 286). For 3 ≤ q < 286 that citation does not apply, and the inequality is a direct computation:
both forms hold for every prime 3 ≤ q ≤ 10⁵, `exact_checks.py` [2.4].)

**COMPUTED:** among the 106,460 squarefree M < 3·10⁵ with M′ > 1 squarefree and coprime to M, none has M | M″
(`exact_checks.py` [2.4]). (Each prime M has M′ = 1 and M″ = 0; these trivial cases are excluded by M′ > 1.)

**2.5 Q determines P, and the determinant line.**
- *Q-determines-P (REFEREED; it is C2).* A solution has M = B = N′. If |Q| = w ≥ 1 then N = e_w(Q) and
  M = e_{w−1}(Q), and the remaining condition is M′ = N. Conversely, if M := e_{w−1}(Q) satisfies M′ = e_w(Q) = N,
  then M is squarefree and coprime to N: for q ∈ Q, M ≡ N/q ≢ 0 (mod q), so gcd(M, N) = 1; and if ℓ² | M then
  ℓ | M′ = N, so ℓ ∈ Q, against q ∤ M. Then A = M′ = N and B = N′ = M, so D = 0.
- *The exact determinant line (REFEREED).* Fix coprime m, a and d ≠ 0 with gcd(d, ma) = 1. The integer points of
  mn − ab = d are n = n₀ + ak, b = b₀ + mk. As a is a unit mod d, n runs through every class mod |d| once in any |d|
  consecutive k: exactly φ(|d|) points have gcd(n, d) = 1. The condition d | m² + an fixes n ≡ −m²a⁻¹ (mod |d|), one
  class, which is a unit class as gcd(m, d) = 1. On it d | mb + n² as well, by the identity
  a(n² + mb) = n(m² + an) − m(mn − ab) = n(m² + an) − md (§1.3 with (M, N, A, B, D) = (m, n, a, b, d)) and
  gcd(a, d) = 1; conversely, at a point with gcd(n, d) = 1, d | mb + n² gives d | n(m² + an), so d | m² + an. So
  exactly one point in every |d| consecutive ones has both closers integral: one among the φ(|d|) points with
  gcd(n, d) = 1. **COMPUTED:** 174 windows (three frames (m, a), all d < 60 coprime to ma), 0 violations
  (`exact_checks.py` [2.5]).
- *The residual equation.* In a child (m, n, a, b) = (Mp, Nq, Ap + M, Bq + N) the constraint is b = n′. Eliminating k,
  the line becomes

      m·n − a·n′ = d,                                                                              (2.3)

  which for m = a = d = 1 reads n′ = n − 1 (primary pseudoperfect numbers) and for (m, a, d) = (δ, δ − 1, δ²) is Bado's
  defect identity (§9).
- *Divisor forms (REFEREED; `identities.py` §2.5).* For n = pq: (mp − a)(mq − a) = md + a². For n = pqr, with
  G = mp − a: (Gq − ap)(Gr − ap) = Gd + a²p². So for m, a, d ≥ 1 there are at most ⌊τ(md + a²)/2⌋ two-prime solutions
  p < q: md + a² > 0, the two factors cannot both be negative (then (a − mp)(a − mq) < a² < md + a²), and p < q
  excludes equal factors. For d < 0 the count fails: (m, a, d) = (1, 10, −79) has md + a² = 21 and the three solutions
  n = 21, 221, 341.
- *Bounded weight is finite (REFEREED; proof completed by the referees).* Let m, a, d ≥ 1 and let n be squarefree with
  ω(n) = w solve (2.3). Then n ≤ 2d·B_w, where B₀ = 1 and B_{i+1} = 2awB_i², i.e. B_i = (2aw)^{2^i − 1}. (Both
  hypotheses are needed: n = 5⁴ with m = a = 1 has d = n − n′ = 125 and 2dB₁ = 500 < 625.)

  *Proof.* Let p₁ < … < p_w be the primes of n, U_i = p₁⋯p_i (U₀ = 1) and
  δ_i = m − a·Σ_{j≤i} 1/p_j = (mU_i − aU_i′)/U_i. The δ_i are nonincreasing and δ_w = d/n > 0, so every numerator is a
  positive integer and δ_i ≥ 1/U_i. Also δ_i − δ_w = a·Σ_{j>i} 1/p_j ≤ aw/p_{i+1}. Let i* be the least i with
  δ_i < 2δ_w (i* ≤ w). For i < i*, δ_w ≤ δ_i/2, so aw/p_{i+1} ≥ δ_i − δ_w ≥ δ_i/2 ≥ 1/(2U_i), hence p_{i+1} ≤ 2awU_i
  and U_{i+1} ≤ 2awU_i²; by induction U_i ≤ B_i for i ≤ i*. If i* < w, then d/n = δ_w > δ_{i*}/2 ≥ 1/(2U_{i*}), so
  n < 2dU_{i*} ≤ 2dB_w (B_i is nondecreasing). If i* = w, the first case never occurs and n = U_w ≤ B_w ≤ 2dB_w. ∎

  Consequently, for fixed (m, a, w) only finitely many d ≥ 1 admit a squarefree solution of weight w whose closer
  y = (m² + an)/d is integral. Indeed y ≤ m²/d + a·n/d ≤ m² + 2aB_w, and
  (my − a)n − ay·n′ = y(mn − an′) − an = yd − an = m², with my − a ≥ 1 because ay·n′ > 0. So n solves (2.3) with
  (m̃, ã, d̃) = (my − a, ay, m²), all ≥ 1 and bounded in terms of (m, a, w); the bound (which uses no coprimality)
  gives n ≤ 2m²·B̃_w, and d = mn − an′ < mn is bounded.

## 3. Barriers

Here a *core* is a parent, moving primes are appended to it, and the question is how much the closing congruence
modulo d can be steered by choosing residues. The baseline is one closing residue class in d (§2.5).

**3.1 Three same-side primes (REFEREED, three passes; proof in Appendix A).** Let d ≥ 1, S ∈ ℤ/d, T ∈ (ℤ/d)^× and

    N_d(S, T) = #{(a, b, c) ∈ ((ℤ/d)^×)³ : a + b + c ≡ S, abc ≡ T}.

Then N_d is multiplicative and

    N_d(S, T) ≤ d · ∏_{ℓ^e ∥ d, ℓ ≠ 3} (e + 5) · ∏_{3^e ∥ d} (4e + 14)/3 ≤ (4/3) · d · ∏_{ℓ^e ∥ d} (e + 5),

from the local bounds N ≤ ℓ^e[(2 − 2/ℓ)(1 + ⌊e/2⌋) + 2/ℓ] ≤ (e + 2)ℓ^e (ℓ > 3), ((4e + 14)/3)·3^e (ℓ = 3),
(e + 2)·2^e (ℓ = 2). The 3-adic factor (4e + 14)/3 exceeds e + 5 for e ≥ 2, hence the 4/3. The form
N_d ≤ d·∏(e + 5) holds on every computed case (the true 3-adic maxima are 3, 9, 54, 162, then 3·3^e for e ≥ 5,
computed to e = 8) but is not proved.
*Use:* appending three primes u, v, w to P of a core with s = A/M, t = B/N, h = M/N units mod d, the child is closable
mod d by a later 1+1 step iff 1/u + 1/v + 1/w ≡ t⁻¹ − s and 1/(uvw) ≡ −ht; if some ℓ | d divides t there are no
solutions. So no choice of three same-side residues gains more than a factor d^{O(1/log log d)} over the baseline. The
modulus d here is fixed; in the application it is a divisor of the child's gap, which depends on the triple itself, so
the count bounds the residue triples for each fixed d only. A factor growing with e is needed: for ℓ ≡ 1 (mod 3) and
e ≥ 2 the maximum is ((ℓ − 1)e − 2)ℓ^{e−1} (COMPUTED on every case computed in the three referee passes, ℓ^e up to
7⁵, 13⁴, 19³, 31³, 37³, 43², 61², 67²; a closed form fitted to these values, not proved; it fails at e = 1, e.g. the
maximum is 9 at ℓ = 7). **COMPUTED here:** max_{S,T} N_d = 6, 9, 40, 54, 70, 225 for d = 5, 7, 25, 27, 49, 125
(`exact_checks.py` [3.1], which also prints the proved bound).

**3.2 Bilinear and block bounds (REFEREED).** Put 𝔅(L) = Σ_{x mod L} gcd(x, L) = L∏_{p^e∥L}(1 + e(1 − 1/p)).
- *Primitive bilinear congruence.* If c, f, g, h have no common prime factor dividing L, then cxy + fx + gy + h ≡ 0
  (mod L) has at most 𝔅(L) solutions. *Proof.* Both sides are multiplicative (CRT; primitivity is a condition at each
  p | L), so let L = p^e. If c is a unit, (cx + g)(cy + f) ≡ fg − ch; x ↦ cx + g is a bijection, and for each value X
  of the first factor the number of y is gcd(X, p^e) or 0, so there are at most Σ_X gcd(X, p^e) = 𝔅(p^e) solutions. If
  p | c and g is a unit, cx + g is a unit for every x, so each x has exactly one y: p^e ≤ 𝔅(p^e) solutions; f a unit is
  symmetric. If p divides c, f and g, primitivity makes h a unit and there are no solutions. ∎ **COMPUTED:** the maxima
  over primitive coefficients are 5, 8, 9, 20, 21 = 𝔅(L) for L = 3, 4, 5, 8, 9 (`exact_checks.py` [3.2]).
- *Arbitrary blocks.* Append disjoint blocks U, V of moving primes to P and Q, with C = U′, E = V′ (u, v, a, b the
  core's M, N, A, B, so D = uv − ab). The closing equations aU + uC = vV, bV + vE = uU give DU = ubC + v²E and
  DV = u²C + avE, and u(ubC + v²E) − b(u²C + avE) = vDE; so when gcd(D, uv) = 1 (then also gcd(D, ab) = 1, as ab ≡ uv
  modulo each prime of D) either congruence modulo D implies the other. *Claim:* for m ≥ 3 moving primes, both blocks
  non-empty, at most φ(D)^{m−2}𝔅(D) ≤ D^{m−2}𝔅(D) of the unit residue vectors (moving primes prime to D) satisfy
  D | ubC + v²E: a fraction D^{−1+o(1)}, uniformly in the block lengths. *Proof.* By CRT it suffices to count modulo
  each ℓ^e ∥ D. Freeze all coordinates but two, x and y, on one side; on U, with R the product of the frozen U-primes,
  C = xy·R′ + (x + y)·R, so ubC + v²E is the bilinear form with c = ubR′, f = g = ubR, h = v²E (on V likewise
  c = v²R′_V, f = g = v²R_V, h = ubC). Choose the side prime by prime. If ℓ ∤ uv, then u, v and b are units mod ℓ
  (ab ≡ uv), and either side with at least two moving primes (one exists, as m ≥ 3) has f = g a unit. If ℓ | u, then
  ℓ | ab, ℓ ∤ a (gcd(M, A) = 1), so ℓ | b, and ℓ ∤ v: freeze in V, where f = g = v²R_V is a unit, or, if |V| = 1,
  ubC + v²E ≡ v² ≢ 0 (mod ℓ) and there are no solutions. If ℓ | v, the same with U. In every case the frozen
  congruence is primitive at ℓ, and the bilinear bound gives at most 𝔅(ℓ^e) pairs for each of the φ(ℓ^e)^{m−2}
  frozen choices. ∎ The same bound holds for residue vectors with at most one frozen coordinate ≡ 0 modulo each prime
  of D (then R′ is a unit and c is a unit), which covers every vector of distinct primes, since a prime is ≡ 0 mod ℓ
  only if it is ℓ. For arbitrary residue vectors the bound is not proved.
- *Mixed triple.* For two added primes x, y on P and one z on Q, eliminating z gives Dxy − ub(x + y) = v², i.e.

      (Dx − ub)(Dy − ub) = (ub)² + Dv²,                                                            (3.1)

  a divisor problem (`identities.py` §3.2). If D > 0 both factors are positive: if both were negative, then Dy < ub
  and Dxy − ub(x + y) = x(Dy − ub) − uby < 0, against v² > 0.
- *Two plus two.* Let x, y be the inverses mod d of two primes added to P and z, w of two added to Q (units mod d), and
  T := t + z + w the child's t. The child is closable mod d iff x + y ≡ σ := T⁻¹ − s and xy ≡ −hT·zw. For fixed T put
  τ = T − t and κ = −hT; the solutions are the pairs (x, z) with x(σ − x) ≡ κz(τ − z) (then y = σ − x, w = τ − z).
  At an odd prime power p^e, completing squares gives X² − κZ² ≡ K := σ² − κτ² with X = 2x − σ, Z = 2z − τ. If κ is a
  square λ², the substitution U = X − λZ, V = X + λZ is invertible and UV ≡ K has at most 𝔅(p^e) solutions. If κ is a
  non-square, X² − κZ² is the norm form of the unramified quadratic extension: for v_p(K) = j < e solutions need j even
  and number p^{e−1}(p + 1) ≤ 𝔅(p^e), and for K ≡ 0 they number p^{2⌊e/2⌋} ≤ p^e. At p = 2, σ and τ are even (sums
  of two units), and X = x − σ/2, Z = z − τ/2 give X² − κZ² ≡ K′ := (σ/2)² − κ(τ/2)² (mod 2^e); since
  #{X : X² ≡ c} ≤ 4·2^{⌊v₂(c)/2⌋} and #{Z : v₂(K′ + κZ²) ≥ 2i} ≤ 2·2^{e−i}, there are at most 4(1 + ⌊e/2⌋)2^e ≤
  4𝔅(2^e) solutions (`reviews/anatomy-M3/referee-b.md`, C105 (c)). So for each T there are at most 𝔅(d) admissible
  choices if d is odd and 4𝔅(d) in general, and at most d𝔅(d), resp. 4d𝔅(d), in all (the constant 1 at even d holds on
  the even moduli computed by the referees, d ≤ 32, but is not proved). The admissible fraction of the φ(d)⁴ unit
  vectors is d^{−2+o(1)}: the two-congruence baseline, no local gain. More generally, any split with at least four
  moving unit residues contains a 3+0, 0+3 or 2+2 sub-split; freezing the other residues and applying 3.1 (or its
  mirror on Q) or the 2+2 bound gives at most d^{m−2+o(1)} admissible vectors of m moving residues, i.e. no local gain
  beyond d^{o(1)} over the baseline.

**3.3 The ramified 2+1 exception (REFEREED; the counts COMPUTED).** Work with unit residues mod d: s = A/M, t = B/N,
h = M/N, x and y the **inverses** mod d of two primes added to P, z the inverse of one prime added to Q, and T = t + z
(the child's t). The child is closable mod d iff x + y = T⁻¹ − s and xy = −hT(T − t), i.e.

    [T(x − y)]² = F(T) := (1 − sT)² + 4hT³(T − t)                                                (3.2)

(`identities.py` §3.3). For even d there are no admissible triples (t and z are units, so T is even and not a unit);
let d be odd.

*Bound.* The admissible ordered unit triples number at most ∏_{p^e∥d} 10(e + 1)p^{7e/6} = d^{7/6+o(1)}. *Proof.* Fix
p^e ∥ d. For each T, x + y is fixed and x − y = w/T with w² ≡ F(T), so N_{p^e} ≤ Σ_T r(F(T)), where
r(n) = #{w mod p^e : w² ≡ n} is 0 if v_p(n) = k < e with k odd, at most 2p^{k/2} if k < e is even, and p^{⌊e/2⌋} if
n ≡ 0. F = 4hT⁴ − 4htT³ + s²T² − 2sT + 1 has unit leading coefficient and constant term 1, so F = 4h∏(T − α_i) with
integral roots α_i in an extension of ℚ_p. No class mod p contains all four roots: F ≡ 4h(T − ρ)⁴ (mod p) would give
t = 4ρ, s = 8hρ³, s² = 24hρ² and 4hρ⁴ = 1, hence 16·(4hρ⁴) = 24, i.e. 16 ≡ 24 and p | 8. So if v_p(F(T)) ≥ k, then
v_p(T − α_i) ≥ k/3 for some root α_i in the class of T, and n_k := #{T mod p^e : v_p(F(T)) ≥ k} ≤ 4p^{e−⌈k/3⌉}.
Hence

    N_{p^e} ≤ 2p^e + Σ_{k even, 2 ≤ k < e} 2p^{k/2}·n_k + p^{⌊e/2⌋}·n_e
            ≤ 2p^e + Σ_{k even, 2 ≤ k < e} 8p^{e − ⌈k/3⌉ + k/2} + 4p^{e − ⌈e/3⌉ + ⌊e/2⌋} ≤ 8(e + 1)p^{7e/6},

since k/2 − ⌈k/3⌉ ≤ k/6. ∎ *Refinements.* Every exponent above is at most e + ⌊e/2⌋/3, so the count is at most
d·∏8(e + 1)·(∏p^{⌊v_p(d)/2⌋})^{1/3}, and a squarefree d gives no gain beyond d^{o(1)}. On the T with v_p(F(T)) = k < e,
v_p(x − y) = k/2, and the gain exponent k/2 − ⌈k/3⌉ is at most (k/2)/3; so the triples with gcd(x − y, d) ≤ H number
at most d^{1+o(1)}H^{1/3}. This covers the triples coming from two primes p₁, p₂ with |p₁ − p₂| ≤ H, since
gcd(x − y, d) = gcd(p₂ − p₁, d); residue counts do not see the sizes of primes, so the refinement is stated this way.

*Sharpness (REFEREED; family).* For a prime p ≥ 5 with (3/p) = 1 (i.e. p ≡ ±1 mod 12), let q ∈ ℤ_p be a root of
3q² + 6q − 1 and h = 1/(4q), s = (1 + 3q)/(2q), t = 3 + q. Then F = 4h(T − 1)³(T − q) (`identities.py` §3.3).
q, 1 − q and 2 + q are units (q ≡ 0, 1, −2 would give 3q² + 6q − 1 ≡ −1, 8, −1). So every T ≡ 1 (mod p^{⌈e/3⌉}) is a
unit with T − t ≡ −(2 + q) a unit and F(T) ≡ 0 (mod p^e); these p^{e−⌈e/3⌉} values of T each give p^{⌊e/2⌋} square
roots w, so there are at least p^{e−⌈e/3⌉+⌊e/2⌋} admissible triples, which is d^{7/6} when 6 | e. For p ≡ ±5 (mod 12)
F has no triple root mod p. **COMPUTED** (`exact_checks.py` [3.3]): for d = 11⁶ and
(s, t, h) = (296063, 1378416, 590921) ≡ (9, 6, 1) mod 11 (the family with q ≡ 1378413), the Taylor coefficients of F
at T = 1 have 11-adic valuations 7, 6, 6, 0, 0 (orders 0–4), and the exact number of admissible ordered unit triples
mod 11⁶ is 20,292,426 = (126/11)·11⁶ ≥ 11⁷ = d^{7/6}. Of these, 19,488,502 have F(T) ≡ 0 mod d and so x ≡ y mod
11³ = √d; the other 803,924 do not. So two distinct primes realising the excess over d differ by at least √d. At
d = 13⁶ the family gives exactly 66,090,154 ≥ 13⁷ admissible triples. The gain d^{1/6} is local; it is not a statement
about prime pairs in a box.

**3.4 Simultaneous local approximation: no claim.** An earlier draft stated that prime extensions of any start with
2 ∈ P can meet every congruence and quadratic-residue condition at the primes of the support, modulo any fixed L,
except at one prime per side, and drew from it a limit on congruence-based non-existence proofs. That statement is
withdrawn, and no claim of this kind is made here: no written proof of it exists in this repository, its terms (the
target masses, "near", the class of conditions) and its quantifier order were never fixed, and it rested on a step
flagged as unchecked and on a large-sieve input that was not read. *Data only (COMPUTED, `exact_checks.py` [3.4]).*
With E_P = A − N − jM and E_Q = B − M + jN: P = {2, 2003}, Q = {5, 401} has M′ = 2005 = N, so E_P = 0 (j = 0), and
E_Q = −3600; P = {2, 3, 5, 59}, Q = {89} has M′ = 1859 = N + M, so E_P = 0 (j = 1), and E_Q = −1680. Their reciprocal
sums are 0.703 and 1.062, far from the gate window, and neither is a gate.

**3.5 Reciprocity at the odd primes of the support is blind to the split (REFEREED).** At every odd prime ℓ | T, both
T′ + 2T and T′ − 2T are ≡ T/ℓ ≢ 0 (mod ℓ) (every other term of T′ contains ℓ), so by Hensel's lemma each is a square
in ℤ_ℓ iff ((T/ℓ)/ℓ) = 1 — a condition on S alone (it is C56's Legendre condition), the same for every split and every
j. Modulo ℓ the shift relations (2.1) reduce to the j-free congruences M/ℓ ≡ N (ℓ ∈ P) and N/ℓ ≡ M (ℓ ∈ Q), which give
T/ℓ ≡ N² resp. M². So no condition modulo an odd prime ℓ | T coming from the gate equations — in particular no
Legendre-symbol condition at those primes — detects j. The statement concerns conditions modulo ℓ (ℓ-adically) only:
modulo ℓ² the shift appears (for ℓ ∈ P, A ≡ N + jM (mod ℓ²) with M ≢ 0 mod ℓ²), and at ℓ = 2 the congruence of §2.2
detects the parity of j.

## 4. Chains of gates

Call S an (r = 1) *gate support* if S is squarefree and T′ ± 2T are squares (§2.1).

**4.1 No-chaining congruence theorem (REFEREED).** If U and pU are gate supports (p an odd prime, p ∤ U), then 2 | U,
p ≡ 3 (mod 4), and (p/ℓ) = 1 for every odd prime ℓ | U.

*Proof.* If U is odd, its gate gives U′ = M² + N² with M, N odd, so U′ ≡ 2 (mod 8) is even; then (pU)′ = pU′ + U is
odd, but pU is odd too and needs (pU)′ ≡ 2 (mod 8). So U = 2u with u odd; an even gate has U′ = (2m)² + n² with m, n
odd, so U′ ≡ 5 (mod 8), and likewise (pU)′ = pU′ + 2u ≡ 5. Hence 5p ≡ 5 − 2u (mod 8), which gives p ≡ 7 (mod 8) if
u ≡ 1 (mod 4) and p ≡ 3 (mod 8) if u ≡ 3 (mod 4). At odd ℓ | U: U′ is a nonzero square mod ℓ (ℓ divides exactly one of
M, N) and so is (pU)′ ≡ pU′ (mod ℓ); hence (p/ℓ) = 1. ∎

**4.2 No gate diamond (REFEREED).** U, pU, qU and pqU (p ≠ q odd primes not dividing U) cannot all be gate supports: by
4.1, p ≡ q ≡ 3 (mod 4), (p/q) = 1 (from qU, pqU) and (q/p) = 1 (from pU, pqU), against quadratic reciprocity. So the
primes added along a tower of gates form a transitive subtournament of the quadratic-residue tournament. (A gate
support has at least 60 primes (C3; §6.3) and none is known, so 4.1 and 4.2 may be vacuous.)

**4.3 The deletion curve (REFEREED; ranks COMPUTED).** Let S be a gate support with split ratio X = M/N, and let c > 0
be the reciprocal sum of a set of primes deleted from S, c ≠ 4. If the remaining support is also a gate, then
(T′/T − c)² − 4 is a rational square (the remaining support has derivative-to-product ratio T′/T − c), i.e.

    W² = (X² − cX + 1)² − 4X² = (X² − (c + 2)X + 1)(X² − (c − 2)X + 1)                         (4.1)

has a rational point with this X (`identities.py` §4.3; T′/T = X + 1/X on the gate of S). The curve (4.1) has the four
rational points (0, ±1) and the two points at infinity, and its Jacobian is

    E_c :  V² = X³ + (c² − 8)X² + 16X.                                                             (4.2)

*Proof of (4.2) for all c* (`identities.py` §4.3). The invariants of the quartic X⁴ − 2cX³ + (c² − 2)X² − 2cX + 1 are
I = c⁴ − 16c² + 16 and J = −2t³ + 48t² − 240t − 128 (t = c²); the classical Jacobian Y² = X³ − 27IX − 27J has
c₄ = 1296I and c₆ = 23328J, while c₄(E_c) = 16I and c₆(E_c) = 32J. So the two curves are isomorphic over ℚ(c) by the
scaling u = 3 (1296I = 3⁴c₄(E_c), 23328J = 3⁶c₆(E_c)), and since (4.1) has the rational point (0, 1), it is
ℚ-isomorphic to E_c for every rational c ∉ {0, ±4} (where the quartic is squarefree). ∎ `ec.gp` [4.2] compares reduced
minimal models at eight values of c as a spot check. If #E_c(ℚ) = 4, the four points above are all the rational points
of (4.1), all with X ∈ {0, ∞}, so **no squarefree support of any size is a gate both before and after the deletion.**
**COMPUTED** (`ec.gp` [4.3]; PARI/GP ellrank and elltors): rank 0 at p = 2, 5, 17, 53 and for the eight depth-2 pairs
below comes from a 2-isogeny descent (re-implemented independently by both referees); at p = 29 a plain 2-descent bounds
the rank only by 2, and ellrank reaches 0 through the Cassels–Tate pairing (Ш(E)[2] ≅ (ℤ/2)²), with L(E, 1) ≈ 1.694 ≠ 0
(numerical) as a cross-check.
- c = 1/p, p ≤ 59: rank 0 exactly for p = 2, 5, 17, 29, 53; rank 1 for 3, 7, 11, 19, 23, 37, 41, 43, 47, 59; rank 2
  for 13, 31. Torsion ℤ/4, except ℤ/8 at p = 2, whose extra points have X ∈ {−1, 2, 1/2}: X = −1 is not a ratio of
  positive integers, and X = 2, 1/2 have W = 0, which would force the remaining support to have ratio Y with
  Y + 1/Y = 2, i.e. Y = 1 and M = N, possible only for the empty support, which is not a gate.
- c = 1/p + 1/q: rank 0 for (p, q) = (2, 5), (2, 7), (2, 11), (2, 17), (2, 19), (3, 5), (3, 11), (3, 19); rank 1 or 2
  for (2, 3), (3, 7), (5, 7). Torsion ℤ/4.

Among p ≤ 59 the odd rank-0 primes 5, 17, 29, 53 are ≡ 1 (mod 4) and already excluded by 4.1; at depth 1 below 60 the
curve adds only p = 2, which 4.1 (p odd) does not reach. The primes ≡ 3 (mod 4) come from the family of 4.5, and the
curve also gives the depth-2 statements. Positive rank does not give gates: for p = 11 the rational point X = 35/22
gives supports 770 and 70, but 770′ = 719 ≠ 35² + 22² and 70′ = 59 ≠ 7² + 10² (`ec.gp` [4.6]).

**4.4 Root numbers (COMPUTED).** W(E_{1/p}) = (−1)^{ω₁(16p² − 1)}, ω₁ = the number of prime factors ≡ 1 (mod 4),
for all 77 odd primes p ≤ 400 (`ec.gp` [4.4]). It is consistent with the ranks above (W = +1 at ranks 0 and 2).

**4.5 A rank-0 family.** Let p ≡ 2 (mod 3) with 4p − 1 and (4p + 1)/3 prime. *Claim (PROVED (sketch) by a
closed-form 2-isogeny descent; unrefereed and not reproduced here):* E_{1/p} has rank 0. The family is infinite under
Dickson's conjecture. **COMPUTED:** its 13 members below 2000 are 5, 17, 53, 197, 563, 617, 683, 743, 797, 827, 977,
1607, 1877, each with ellrank bounds [0, 0] (`ec.gp` [4.5]); five of them (563, 683, 743, 827, 1607) are ≡ 3 (mod 4)
and so are not covered by 4.1.

> **Theorem.** Let p be an odd prime such that 16p² − 1 is squarefree and all its prime factors are ≡ 3 (mod 4). (This
> holds in particular when 4p − 1 and (4p + 1)/3 are both prime, since then 16p² − 1 = 3(4p − 1)·(4p + 1)/3, with
> 4p − 1 ≡ 3 and (4p + 1)/3 ≡ 7 (mod 8).) Then E_{1/p}(ℚ) ≅ ℤ/4. Hence the four points (0, ±1), ∞± are the only
> rational points of (4.1) with c = 1/p, and no squarefree support of any size is a gate both before and after deleting
> p. Moreover E_{1/p}(ℚ)_tors ≅ ℤ/4 for **every** odd prime p, and E_{1/2}(ℚ)_tors ≅ ℤ/8.
>
> Status: PROVED (2-isogeny descent on E₁ : y² = x(x + 1)(x + 16p²); torsion by Lemma 3). COMPUTED: all 2,335 members of G
> below 10⁶ (795 of them in the original family) checked by an independent descent program, by elltors and by
> ellrank (upper bound 0); scripts in `anatomy/c110/`. The infinitude of either family is conditional on Dickson's (prime k-tuples) conjecture.
>
> p = 29 (outside both families): rank 0 by a 2-isogeny descent on the isogenous curve y² = x(x − 115²)(x − 117²),

**Proof.**

Notation. Throughout, p is an odd prime and R = 4p − 1, S = 4p + 1. These are coprime and odd, and RS = 16p² − 1.
Hypothesis (H): RS is squarefree and every prime ℓ | RS has ℓ ≡ 3 (mod 4).

We use the integral model E = E_{1/p} : y² = x(x² + (1 − 8p²)x + 16p⁴), obtained from (4.2) by (X, V) = (x/p², y/p³).
Its 2-isogenous curve (kernel (0, 0)) is

    E′ : y² = x(x² + (16p² − 2)x + 1 − 16p²) = x(x − 1)(x + 16p² − 1),

and x ↦ x + 1 takes E′ to

    E₁ : y² = x(x + 1)(x + 16p²) = x(x² + (16p² + 1)x + 16p²).

The curve E₁ has the 2-isogeny with kernel ⟨(0, 0)⟩ onto

    Ē₁ : y² = x(x² − 2(16p² + 1)x + (16p² − 1)²) = x(x − R²)(x − S²),

because (16p² + 1)² − 4·16p² = (16p² − 1)² and 16p² + 1 ± 8p = (4p ± 1)². Isogenous curves have equal rank, so
rank E = rank E₁.

Descent formula (Silverman–Tate, *Rational Points on Elliptic Curves*, III.6). For C : y² = x(x² + ax + b) and
C̄ : y² = x(x² − 2ax + a² − 4b), we have 2^{rank C} = |α(C(ℚ))|·|ᾱ(C̄(ℚ))|/4. Here α sends (x, y) to x mod ℚ*², and the
point (0, 0) to b. Moreover d ∈ im α only if d is a squarefree divisor of b and the quartic N² = dM⁴ + aM²e² + (b/d)e⁴
has a solution with (M, e) ≠ (0, 0). In particular the quartic must be soluble over every ℚ_v.

**Step 1: |α(E₁(ℚ))| = 4.** Here a = 16p² + 1, b = 16p², and the candidates are d ∈ {±1, ±2, ±p, ±2p}.
- *Image of torsion.*
  - (−1, 0) ↦ −1.
  - (4p, ±4p(4p + 1)) ∈ E₁(ℚ), since 4p(4p + 1)(4p + 16p²) = 16p²(4p + 1)². It maps to p.
  - So im α ⊇ {±1, ±p}.
- *The classes ±2, ±2p are not 2-adically soluble.* Take (M, e) ∈ ℤ₂² primitive and F = dM⁴ + aM²e² + (b/d)e⁴. Use
  p² ≡ 1 (mod 8), and that 16p² and 8p² are ≡ 0 (mod 8).
  - M, e odd: F ≡ d + 1 + b/d (mod 8). This is 3, 7, 2p + 1 and 1 − 2p for d = 2, −2, 2p and −2p (the last two are
    ∈ {3, 7}). So F is a unit that is not ≡ 1 (mod 8).
  - M = 2m, m odd, e odd: F = 4(4dm⁴ + am²e² + (4p²/d)e⁴). The bracket is ≡ 0 + 1 + 4p²/d (mod 8), i.e. 3, 7,
    1 + 2p and 1 − 2p for d = 2, −2, 2p and −2p. None of these is ≡ 1 (mod 8), so F is not a square.
  - M ≡ 0 (mod 4), e odd: v₂(F) = v₂(b/d) = 3, which is odd.
  - e even, M odd: v₂(F) = v₂(dM⁴) = 1, which is odd.
- So im α ⊆ {±1, ±p}, and |α(E₁(ℚ))| = 4.

**Step 2: ᾱ(Ē₁(ℚ)) = {1}.** For Ē₁ we have ā = −(R² + S²) and b̄ = R²S². The candidates are the squarefree divisors
of R²S², namely ±d with d | RS (squarefree by (H)). The quartic factors:

    d·N² = (dM² − R²e²)(dM² − S²e²).

- *d < 0.* The coefficients d, −(R² + S²) and R²S²/d are all negative, so there is no real solution.
- *d > 1.* Pick a prime ℓ | d. By (H), ℓ is odd, ℓ ≡ 3 (mod 4), and ℓ divides exactly one of R, S, exactly once. Say
  ℓ ∥ R and ℓ ∤ S (the other case is symmetric). Take (M, e) ∈ ℤ_ℓ² primitive.
  - ℓ ∤ Me: v_ℓ(dM² − R²e²) = 1, and dM² − S²e² ≡ −S²e² is a unit. Dividing by d = ℓ·d′ gives
    N² ≡ (d′M²)(−S²e²)/d′ = −(MSe)² (mod ℓ), with N a unit. So −1 would be a square mod ℓ, which is impossible.
  - ℓ | e (so M is a unit): both factors have v_ℓ = 1, so v_ℓ(RHS) = 2. But v_ℓ(dN²) is odd.
  - ℓ | M (so e is a unit): v_ℓ(dM² − R²e²) = 2, and the other factor is a unit, so v_ℓ(RHS) = 2. But v_ℓ(dN²) is odd.
- So only d = 1 survives.

**Step 3.** 2^{rank E₁} = 4·1/4 = 1, so rank E_{1/p} = rank E₁ = 0. ∎

(The surviving Selmer groups, {±1, ±p} and {1}, equal the torsion images, so the bound is sharp and no Ш[φ] appears.)

**Lemma 2 (p = 2).** 4p + 1 = 9 is a square, so the order-4 point of E_{1/2} is halved (Lemma 3), giving torsion ℤ/8.
The descent on E itself gives Sel^φ = {1, 2} (2 is the image of a torsion point) and Sel^φ̂ = {1, −7}, so rank 0
(computed; `anatomy/c110/t1.out`).

**Lemma 3 (torsion).** For every odd prime p, E_{1/p}(ℚ)_tors ≅ ℤ/4. For p = 2 it is ℤ/8.

*Proof.*
- E[2](ℚ) = ℤ/2, because the discriminant of x² + (1 − 8p²)x + 16p⁴ is 1 − 16p² < 0. So the torsion is cyclic.
- T = (4p², 4p²) is a point of order 4 (it is (X, V) = (4, 4c) on (4.2)), so the torsion is cyclic of order divisible by 4.
- *An order-8 point exists iff T ∈ 2E(ℚ).*
  - [2] = φ̂∘φ. The two rational preimages of T under φ̂ : E′ → E are the points of E′ with x = 1 ± 4p. This is
    checked symbolically in `tors3.gp`: x(φ̂(X, Y)) − 4p² has numerator (X − 1 − 4p)(X − 1 + 4p), and
    Y² = 16p²(4p ± 1)² there.
  - T ∈ φ̂(φ(E(ℚ))) iff one of these preimages lies in φ(E(ℚ)) = ker(α′ : E′(ℚ) → ℚ*/ℚ*²), i.e. iff 1 + 4p or 1 − 4p
    is a rational square.
  - 1 − 4p < 0, and 4p + 1 = k² gives p = ((k − 1)/2)((k + 1)/2), which is prime only for k = 3, p = 2.
- *No 3-torsion, for any prime p.* The 3-division polynomial 3x⁴ + 4ax³ + 6bx² − b² (with a = 1 − 8p², b = 16p⁴) has
  rational roots only among x = ±2^i p^j / 3^k (i, j ≤ 8, k ≤ 1). For all 324 candidates the resulting polynomial in p
  has no prime root (`anatomy/c110/tors3.gp`, `anatomy/c110/tors3.out`).
- By Mazur, a cyclic group containing ℤ/4 is ℤ/4, ℤ/8 or ℤ/12, which gives the claim. ∎


## 5. Lattice structure

For a split (P, Q) let G be the Gram matrix [[diag P, J], [Jᵀ, diag Q]] (J all ones): the lattice generated by vectors
e_p, e_q with e_p² = p, e_q² = q, e_p·e_q = 1 and e_p·e_{p′} = e_q·e_{q′} = 0. Throughout §§5.1–5.3 the entries may be
pairwise-coprime integers > 1 rather than primes, with P and Q non-empty; the frame A = N, B = M at D = 0 holds in that
generality (gcd(A, M) = gcd(B, N) = 1).

**5.1 Determinant and discriminant group (REFEREED; COMPUTED checks).** det G = MN − AB = D. Solving Gx = e_q gives

    (G⁻¹)_{pq} = −(M/p)(N/q)/D,   so the (p, q) cofactor is −(M/p)(N/q).

Since the entries are pairwise coprime, gcd over p of M/p is 1 (it is 1 if |P| = 1), and likewise for Q, so the
(n − 1)-minors of G have gcd 1 and **ℤⁿ/Gℤⁿ ≅ ℤ/|D| is cyclic** whenever D ≠ 0 (no primality and no condition on
gcd(D, MN) needed). With α = G⁻¹1_P and β = G⁻¹1_Q: αᵀGα = 1_Pᵀ G⁻¹ 1_P = AN/D, βᵀGβ = 1_Qᵀ G⁻¹ 1_Q = BM/D,
αᵀGβ = 1_Pᵀ G⁻¹ 1_Q = −AB/D. **COMPUTED** (`lattice.gp`): det, cofactors, Smith form and pairings on 400 random prime
configurations and on the 101 prime solutions at ratios r < 1 of `ratio-1-2/solutions.csv` (there det = MN(1 − r) > 0).

**5.2 Closing is a marked gluing (REFEREED).** Adding x to P and y to Q, the Schur complement of G in the enlarged Gram
matrix G⁺ is

    Σ = (1/D)·[[Dx − BM, MN], [MN, Dy − AN]],      det G⁺ = D·det Σ = ((Dx − BM)(Dy − AN) − T²)/D,

which is (1.1) again. If D > 0 and the enlarged set is pairwise coprime with entries > 1 (so that the frame applies to
it), then det G⁺ = 0 iff x, y are the forced closers (1.2), and then Σ = (1/D)(N, M)ᵀ(N, M). *Interpretation:* a
solution lattice is the parent lattice L (discriminant group ℤ/D, §5.1) glued to a rank-one lattice along a class that
is *marked* — it must be the class of the incidence vector of the added element, which fixes the gluing and turns its
existence into D | N² + MB. The rank-one part is primitive: ℤ^{n+2}/(ℤⁿ + ℤk) ≅ ℤ²/ℤ(−M, N) ≅ ℤ since gcd(M, N) = 1
(k the kernel vector of 5.3 for the enlarged split), and the marked class is that of β = G⁻¹1_Q modulo L. An abstract
gluing (some anti-isometry of discriminant forms) is a weaker condition; the cost of #307 sits in the marking.

**5.3 Seed theorem (REFEREED).** At a solution, G is positive semidefinite of corank one with primitive kernel vector
k = (−M/p, N/q); the lattice L = ℤⁿ/ℤk is odd, unimodular and positive definite. If the last step closes a parent Λ
with D = 1 (Λ positive definite unimodular), then L ≅ Λ ⊕ ℤ: Λ embeds in L because k has no zero entry, and a
unimodular sublattice splits off. Likewise a step that adds r elements (r = 1 or 2 in §1) and keeps D = 1 splits off a
unimodular positive definite lattice of rank r, which is ℤ^r; so towers of determinant 1 keep the lattice type of
their seed.

*Proof.* Write vᵀGv = Σ_P p v_p² + Σ_Q q v_q² + 2XY with X = Σ_P v_p, Y = Σ_Q v_q. By Cauchy–Schwarz on each side,
Σ_P p v_p² ≥ X²/σ_P and Σ_Q q v_q² ≥ Y²/σ_Q (σ_P = A/M, σ_Q = B/N), so vᵀGv ≥ X²/σ_P + Y²/σ_Q + 2XY, a binary form
that is positive semidefinite iff σ_Pσ_Q ≤ 1, i.e. D ≥ 0, and positive definite iff D > 0 (in which case vᵀGv = 0
forces X = Y = 0 and then v = 0). So G is positive definite iff D > 0. At D = 0, Gk = 0 is the frame (A = N, B = M),
and every proper principal submatrix is the Gram matrix of a smaller split with σ_{P′}σ_{Q′} < 1 (or a positive
diagonal matrix if one side is empty), hence positive definite: the corank is exactly one. k is primitive, as
gcd(M/p, N/q) = 1 for any p, q. Unimodularity: conjugating by a unimodular U with Ue_n = k turns G into the block
matrix diag(G_L, 0), with G_L the Gram matrix of L = ℤⁿ/ℤk, whose adjugate is det(G_L)·e_n e_nᵀ; hence
adj(G) = det(L)·kkᵀ. The cofactor formula of 5.1 is a polynomial identity in the entries, so it holds at D = 0, where
the (p, q) cofactor is −(M/p)(N/q) = k_p k_q; so det L = 1. Odd: two pairwise-coprime entries are not both even, so
some e_i has odd norm. In a step that keeps D = 1, the old unimodular lattice is a unimodular sublattice of the
enlarged one and splits off; its complement is unimodular positive definite of rank r ≤ 2, hence ℤ^r. ∎

**5.4 Characteristic vectors and standardness (REFEREED; CITED).** A vector c with (Gc)_i ≡ G_ii (mod 2) for all i is
characteristic, of norm cᵀGc. In ℤⁿ every characteristic vector has all coordinates odd, so norm ≥ n; hence a
characteristic vector of norm < n proves L ≇ ℤⁿ. By Elkies (CITED: N. D. Elkies, *A characterization of the ℤⁿ
lattice*, Math. Res. Lett. 2 (1995) 321–326, arXiv:math/9906019; statement read, proof not re-read), a unimodular L
of rank n is ℤⁿ iff its least characteristic norm is n, and otherwise that norm is ≤ n − 8. The norm of a
characteristic vector of a unimodular lattice is ≡ its rank (mod 8) (CITED: this is usually attributed to van der Blij,
*An invariant of quadratic forms mod 8*, Indag. Math. 21 (1959) 291–293, not read; the statement was read in Elkies'
paper, which credits it to J.-P. Serre, *A Course in Arithmetic*, Ch. V, Thm 2). The three residue laws of a 61-prime
solution with 2 ∈ S, T′ ≡ 5 (mod 8), #{p ≡ 3, 5 mod 8} odd and #{p ≡ 1 mod 4} ≡ 2 (mod 4), carry no information beyond
the gate: with n₁, n₃ the numbers of odd primes ≡ 1, 3 (mod 4), T′ ≡ T_odd(1 + 2(n₁ − n₃)) (mod 8) and T′ ≡ 5 force n₃
even and T_odd ≡ 5 (mod 8), and the product of the Legendre conditions over the 60 odd primes is
(−1)^{c₃ + c₅}(−1)^{n₃(n₃ − 1)/2} = 1 by reciprocity (c_r = #{p ≡ r mod 8}); this is C82 items 2 and 7. **(REFEREED)**
A derivation of the same laws through characteristic vectors of the solution lattice and the mod-8 lemma is possible
in principle; it is not carried out here.

*The 973-term coprime solution is not standard (REFEREED; structure COMPUTED).* Its certificate (C1) is a chain whose
last parent Λ has D = 1, Q = {2, 3, 7, 41} and 54 + 913 elements on P, rank 971; every element of P is odd since P ∪ Q
is pairwise coprime and 2 ∈ Q. (D = 1 and pairwise coprimality are C1's; `charvec973.py` checks the structure of the
certificate only.) Then c = e₃ + e₇ + e₄₁ is characteristic for Λ ((Gc)_p = 3 for p ∈ P, (Gc)_q = q·[q ∈ c] for
q ∈ Q) of norm 51 < 971, so Λ ≇ ℤ⁹⁷¹, and by 5.3 the solution lattice L ≅ Λ ⊕ ℤ has a characteristic vector of norm
52 < 972. So no integral frame exists in ℤ⁹⁷², i.e. no vectors u_p, v_q ∈ ℤ⁹⁷² with u_p·u_p = p, v_q·v_q = q,
u_p·v_q = 1, u_p·u_{p′} = 0 and v_q·v_{q′} = 0: such vectors define a map ℤ⁹⁷³ → ℤ⁹⁷² preserving the Gram form; the
radical ℤk maps to vectors of norm 0, i.e. to 0, so the map factors through L, and L, positive definite and unimodular
of full rank 972, maps isometrically onto a sublattice of index² = det L/det ℤ⁹⁷² = 1, so L ≅ ℤ⁹⁷², a contradiction
(`charvec973.py`, reading the public certificate).

**5.5 Rigidity of the presentation (COMPUTER-ASSISTED through rank 58; failure of the bound at 59 COMPUTED).** Let a
lattice have a basis e_i with pairwise-coprime squared lengths d_i > 1, inner products 1 across a bipartition with
**both sides non-empty** and 0 within each side, and rank n ≤ 58. Then the lattice is positive definite; every
presentation of this kind is the given one up to order, exchange of sides, simultaneous negation and (if some d_i = 2)
the reflection in that vector; the isometry group is {±1} or {±1} × ⟨reflection⟩, and it acts on ℤ/D by ±1. (Both
sides non-empty is needed: lengths 3 and 5 on one side admit e₂ ↦ −e₂, which acts on ℤ/15 as multiplication by 4.)

*Proof.* *Comparison with the first primes.* Pairwise-coprime d_i > 1 have distinct least prime factors, so the i-th
smallest d_i is at least the i-th prime p_i, and s := Σ1/d_i ≤ s_n := Σ_{i≤n} 1/p_i < 2 for n ≤ 58 (s₅₈ = 1.99874).
As in 5.3, v² ≥ X²/σ_P + Y²/σ_Q + 2XY with σ_Pσ_Q ≤ (s/2)² < 1, so the lattice is positive definite.

*Vector lemma.* Let v ≠ 0, b = d_m the largest length in the support of v, k = |v_m| and l = Σ_{i≠m}|v_i|. If v² ≤ b,
then v = ±e_m, or v² = b and v = ±(e_m − e_i) with d_i = 2 on the opposite side. Write v² = Σ d_i v_i² + 2XY with X, Y
the side sums. (i) Cauchy–Schwarz on each side and √(σ_Pσ_Q) ≤ s/2 give v² ≥ (1 − s/2)Σ d_i v_i² ≥ (1 − s/2)k²b,
so v² ≤ b forces k² ≤ 2/(2 − s). (ii) Σ_{i≠m} d_i v_i² ≥ W(l), the least value of Σ_{i<m} d_i a_i² over nonnegative
integers a_i with Σ a_i = l (the sum of the l smallest marginal costs d_i(2a + 1)). (iii) 2XY is an integer and
2|X||Y| ≤ (|X| + |Y|)²/2 ≤ (l + k)²/2, so 2XY ≥ −⌊(l + k)²/2⌋. Hence
v² − b ≥ W(l) + (k² − 1)b − ⌊(l + k)²/2⌋ =: excess. The excess only grows when the lengths are replaced by the first
primes (k² − 1 ≥ 0; W and b decrease), so it suffices to take d_i = p_i, b = p_m, for each m ≤ 58. (iv) Cut-off:
W(l) ≥ l²/t with t = Σ_{i<m} 1/p_i (Cauchy–Schwarz), and (k² − 1)b ≥ k²/2 − 1/2, so
excess ≥ l²(2 − t)/(2t) − kl − 1/2 > 0 once l > 3kt/(2 − t). `rigidity58.py` checks excess > 0 for every m = 2, …, 58,
every k ≤ ⌊√(2/(2 − s_m))⌋ and every l ≤ 3kt/(2 − t), except the single equality case l = k = 1 with W(1) = 2 and
|X| = |Y| = 1 on opposite sides, which is v = ±(e_m − e_i) with d_i = 2; l = 0 gives v = ±e_m.

*Reconstruction.* Let L_c be the span of the vectors of norm ≤ c. By the lemma, L_c = span{e_i : d_i ≤ c}, so the
lengths are the values of c at which rank L_c jumps, an invariant of the lattice. For a second presentation f of the
same kind (also of rank ≤ 58, so the lemma applies to it as well) the lengths agree, and each f_j is a vector of norm
d_j outside span{e_i : d_i < d_j}, hence f_j = ±e_j or ±(e_j − e₂) with d₂ = 2 on the side opposite e_j. *Signs.* The
products f_i·f_j = 1 across the sides force one common sign (the complete bipartite graph on two non-empty sides is
connected), and the bipartition is the same up to exchange. If f_j = ±(e_j − e₂) for some j opposite e₂ and
f_{j′} = ±e_{j′} for another j′ on that side, then f_j·f_{j′} = ∓e₂·e_{j′} ≠ 0 within a side, which is impossible;
so either no f_j or every f_j opposite e₂ involves e₂, and the latter is the reflection s(x) = x − (x·e₂)e₂ (up to −1).
*Discriminant action.* For x ∈ L^#, s(x) − x = −(x·e₂)e₂ ∈ L, so the reflection acts trivially on L^#/L ≅ ℤ/D (§5.1),
and −1 acts as −1. ∎

At rank 59 the vector bound fails: with the first 58 primes and 1061, P = {2, 3, 7, 41}, an explicit vector with side
sums 216 and 217 and coefficient 1 at 1061 has norm 1059 < 1061 (`rigidity58.py`). Whether rigidity itself fails at
rank 59 is not decided here.

**5.6 Determinant collisions (REFEREED; witness COMPUTED).** Two different configurations can share a gap. For a core
with gap d, c = MB, and primes a, b, put u = ad − c, v = bd − c, x = b + kv, y = a + ku. Adding both a and x, or both
b and y, to the P side,

    D(P ∪ {a, x}) = D(P ∪ {b, y}) = abd − c(a + b) + kuv,

and with k = h(2 + hd), (1 + hd)²uv = dD + c² (`identities.py` §5.6). *Witness* (`collision59.gp`): a 57-prime core
(31 primes on P, 26 on Q), a = 313, b = 277, h = 19,992 gives two 59-prime configurations with the same 332-digit gap;
x (223 digits) and y (224 digits) are proved prime by PARI/GP's isprime. Neither configuration closes (the forced
closers are not integral). The two lattices are not isometric: removing the last generator leaves the prefixes with
gaps u ≠ v (u = D(P ∪ {a}), v = D(P ∪ {b})). A vector with coefficient κ ≠ 0 on the last generator has norm at least
κ²·det L/det(prefix) = κ²D/u (resp. κ²D/v), its squared distance from the prefix, and D/max(u, v) > 317; every basis
vector of either prefix has norm ≤ 317 (the largest prime of the core and of {a, b} is 317). So in both lattices the
span of the vectors of norm ≤ 317 is exactly the rank-58 prefix, of determinant u resp. v, and u ≠ v. A collision costs
the product of the two live gaps: D = D₀ + kuv.

## 6. Small-side floors

**6.1 |Q| = 2 (REFEREED; the crossing COMPUTED).** *If (P, Q) is a solution with 2 ∈ P and |Q| = 2, then
|P ∪ Q| ≥ 114,916,200.*

*Proof.* Let Q = {q, z}, q < z; q is odd, so q ≥ 3 (this is the only use of 2 ∈ P). M = B = N′ = q + z, so z > M/2;
|P| ≥ 58 (C3, **LEAN**) gives M > 10¹⁰⁰ and z > 10⁴⁰. Then t := Σ_Q 1/x ≤ 1/3 + ε with ε = 10⁻⁴⁰, and Σ_P 1/p = 1/t.
The k + 1 distinct primes of P ∪ {q} (k = |P|) have reciprocal sum 1/t + t − 1/z. As t ↦ t + 1/t is decreasing on
(0, 1), 1/t + t ≥ (1/3 + ε) + 3/(1 + 3ε) ≥ (1/3 + ε) + 3 − 9ε = 10/3 − 8ε, so

    H(k + 1) ≥ 1/t + t − 1/z ≥ 10/3 − 9ε > 10/3 − 10⁻³⁹,      H(n) := Σ_{i≤n} 1/p_i.

**COMPUTED** (`toolkit/q2_floor.gp`, exact integer enclosure with scale 10³⁰): with P₀ = 2,358,926,351 (prime) and
n = π(P₀ − 1) = 114,916,198, H(n) < 10/3 − 3.83·10⁻¹⁰ and H(n + 1) > 10/3 + 4.02·10⁻¹¹. So k + 1 ≥ n + 1 and
|P ∪ Q| = k + 2 ≥ 114,916,200. ∎ (The bound on H(n + 1) shows the crossing is sharp; the floor uses only H(n).)

**6.2 |Q| = 4 (COMPUTER-ASSISTED; REFEREED).** *Let (P, Q) be a solution with 2 ∈ P, |Q| = 4, k = |P|. Then
(i) k ≠ 140; (ii) if k ≥ 140 then max Q > 10³⁶⁰; (iii) k ≤ 207 forces Q ⊃ {3, 5, 7}, k ≤ 408 forces Q ⊃ {3, 5}, and
k ≤ 13,747 forces 3 ∈ Q; (iv) k ≥ 138, so |P ∪ Q| ≥ 142.*

*Conditional corollary (CONDITIONAL).* If the earlier computer-assisted floor k ≥ 140 for this case (|P ∪ Q| ≥ 144)
holds — it has had one referee pass, and its programs are not in this repository, so it is not certified here — then
k ≥ 141, |P ∪ Q| ≥ 145 and max Q > 10³⁶⁰. The floor 145 holds only under this condition.

*Reduction (REFEREED).* With W = Q ∖ {z}, f = ∏W, g = f′: N = fz, M = gz + f, fM − gM′ = f², gcd(M, fg) = 1, and every
prime p | M satisfies gM ≡ −f²p (mod p²) (since M′ ≡ M/p mod p); so a known factor F | M fixes M mod F².

*Size of z.* For k ≥ 140, N = A ≥ M/2 > 10¹⁶⁰ gives z > 10⁴⁰, the slack 1/z ≤ 10⁻⁴⁰ used by the scripts. For k < 140,
C3 (|P ∪ Q| ≥ 60, **LEAN**) gives k ≥ 56; Σ_Q 1/q ≤ 1/3 + 1/5 + 1/7 + 1/11 < 1, so Σ_P 1/p > 1 and N = A > M > 10⁸⁰,
and z = max Q ≥ N^{1/4} > 10²⁰. Every mass threshold used below (138, 196, 208, 227, 389, 409, 482, 13,748) is the
same at slack 10⁻²⁰ as at 10⁻⁴⁰ (`q4_certificate.py`, `q4_no3.gp`).

*The forced triple.* For k ≤ 195, mass alone forces W = {3, 5, 7}: every other W has reciprocal sum at most that of
(3, 5, 11), whose threshold is 196. For 196 ≤ k ≤ 207 a different argument is needed: W = (3, 5, 11) has g = 103, so
103 ∤ M, and with 103 removed its threshold is 208; every other W ≠ {3, 5, 7} has reciprocal sum at most that of
(3, 5, 13), whose threshold (nothing removed) is 227. So k ≤ 207 forces W = {3, 5, 7}, f = 105, g = 71,
M = 71z + 105, and the condition is 105M − 71M′ = 11025. With this W the threshold is 138, which is (iv).

*Search (COMPUTED; `small-side/`; two implementations for each band of the k = 140 exclusion, one for the height tree
and the shape thresholds).*
- *Low band M ≤ 10⁴¹⁰, k = 140:* at most three of the first 98 eligible primes (primes other than 3, 5, 7, 71) can be
  missing; 1 + 47 + 478 + 548 = 1,074 omission sets survive the mass test, and for each the least M allowed by the
  congruence mod F² exceeds 10⁴¹⁰ (least: 425 digits; `q4_crosscheck.py`). A prefix-tree implementation
  (`q4_certificate.py`) makes 785 CRT tests with 0 unresolved branches.
- *High band M > 10⁴¹⁰:* no 139 increasing eligible primes have reciprocal sum in (105/71 − 2⁻¹⁰⁴, 105/71)
  (`high144.c`: 12,089,080,891 leaves, 0 reports; `verify144.c`, an independent traversal with different rounding:
  two near prefixes flagged, both with deficit > 2⁻¹⁰⁴ by exact rational arithmetic, and a planted near-miss
  recovered). In this section let e_i be the i-th eligible prime, B_m = e₁⋯e_m (the scripts' B[m]; unrelated to the B
  of §1 and the B_w of §2.5) and H*_m = Σ_{i≤m} 1/e_i, and let p₁ < … < p₁₄₀ be the primes of P, so p_i ≥ e_i. Here
  Σ_P = 105/71 − 11025/(71M) with M > 10⁴¹⁰. (a) p₁₃₈ < 3000: otherwise Σ_P ≤ H*₁₃₇ + 3/3000 < 105/71 − 10⁻⁴⁰ (the
  margin in 105/71 − H*₁₃₇ > 3/3000 is only 2.3·10⁻⁵, but the inequality holds exactly). (b) The first 139 primes of P
  have reciprocal sum below 105/71, hence by the search at most 105/71 − 2⁻¹⁰⁴, so 1/p₁₄₀ ≥ 2⁻¹⁰⁴ − 11025/(71M) >
  2⁻¹⁰⁵ and p₁₃₉ < p₁₄₀ < 2¹⁰⁵. (c) With x_i = p_i/e_i ≥ 1, Σ_{i≤140}(1/e_i − 1/p_i) = H*₁₄₀ − Σ_P < β :=
  H*₁₄₀ − 105/71 + 10⁻⁴⁰ = 0.0026195…, and for i ≤ 138, 1/e_i − 1/p_i = (x_i − 1)/p_i ≥ (x_i − 1)/3000; so
  Σ_{i≤138}(x_i − 1) < 3000β < 7.9 and ∏_{i≤138} x_i ≤ e^{7.9} < 3⁹. (A second route: log(p/e_i) ≤ λ(1/e_i − 1/p) for
  eligible e_i < p < 3000, i ≤ 138, with λ = 1464.55, gives ∏ x_i ≤ e^{λβ} < 47.) Hence
  M = ∏p_i ≤ B₁₃₈·3⁹·2²¹⁰ < 10⁴¹⁰ (403 digits), a contradiction. The ingredients are asserted in `q4_certificate.py`.
- *Height:* if z ≤ 10³⁶⁰ then M ≤ 71·10³⁶⁰ + 105 < B₁₄₈ and k ≤ 147; the prefix tree over all such products
  (15,189,602 nodes, 4,497,146 CRT tests) has 0 unresolved leaves, which covers 140 ≤ k ≤ 147. For 148 ≤ k ≤ 195,
  M ≥ B₁₄₈ gives z > 10³⁶⁰; for k ≥ 196, z > 10³⁶⁰ follows from size alone (M < 4·1000³·z for k < 400 since then
  q₃ < 1000, and M < 4z³ for k ≥ 400).
- *Shapes:* mass thresholds with the prime factors of g removed (`q4_certificate.py`, `q4_no3.gp`): (3, 5, 11) needs
  k ≥ 208; (3, 7, 11) needs k ≥ 409, and every other W ⊅ {3, 5} containing 3 has reciprocal sum at most that of
  (3, 7, 13), whose threshold (nothing removed) is 482; a Q without 3 needs k ≥ 13,748 (the largest sum is at
  {5, 7, 11}); the threshold 227 of (3, 5, 13) is printed and asserted.

Parity: with the forced triple, z ≡ 7 (mod 8) for k even and z ≡ 3 (mod 8) for k odd (C82 items 4 and 5, **LEAN**).

**6.3 The minimal supports at 59 (COMPUTED).** There are exactly 49,961 sets of 59 primes with reciprocal sum ≥ 2
(the first 58 primes sum to 1.99874, so the largest prime is ≤ 787); by the number of primes missing from the first
59 they split 1, 701, 11,902, 27,071, 9,915, 371 (0 to 5 missing). 12,493 pass the mod-8 gate, none passes the
Legendre gate and none passes the square gate (`toolkit/minimal59.py`, seconds). All three gates are necessary
conditions at a solution (mod 8: T′ = M² + N² ≡ 5 for even T and ≡ 2 for odd T; Legendre: §3.5; square: §2.1), so
this gives, without looking at any of the 2⁵⁸ splits, another proof that no solution has 59 primes; Bonfioli's
|P ∪ Q| ≥ 60 (C3, **LEAN**) already contains it. For |S| ≥ 60 the corresponding sets are infinite, so no finite list of
this kind exists.

## 7. Exact laws for the null models

These are the exact statements against which uniformity measurements are compared. Large-sample measurements made on
working data (certificate onset for real parents against random twins, witness ancestry, derivative returns, sieve
calibration) are not reported here: their data are not part of this repository.

- *Determinant line (§2.5).* One integral closing class in every |d| consecutive points, i.e. one among the φ(|d|)
  points with gcd(n, d) = 1 (COMPUTED, 174 windows).
- *Deletion walk (REFEREED; COMPUTED).* Fix a prime ℓ ≥ 5 (at ℓ = 3 no s₀ satisfies the hypothesis), χ the quadratic
  character of 𝔽_ℓ with χ(0) = 0, s₀ ∈ 𝔽_ℓ with χ(s₀² − 4) = 1 (at a solution s₀ = T′/T and
  s₀² − 4 = ((AN − BM)/T)²), and let s_k = s_{k−1} − x_k with x_k independent and uniform on 𝔽_ℓ^× (deleting primes
  with equidistributed reciprocals). Then

      E[χ(s_k² − 4)] = −1/ℓ + (−1/(ℓ − 1))^k (1 + 1/ℓ).

  *Proof:* the step operator is (J − I)/(ℓ − 1) (J the all-ones operator), which fixes constants and acts on functions
  of mean zero as −1/(ℓ − 1); the mean of χ(s² − 4) over 𝔽_ℓ is −1/ℓ, since Σ_s χ(s² − 4) = −1 for the quadratic
  polynomial s² − 4 of nonzero discriminant. ∎ At k = 1 the value is −2/(ℓ − 1), a deficit against the random value
  −1/ℓ. Exact agreement for ℓ = 5, 7, 11, 13, every admissible s₀, k ≤ 6 (`exact_checks.py` [7]).
- *Forced returns (REFEREED; COMPUTED).* For odd squarefree N, 2 | N′ ⇔ ω(N) even (each N/q is odd); checked on all
  40,526 odd squarefree 3 ≤ N < 10⁵. For N = q₁q₂q₃ with distinct primes q_i > 3 and q_i ≡ ε_i = ±1 (mod 3),
  N′ = q₂q₃ + q₁q₃ + q₁q₂ ≡ ε₁ε₂ε₃(ε₁ + ε₂ + ε₃) (mod 3), and a sum of three values ±1 vanishes mod 3 iff they are
  equal; so 3 | N′ ⇔ q₁ ≡ q₂ ≡ q₃ (mod 3), a rate 1/4 under equidistribution; among the 13,244 triples of primes in
  [5, 200), 3,101 (0.234) return.
- *Local gain cap (from 3.1).* For a fixed modulus d, no choice of residues for three same-side primes raises the
  closing probability modulo d by more than G(d) = max_{S,T} N_d(S,T)·d/φ(d)², which is ≈ 1 + O(ℓ^{−1/2}) at a prime
  ℓ, ≈ e at ℓ^e with ℓ ≡ 1 (mod 3) and bounded at ℓ ≡ 2 (mod 3) (`reviews/anatomy-three-prime/`). In the application d
  is the child's gap, which depends on the triple, so this caps local mechanisms only.

## 8. Open problems

- **Exact-slice anti-concentration (AC).** Over dyadic ensembles of live parents and landings (X ≤ mn < 2X,
  H ≤ d < 2H), is the probability that a landing at gap d has integral closers at most H^{−1+o(1)}, uniformly for
  X^η ≤ H ≤ 2X? A pointwise version (per parent and gap) cannot hold: when D ≠ 0 and T² + Dd ≠ 0 a parent has at most
  2τ(|T² + Dd|) = d^{o(1)} landings at d (§1.1), so its hit proportion is 0 or ≥ d^{−o(1)}; a hit with a prime gap
  exists (P = {3, 11}, Q = {5}, p = 331, q = 1559: d = 77,845,597, closers 1 and 2 — the 1-allowed sibling;
  `exact_checks.py` [8]). Known (PROVED (sketch), unrefereed): per parent, the integral hits over all child gaps number
  at most (T/D)·T^{o(1)}; in a balanced box R ≤ m, n ≤ 2R with H ≍ R², the hit probability is at most H^{−1/2+o(1)}.
  *Consequence of AC (PROVED (sketch)):* the number of prime solutions with ∏(P ∪ Q) ≤ Z would be Z^{o(1)} — a density
  statement, not non-existence.
- **b = n′ on the determinant progression.** With b free there is exactly one integral class in every |d| consecutive
  points of mn − ab = d, i.e. one among the φ(|d|) points with gcd(n, d) = 1 (§2.5). Prove that imposing b = n′ cannot
  select the unique integral class preferentially, uniformly as the P side grows (for a fixed P side only finitely many
  gaps close with bounded weight, §2.5).
- **A growing identity-driven family.** Fixed-size families cannot solve #307 (Bonfioli; C4 for the coprime analogue).
  Is there a family with growing support in which A_k = N_k and B_k = M_k hold identically (as at D = 1 for chains,
  §5.3) and some member is all-prime?

## 9. Limits, sources and credit

- **Not about solutions.** Every statement is a reformulation, a barrier to one class of arguments, or a floor.
- **Prior art.** The frame and Q-determines-P (C2) are Bonfioli's [Bo] (and Bado's [Ba1], Thm 4.1). The square gate
  (§2.1) is Bado's union criterion A(U)² − 4M(U)² = □ with A(U) = M(P)² + M(Q)², with the uniqueness of the splitting
  ([Ba1], Thm 8.1–8.5, read); his deviation parameter ([Ba1], Thm 8.6) was not compared with the shift j of (2.1).
  Equation (2.3) with (m, a, d) = (δ, δ − 1, δ²) is the defect identity d·e − (d − 1)·e′ = d² of [Ba2]. The Legendre
  condition of §3.5 is Bonfioli's (C56). Grau and Sánchez Galán (arXiv:2612.08266, Corollary S1; not checked) give a
  count for primary-pseudoperfect-type equations related to (2.3). Elkies, van der Blij and Serre: §5.4.
  Rosser–Schoenfeld: §2.4.
- **Not done.** No literature search was made for this note; no novelty is claimed. The referee reports
  (`reviews/anatomy-M1/` to `reviews/anatomy-M6/`, `reviews/anatomy-three-prime/`) were written against the earlier
  draft; their requested repairs are applied here. The earlier floor behind the corollary of §6.2 is not in this
  repository.
- **References.**
  - [Bo] V. Bonfioli, *On the equation n″ = n and Erdős Problem #307*, paper and Lean development,
    github.com/ElVec1o/erdos307 (version 1.76.2, 18 October 2026, commit 36c3b79; Zenodo concept DOI
    10.5281/zenodo.20684626).
  - [Ba1] I. O. Bado, *Structural Constraints for an Erdős Unit-Fraction Problem over Primes*, preprint, Aix-Marseille,
    2026, ResearchGate, DOI 10.13140/RG.2.2.32245.54245 (read; 15 pp., dated 16 August 2026).
  - [Ba2] I. O. Bado, *Primary-Pseudoperfect Sectors in Two-Cycles of the Arithmetic Derivative*, preprint, 2026 (read;
    7 pp., dated September 2026).
  - J. B. Rosser and L. Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois J. Math. 6
    (1962) 64–94, Theorem 5 (the bound for Σ_{p≤x} 1/p, valid for x ≥ 286; read as quoted by C. Axler,
    arXiv:2203.05917; the original not read).
  - N. D. Elkies, *A characterization of the ℤⁿ lattice*, Math. Res. Lett. 2 (1995) 321–326, arXiv:math/9906019.
  - F. van der Blij, *An invariant of quadratic forms mod 8*, Indag. Math. 21 (1959) 291–293 (not read).
  - J.-P. Serre, *A Course in Arithmetic*, Graduate Texts in Mathematics 7, Springer, 1973, Ch. V (cited via Elkies).

## 10. Checks

Run from `anatomy/` (the repository layout, with `../ratio-1-2/` and `../toolkit/` beside it):

    python3 -I identities.py > identities.out            # sympy; seconds
    python3 -I exact_checks.py > exact_checks.out        # standard library; seconds
    gp -q ec.gp > ec.out                                 # PARI/GP; about a minute
    gp -q lattice.gp > lattice.out                       # reads ../ratio-1-2/solutions.csv, stops if it is missing; seconds
    python3 -I charvec973.py <unit-fraction-solutions>/erdos307-coprime/certificate.txt > charvec973.out
    python3 -I rigidity58.py > rigidity58.out            # seconds
    gp -q collision59.gp > collision59.out               # seconds (isprime on 223- and 224-digit numbers)
    cd small-side && python3 -I q4_certificate.py > q4_certificate.out    # about 30 s
    cd small-side && for j in 0 1 2 3; do ./high144 4 $j; done    # clang -O3 high144.c -o high144; 25 s per part
    cd small-side && for j in 0 1 2 3; do ./verify144 4 $j; done | python3 -I q4_crosscheck.py
    cd small-side && gp -q q4_no3.gp > q4_no3.out        # seconds
    gp -q ../toolkit/q2_floor.gp                         # about 20 s
    python3 -I ../toolkit/minimal59.py                   # seconds
    for f in arith307 closing gate filters minimal59; do python3 -I ../toolkit/$f.py --selftest; done   # seconds

## Appendix A. Proof of the bound in §3.1

This is the proof of the first referee pass (`reviews/anatomy-three-prime/REVIEW.md` §2), re-derived for ℓ ≥ 5 in both
later passes, with the constant corrected as in §3.1. N_d is multiplicative by CRT, so let d = ℓ^e.

*Reduction to a count over a.* For each unit a, b runs over the roots of X² − (S − a)X + T/a, and c = S − a − b; b and
c are then automatically units. Put y = 2b − (S − a). Then y² ≡ Δ(a) = W(a)/a with W(a) = a(a − S)² − 4T, which is
monic, with discriminant 16T(S³ − 27T).

*ℓ ≥ 5.* #{y : y² ≡ Δ mod ℓ^e} ≤ 2ℓ^{⌊min(v, e)/2⌋}, v = v_ℓ(W(a)), and it is 0 if v < e is odd. Let
n_j = #{a mod ℓ^e : v(W(a)) ≥ j} = ℓ^{e−j}R(j), R(j) = #{a mod ℓ^j : ℓ^j | W(a)}. Abel summation over the valuation
strata gives N ≤ 2[φ(ℓ^e) + Σ_{k=1}^{⌊e/2⌋} n_{2k}(ℓ^k − ℓ^{k−1})]. Multiple roots of W mod ℓ: W′ = (a − S)(3a − S), so a
multiple root is a = S or a = S/3; a = S is impossible since W(S) = −4T is a unit; at a = S/3 with S a unit,
W″ = −2S ≠ 0, so the root is exactly double; if ℓ | S then S/3 ≡ S. So W mod ℓ is squarefree or
(a − S/3)²(a − 4S/3). *Lifting lemma.* Hensel's lemma gives W = (a − β)g(a) over ℤ_ℓ, with g monic quadratic and
g ≡ (a − α₀)² mod ℓ; on a ≡ α₀, v(W(a)) = v(a − α₁) + v(a − α₂) with α₁, α₂ the roots of g in an extension of degree
≤ 2. If they are in ℤ_ℓ with δ = v(α₁ − α₂), the a with v(a − α₁) + v(a − α₂) ≥ j lie in one ℤ_ℓ-ball of radius
⌈j/2⌉ if j ≤ 2δ, and in two balls of radius j − δ if j > 2δ; if they are conjugate, v(a − α₁) = v(a − α₂) and the
set is one ball. Adding at most 1 for the simple root β gives R(2k) ≤ ℓ^k + 1 and R(2k + 1) ≤ 2ℓ^k + 1. Substituting,
each k contributes at most 2ℓ^e(1 − 1/ℓ)(1 + ℓ^{−k}), which gives N ≤ ℓ^e[(2 − 2/ℓ)(1 + ⌊e/2⌋) + 2/ℓ] ≤ (e + 2)ℓ^e.

*ℓ = 3.* If S is a unit mod 3, W′ ≡ −S(a − S) mod 3 and W(S) ≢ 0, so W is squarefree mod 3; Hensel gives R(j) ≤ 3
and N ≤ (10/3)·3^e. If S = 3σ, then W ≡ a³ − T ≡ (a − T)³ mod 3, a triple root, and
W(a₀ + 3x) = W(a₀) + 9x(a₀ − 3σ)(a₀ − σ) + 27x²(a₀ − 2σ) + 27x³. If σ ≢ T mod 3, the coefficient of x is 9 times a
unit, Hensel gives R(j) ≤ 3, and the same bound holds. If σ ≡ T mod 3, then W(σ + 3x) = 4(σ³ − T) + 27x²(x − σ); let
κ = v₃(σ³ − T). If κ ≤ 2, every a ≡ σ has v = κ, so N ≤ (8/3)·3^e. If κ ≥ 3, W = 27f(x) with f = x³ − σx² + K′ monic,
whose only possible multiple root mod 3 is x = 0, exactly double (f″(0)/2 = −σ); the lifting lemma applied to f, with
a valuation shift of 3, gives N ≤ ((4e + 14)/3)·3^e.

*ℓ = 2.* Solutions need S odd (a sum of three odd numbers). Put a = S + 2m (well defined mod 2^{e−1}); the b-equation
becomes (b + m)² ≡ f(m)/a with f(m) = 2m³ + Sm² − T. Mod 2, f ≡ (m + 1)², a double root; by the Newton polygon,
f = (2m + c₀)g(m) with g monic, g ≡ (m + 1)² and 2m + c₀ a unit on ℤ₂, so the ball argument gives R(j) ≤ 2·2^{⌊j/2⌋}.
The 2-adic square-root count is at most 4·2^{⌊v/2⌋}, and N ≤ (e + 2)·2^e.

Multiplying the local bounds, and using (e + 2) ≤ e + 5 for ℓ ≠ 3, gives the bound of §3.1. ∎
