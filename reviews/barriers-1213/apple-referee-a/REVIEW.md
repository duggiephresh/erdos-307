# Referee A: the draft "One infinite partition, every compatible profinite answer"

Reviews claim C130 of section N (the "one infinite partition" compactness-barrier draft; statements as drafted before this review).
This is an independent pass: the referee did not read the other referee's report on the same statement.
The fixes it asked for were applied in the CLAIMS rows and in `../../../barriers/NOTE-5.md`. The report is kept as written, apart from
paths, tool and file names, and a few phrases. Any scripts the referee used are not shipped.

---

Referee A · 13 Dec 2026 · independent, did not read other reports.

## VERDICT: ACCEPT WITH FIXES

The mathematics is correct. I found no counterexample to the interpolation lemma, the stage construction, the scheduling, the use of PNT in progressions, the necessity argument or the closing remark. The fixes are all to the wording of the statement. One of them (F1) is needed for the theorem to be true as written.

## Statement I certify

Let a,b>0 and let P_0, Q_0 be finite disjoint sets of primes with s_0<a and t_0<b. Then there are sets P_0 ⊊ P_1 ⊊ P_2 ⊊ … and Q_0 ⊊ Q_1 ⊊ …, with P_k ∩ Q_k = ∅, unions U and V, and data (M_k,N_k,A_k,B_k) (products and arithmetic derivatives, **indexed by stage k only**), such that:

1. s_k ↑ a, t_k ↑ b (strictly from below), and N_k/M_k → a.
2. For every k≥1: A_k ≡ N_k (mod p) for every p ∈ P_k except x_k = max P_k, and B_k ≡ M_k (mod q) for every q ∈ Q_k except y_k = max Q_k.
3. If ab=1: A_k<N_k and B_k<M_k for all k≥1, A_k/N_k → 1 and B_k/M_k → 1. For all large k the exceptions really fail: A_k ≢ N_k (mod x_k) and B_k ≢ M_k (mod y_k).
4. The cluster set of (M_k,N_k,A_k,B_k) in Ẑ^4 is exactly ∏_l S_l. Here S_l ⊂ Z_l^4 is:
   l ∈ U: v_l(m)=1, l∤n, m/l ≡ A ≡ n (mod l), B arbitrary.
   l ∈ V: the same with the two sides exchanged.
   l ∉ U∪V: m,n units, A,B arbitrary.
   U and V are produced by the construction. They are not prescribed. Both are infinite, and the complement of U∪V is infinite.
5. In particular (m,n,n,m) is a cluster point for every pair (m,n) with the valuation pattern above, m/l ≡ n (mod l) on U and n/l ≡ m (mod l) on V. For a fixed such (m,n) there are continuum many other cluster points (m,n,A,B).

## Checks, item by item

**Interpolation lemma.** Adjoining primes coprime to L with product u and reciprocal sum h (mod L) sends (C,F) to (Cu, u(F+Ch)). This is correct, because (Cu)' = F u + C u' and u' = u·Σ1/p. One prime ≡u and k ≡ h−u⁻¹ (mod L) primes ≡1 realise any unit u and any h (take k to be the least non-negative representative).

The local image at l^e: if l∤C, the image is (unit, anything). If l|C, write C=lc. Then F ≡ c (mod l), z = lcu fixes u mod l^{e−1}, and w ≡ uF ≡ z/l (mod l). So the image is exactly {l | z, (z/l) a unit mod l, w ≡ z/l (mod l)} for e≥2, and {z=0, w a unit} for e=1.

At l=2 the condition w ≡ z/2 (mod 2) is automatic (both are odd), and so is A ≡ N (mod 2) on U (N is odd). No 2-adic obstruction is hidden there. I confirmed the doc's toy example: for C=6, F=5 mod 9, product 3 forces u ∈ {2,5,8} and derivative ∈ {1,4,7}.

**Last-prime step.** The final derivative is Fx+C ≡ F+C (mod L) because x≡1. So subtracting the target product from the derivative target is exactly right, and it keeps compatibility, since M* ≡ 0 (mod l) on the present side.

Outside L the conditions are Fx ≡ Dy (mod p) for p|C and Gy ≡ Cx (mod q) for q|D. They are satisfied by y≡1 together with x ≡ D/F (mod p) and x ≡ G/C (mod q). F ≡ C/p (mod p) is a unit and D is a unit mod p because the sides are disjoint. So x's class is a unit class, the moduli are coprime, and CRT applies.

Primes l|L that are present are handled by the targets, which must satisfy A* ≡ N* (mod l). The added mass and interpolation primes do not divide L, so the p∤L clause covers them. The largest left prime is x because x is chosen last and huge.

**PNT in progressions.** The modulus is fixed within a stage. Primes in [X,(1+ε)X] and [Y,(1+ε)Y] in the required classes exist for large X with Y ≍ aCX/D, so Dy/(Cx) lands in any open interval around a. Dirichlet alone would not control the ratio, so the PNT is the right tool. It must be used with disjoint intervals so that x≠y, and the doc says this.

**ab=1 strictness.** F/C = s_before < a = 1/b < 1/t_before = D/G, so the window (F/C, D/G) contains a. A<N ⟺ F/C+1/x < Dy/(Cx). B<M ⟺ Dy/(Cx) < D/(G+D/y). Both hold with margins for large x,y.

