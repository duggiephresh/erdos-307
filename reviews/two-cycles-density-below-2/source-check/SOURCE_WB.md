# SOURCE_WB: source check of the Weil-Bombieri citation in the proof of C80, Lemma Q §2.3(v)

Date: 2026-11-30. Web reading only. Line numbers refer to the first version of the proof; section numbers are those of the
published note (`../../../two-cycles/density-below-2/NOTE.md`), in which the two paper-side fixes below have been applied.

## Verdict: CONFIRMED WITH CAVEAT

The statement the proof needs is the Bombieri 1966 Theorem 5 bound for an additive character of a rational function on P^1.
Its constant fits. The non-degeneracy hypothesis holds. The completion step is correct.
The caveat: the primary text (Bombieri 1966) was NOT read. The statement below comes from one verbatim secondary quotation.
Two other sources were not reachable. Two paper-side points need small fixes (see "Caveats").

## What the proof needs

Type-1 prime l, so l || q*, and the sum is over F_l (x mod l, poles excluded):

    Kc_l(y) = sum_{x in F_l, x not a pole} e( ( c * Phi_t(beta + e' x) + y x ) / l ).

- Phi_t(m) = sum over eps in {0,1}^{K'} of (-1)^{|eps|} a' / (m + tau_eps). It has at most r <= 2^{K'} distinct finite poles. Each is simple.
- The linear term gives a simple pole at infinity when y is nonzero mod l.
- c is a unit mod l from CRT (q*/l inverse).
- There is no multiplicative character.
- Needed bound: |Kc_l| <= 2^{K+2} l^{1/2}, with K' <= K.
- Needed hypothesis: f is not of the form u^l - u + const over the algebraic closure.

## Statement from the source

Bombieri, "On exponential sums in finite fields", Amer. J. Math. 88 (1966) 71-105, Theorem 5.
This is the statement as quoted in Cohen-Doron-Goldgraber-Manket, arXiv:2511.08788, Theorem 2.5, section 2.2.

- C is a complete irreducible non-singular curve of genus g over F_q.
- f is in F_q(C) with f != u^p - u for all u in F_q-bar(C). P is the set of poles of f.
- Then S(f) = sum over C \ P of e(Tr f / p) equals w_1 + ... + w_D, with |w_i| = sqrt(q) and D <= 2g - 2 + |P| + deg f.
- If f has a single pole of degree prime to p, then D = 2g - 1 + deg f.
- Here deg f is the degree of the pole divisor (the sum of pole orders).

On P^1 (g = 0), with x in F_l and the poles counted including infinity:

    |S| <= (|P| + deg f - 2) sqrt(l)  =  (D + m - 2) sqrt(l)

Here D is the sum of pole orders and m is the number of poles.
This is the form used in Lemma C of C77 (`two-cycles/density-below-sqrt2/LEMMA_C.md`, [W]).
If infinity is NOT a pole, the point at infinity belongs to C \ P and adds a term of modulus 1. So the bound is (...) sqrt(l) + 1.

## Sources: what was read

| Source | Status |
|---|---|
| Bombieri 1966, Theorem 5 | NOT reached. No open full text found. The statement comes from the secondary quotation below. |
| arXiv:2511.08788, section 2.2, Theorem 2.5 | Read in part: the theorem statement and Corollary 2.6, from the PDF text. This is the only text read. Not a primary source. |
| Cochrane-Pinner 2006 (J. Number Theory) | NOT reached (paywalled). Only the abstract and a citing paper's description were seen. |
| Cochrane-Granville arXiv:2604.02614 | A different paper. Read only the part that cites the form (D-1) sqrt(p) for mixed sums, with D = deg f + number of zeros. It gives no statement for this setting. |
| Moreno-Moreno 1991 | NOT reached. A search snippet says they need R != h^p - h; the constants were not seen. |
| Perel'muter 1969 | NOT reached. |
| Iwaniec-Kowalski ch. 11 | NOT reached (book, not openly available). |
| Encyclopedia of Mathematics "Bombieri-Weil bound" | Fetch returned HTTP 502. Not read. |

So the confirmation rests on one secondary quotation of Theorem 5, plus agreement with the numerical data of C77's Lemma C, [W] (every y, b, l <= 211: maximum 3.354 sqrt(l), never above 4 sqrt(l)).

## Caveats

1. The quoted Corollary 2.6, |S| <= (2g - 1 + deg f) sqrt(q), is the single-pole case.
   For several poles it is NOT implied by Theorem 2.5, because D <= 2g - 2 + |P| + deg f.
   Do not cite that corollary for this use.
2. Theorem number: Referee B says "Theorem 6". C77's Lemma C and the secondary source say Theorem 5. Cite Theorem 5.
   This is unresolved until the primary is read.
3. The secondary source does not say whether |P| counts poles over F_q-bar. Here every pole is F_l-rational, so it does not matter.

## Checks

(a) Coverage. Yes. For a type-1 prime l || q*, the phase is a rational function with F_l coefficients: a'/(m+tau) over l, plus yx/l. The sum is over F_l with the canonical additive character e(z/l).
    No lift mod l^2 is used for type 1; the l^2 primes are handled elementarily in the proof, so no reduction from a lift is needed.
    The CRT factorisation Kc = prod Kc_l is not written out. It turns e(Phi/q*) into e(c_l Phi/l) with c_l a unit mod l, which is harmless.
    It requires a' to be a unit mod l, i.e. (h', q') = 1. The proof implies this, since q' is the reduced modulus, but does not state it.

(b) Constant. At most r <= 2^{K'} finite simple poles, plus one simple pole at infinity when y is nonzero.
    - y nonzero: m = r + 1 poles, D = r + 1, so (D + m - 2) = 2r <= 2^{K'+1} <= 2^{K+1}.
    - y zero: (2r - 2) sqrt(l) + 1.
    The proof's 2^{K+2} sqrt(l) is at least the source's, with a factor 2 of slack that also absorbs the +1 boundary term.
    The substitution m = beta + e'x is affine, so the pole counts and orders do not change.
    For small l the bound is weaker than the trivial one, but still true.

(c) Non-degeneracy. Proof section 2.3(v): for non-degenerate t, the pole at m = 0 has coefficient +-a' (only eps = 0 has tau_eps = 0 mod l). It is simple, with a nonzero coefficient.
    u^l - u has all pole orders divisible by l >= 2, so a function with a simple pole is not of that form. A constant c is also fine, since c = w^l - w is solvable over the algebraic closure.
    The case l = 2 is covered, since 1 is not divisible by 2.
    The condition "no nonempty subset sum of the s_i is 0 mod l" is equivalent to tau_eps != 0 for eps != 0. The s_i = t_i B_j are nonzero mod l because l does not divide B_j.
    OK. The degenerate t are handled separately in (vi) with the trivial bound l^{e_l/2}. This is consistent: for type 1, the trivial bound l = l^{1/2} * l^{1/2}.

(d) Incomplete interval. Yes, via completion mod q* in (iv).
    The bound (N''/(e' q*) + 1 + log q*) * max_y |Kc(y)| is the standard completion constant (1/q) sum_y min(N, q/2|y|) <= N/q + log q, slightly generous. The Fourier coefficient is exactly Kc(y).
    gcd(e', q*) = 1 holds, since e' divides the annihilated-block part.
    The coprimality indicator at primes of B* only removes the pole classes, which are the excluded poles of the complete sum. So Kc is a Bombieri sum over C \ P.
    OK.

## Uses in the first version of the proof

| Line | Use | Status |
|---|---|---|
| 23 | Listed as a cited input ("primary NOT re-read; see C77's Lemma C") | OK as a status note. This file reports the read. Still a secondary-source confirmation only. |
| 160 | Header of §2.3: "PROVED except the cited Weil-Bombieri bound" | OK. The caveat is the unread primary. |
| 218 | §2.3(v), type-1 prime: |Kc_l| <= 2^{K+2} l^{1/2}, poles <= 2^K + 1, orders <= 1, plus a linear term | OK. The stated pole count and the constant fit Theorem 5. The "<= 2^K + 1" should read 2^{K'} + 1, which is harmless since K' <= K. The sum bound for y zero needs +1, absorbed by the slack. |
| 220 | Product bound |Kc| <= (2^{K+2})^{omega(B*)} q*^{1/2} (uses the l-type-1 bound for each type-1 prime of B*) | OK. Depends on the same bound and on CRT with unit multipliers (implicit). |
| 251 | Label: "PROVED except the type-1 complete-sum bound (CITED, Weil-Bombieri)" | OK. Same caveat. |
| 277 | "Checks I did NOT do: ... the Weil-Bombieri primary source" | Unchanged: still not done against the primary. |
| 232-246 | §2.3(vi)-(vii): uses of the type-1 bound in degenerate-t handling and assembly | OK. Degenerate l costs at most the trivial bound l, which is consistent. |
