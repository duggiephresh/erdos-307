# Conjectures and supporting statements (#307-related)

Sanitised from the project's working conjecture file (2026-11-28). Only the #307-related sections are kept; the
graph-theory conjectures from the same file live with that work in unit-fraction-solutions (`wowii-189-notes/`).
The authoritative statuses are in `CLAIMS.md`; this file keeps the statements and evidence in more detail.

## 1. Lengths of all-odd Giuga sequences and Znám solutions (C37; LEAN)
**Theorem A.** If S is a finite set of odd positive integers with Σ_{x∈S} N/x = vN + 1, N = ∏S (an all-odd Giuga
sequence of value v), then |S| ≡ v + 1 (mod 8). In particular lengths 14 and 22 are impossible for v = 1.
**Theorem B.** If S is a finite set of odd positive integers with Σ 1/x + 1/∏x = 1 (an all-odd Znám solution), then
|S| ≡ 0 (mod 8): lengths 12 and 20 are impossible.
- Prior art: the prime-factor case is Hughes (PALOMAR-2026-11-26-000006, Prop. 14) and Mavrotheris (Zenodo
  10.5281/zenodo.22085830). Neither states it for non-prime terms (checked in both primary sources). Ours is the
  extension with Jacobi symbols in place of Legendre symbols.
- Previously known for sequences: |S| − v ≡ 1 (mod 4) (Borwein–Borwein–Borwein–Girgensohn 1996, who left m = 14
  open) and |S| ≡ 0 (mod 4), |S| ≥ 12 (Brenton–Hill 1988).
- Consequence: an odd Giuga sequence of value 1 has at least 18 terms; an odd Znám solution at least 16. The known
  examples have 26 and 24.
- Unread: Brenton–Vasiliu 2002, Brenton–Joo 1995 (in full for this question), Butske–Jaje–Mayernik 2000, Sun / Cao
  papers, Janák–Skula 1978.

**Conjecture A′ (weak evidence).** The shortest all-odd Giuga sequence of value 1 has 26 terms and the shortest
all-odd Znám solution has 24. Evidence: about ten wide beam runs found no closing at 18 or 16 terms, but each was
expected to find very few.

## 2. #307 over imaginary quadratic rings (C21, C24, C25)
Mass lemma: a solution over O_d needs Σ_P N(π)^(−1/2) · Σ_Q N(ρ)^(−1/2) ≥ 1, so at least m(d) primes:
d = −1: 5; −2: 4; −3: 5; −7: 4; −11: 4; −19: 5; −43: 7; −67: 8; −163: 10 (`reproduce/rings/mass_table.py`). This
explains the absence of small solutions for −43, −67, −163 in windows of at most 8 primes. It does not explain −19.

d = −19 (K3 diagnosis): no local, archimedean or phase obstruction; the corrected expectation is about one solution
orbit in all windows searched, and the deficit against d = −11 is the missing norm-3 primes. **Conjecture:** a
solution exists over O₋₁₉, probably with 9–12 primes. We no longer conjecture existence for every class-number-one
ring.

## 3. Results of the "dial" brief (2026-11-28)
**3a. Odd Giuga numbers and odd primary pseudoperfect numbers (C41): known (Hughes; Mavrotheris); our Lean proof.**
An odd Giuga number n has Σ_{p|n} 1/p − 1/n = v ∈ ℕ and ω(n) ≡ v + 1 (mod 8). An odd primary pseudoperfect number
has ω(n) ≡ 0 (mod 8). More generally, odd positive integers with Σ N/x + 1 = vN have |S| ≡ v − 1 (mod 8).

**3b. All-odd coprime #307 (C40): LEAN.** If P, Q are sets of odd pairwise-coprime integers with
(Σ_P 1/p)(Σ_Q 1/q) = 1 then |P| and |Q| are odd, the number a of elements ≡ 3 (mod 4) in P ∪ Q is ≡ 0, 1 (mod 4),
Σ_P x ≡ Σ_Q x ≡ M(P)M(Q) (mod 16), and |P| ≡ 2a_P + (−1)^a + 4b_Q, |Q| ≡ 2a_Q + (−1)^a + 4b_P (mod 8). No small
all-odd example can exist: the mass bound needs |P| + |Q| ≥ 1412.

**3c. Measure form of the short-range Bohr bound (Theorem M, C12): REFEREED.** For 𝒫 = primes in (Y, 2Y],
N = |𝒫|, S(h) = Σ_p ‖h/p‖²: if (2m + 1) log 2Y ≤ log T and m ≤ 0.4N then #{h ≤ T : S(h) < N/24} ≤ 4.4·T·(26m/N)^m.
Does not extend the pointwise local limit range.

**3d. Integer value t ≥ 2 (C5).** A mutually divisible pair has σ_Pσ_Q a positive integer, so it needs total mass
≥ 2√t; t = 2 needs Σ 1/p ≥ 2.83 (about 38,000 primes).

## 4. Tools toward #307 (running list)
- **Reciprocity sum rule** (C38). For odd pairwise-coprime x_i with ∏_{j≠i} x_j ≡ c_i (mod x_i):
  (−1)^{a(a−1)/2} = ∏_i (c_i / x_i). It is one bit: with 2 in the support it constrains residue counts, never
  existence.
- **General mod-8 law** (C39). Σ N/x = vN + c over odd x ⇒ |S| ≡ v + (c − 1)N + 2a + (−1)^a (mod 8).
- **Frame rule and one-free-prime lemma** (C2, C7). A solution is determined by one side (Bonfioli); any prescribed
  set of small primes can be forced onto the other side with one free prime in a residue class. The remaining event
  is exact divisibility by Δ ≥ 10⁵⁸.
- **Mass lemma** (C3, C21). Archimedean lower bound on the number of primes; over O_d the table m(d).
- **Theorem M** (C12). Bad frequencies have density ≤ T^{−η}, η < 1/2; the last T^{1/2} is invisible to k-wise
  independence. Any counting proof of existence must act there.
- **Heuristic constant** (C6). Expected number of prime solutions ≈ 2.70·10⁻⁸⁹·ln Y.
- **Squarefree derivative density** (C30–C36). n and n′ both squarefree has positive lower density (≥ 0.22363
  proved; ≥ 0.2968 mod Halász); conjectured density 0.4282495.
- **Blocking lemma and coprimality boost** (C23). In the frame rule a base can close only if gcd(Δ, M₀N₀) = 1, and an
  integral closer is automatically coprime to every base prime; this sharpens the 1/Δ heuristic.