Then 0 < N−A = N(1 − s·M/N) = o(N) = o(M), because N ≍ M. If A ≡ N (mod x) as well, then M | N−A, which is impossible once N−A < M. The same holds for y. Correct.

**Scheduling, sufficiency and necessity.** Freezing membership at the primes of L before the stage makes membership at those primes final when the request is processed. Every compatible residue quadruple mod n! is therefore met infinitely often, so the product is contained in the cluster set.

Necessity: each S_l is clopen in Z_l^4. The stage points lie in S_l for all k beyond the stage where l joined and stopped being the largest: v_l, the relation M/l ≡ A (mod l) automatically, and A ≡ N (mod l) from item 2. So cluster points lie in ∏ S_l. Both inclusions are correct.

**Closing remark (unordered products).** Correct. If the partial products P_n → P ≠ 0 l-adically, then p_n = P_n/P_{n−1} → 1, and D_n − D_{n−1} = (p_n−1)D_{n−1} + P_{n−1} → P ≠ 0. So the derivative diverges. This holds at every prime l, not only l=2, and for every enumeration. The net, "unordered" version follows a fortiori.

At l=2 a stronger and simpler statement holds. For any odd primes, the increment ≡ P_{n−1} ≡ 1 (mod 2), so the 2-adic derivative never converges along single-prime additions, whether or not the product converges.

## Gaps and fixes

* **F1 (needed for truth).** "A single strictly increasing chain" must mean the sequence of **stage endpoints**. If the chain includes the intermediate sets (after mass raising or interpolation, before x,y), item 2 fails there and the cluster set is strictly larger. For example, just before x is added, A ≡ N (mod p) is generally false.
  *Fix:* index the chain by stages, which the proof already does implicitly, and the remark "limits along finite blocks" acknowledges.
* **F2.** U and V are outputs of the construction. The statement reads as if they could be prescribed. Prescribing them is not proved.
  *Fix:* say "for the resulting U,V". If prescription is wanted, note that the mass and interpolation steps only use primes > current L, so membership is effectively decided early. A full prescription statement would need its own argument.
* **F3.** "Every allowed product pair m,n" is not defined.
  *Fix:* state the conditions v_l(m)=1, l∤n, m/l ≡ n (mod l) on U, and symmetrically on V.
* **F4 (notation).** In the lemma, "u = c'/l divided by c" uses c′ for the target product, which clashes with the derivative prime notation. Rename it (e.g. z) for readability.
* **F5.** "N/M tends to a" holds in the general (a,b) case only because the construction chooses it. Any positive limit ratio could be chosen instead. That is harmless, but worth saying so the reader does not look for a reason.
* **F6 (scope).** The "Quick kills" bullets and "What a transfer would cost" are heuristic. I did not referee them and do not certify them. "Count the trace of the square … modulo two" and "the boundary below exists at every positive mass pair" are not proved in the document.
* **F7 (small).** The local condition "v_l(M)=1" should be stated as a condition on the Z_l-component. It is clopen, which is what makes the necessity-by-continuity step work. Say so in one line.

No counterexample found. No step fails.

## What I computed

All runs used .venv python with nice -n 15, one process. Scripts are in the scratch folder, not in the repo.

* **T1, interpolation image over composite moduli with realistic data.** 84 cases: L ∈ {4,8,9,12,16,18,24,25,27,36,45,48,60,72} × 6 random squarefree left sets drawn from primes < 40 (C,F computed as true product and derivative). The full image {(Cu, u(F+Ch)) : u ∈ (Z/L)^×, h ∈ Z/L} **equals** the CRT product of the predicted local images in every case. This includes l=2 with e ∈ {2,3,4} and l=3 with e ∈ {2,3}, both present and absent.
* **T2, realisation by actual primes.** 120 cases (L ∈ {8,9,12,24,36,72}). Choose random u,h, adjoin one real prime ≡u and k real primes ≡1, and recompute the true product and derivative. They match (Cu, u(F+Ch)) mod L every time.
* **T3, full stage.** 120 independent stages, L ∈ {4,8,9,12,16,18,24,27,36,72}, random initial disjoint sets from primes ≤ 23 (so small support primes divide L), a random compatible target quadruple, and the ratio target 0.9. Each stage runs the extra large primes, the interpolation on both sides, and the CRT plus progression choice of x,y. Verified every time:
  * (M,N,A,B) ≡ target (mod L);
  * A ≡ N (mod p) for every left p except the maximum, and B ≡ M (mod q) for every right q except the maximum;
  * N/M ∈ [0.89, 0.91].
  All 120 passed. A 3-stage chain (L=4,12,36) was also launched. Each stage's last primes are larger than the products so far, so sizes grow doubly exponentially. It did not finish in about 6 minutes and I stopped it. It is not counted. The independent single stages above cover the same logic.
* **T4, closing remark.** For a list of primes p_n ≡ 1 (mod 2^n), the derivative increments are odd at every step, confirming non-convergence. This also illustrates the stronger l=2 statement above.

I did not test real-mass control numerically (s→a from below with frozen small primes). That part is elementary (divergence of Σ1/p over primes > L) and checked by hand above.
