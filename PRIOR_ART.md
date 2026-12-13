# Prior art

What other people did that this repository uses, extends or overlaps. Claim IDs refer to `CLAIMS.md`. "Read"
means the primary source was read; "second-hand" means it was not, and is labelled where it matters.
If you know of prior work we missed, please open an issue: missing credit is a bug.

## V. Bonfioli: the foundation

*On the equation n″ = n and Erdős Problem #307*, paper and Lean development, github.com/ElVec1o/erdos307
(we read version 1.76.2, 18 October 2026, commit 36c3b79; Zenodo concept DOI 10.5281/zenodo.20684626).
Read in full. **Most of this repository stands on it.** The following are his:

- **The frame** (thm:structure, thm:frame): Σ 1/p is in lowest terms, so a solution is exactly A(P) = M(Q),
  A(Q) = M(P), P ∩ Q = ∅; one side determines the other. Lean: `rigidity_coprime`, `solution_structure`.
  Used in C2, C7, C8, C14, C23, C30.
- **The barrier** (thm:barrier, prop:close59): any solution has \|P ∪ Q\| ≥ 59, then ≥ 60, with product bounds;
  the coprime variant inherits ≥ 60 (Cor. coprime60). Lean: `erdos307_barrier_closed`, `erdos307_sixty`. C3.
- **No families** (prop:nofamily and the any-shape strengthening), compactness (prop:levelfinite), the circle
  method having no main term, Bateman–Horn being inapplicable, and the heuristic f(1)·log X with its
  calibration. C4, C6, C8. C4 here is a Lean proof of a coprime-variant version; the C6 constant differs from his
  calibration, and the reason for the difference is not established.
- **The bridge** to the arithmetic derivative (a solution ⇔ a non-trivial 2-cycle of n ↦ n′), and the
  identification of #307 with Ufnarovski–Åhlander's Conjecture 4 (2003). Section E of CLAIMS.md works on his
  bridge.
- **The ring cycles**: #307 as twisted-derivative 2-cycles over ℤ[i] (sixteen cycles), ℤ[√−2], ℤ[ω] and real
  quadratic rings, with existence over all of these. C15 is his result; two of our examples are his cycles,
  re-found.
- **Conjugation descent** of conjugation-stable cycles to ℤ, and the remark that infinitude in rank-zero rings
  would need a Bateman–Horn/Schinzel-type input. Our tiny O₋₁₁ example (C19) is conjugation-stable, so inside
  this framework.
- **The unit-rank dichotomy** (finite unit group: isolated solutions; positive rank: curves), and "cycles do not
  breed" (no multiplicative transport (ca, cb)). Our extension theorem (C16) is additive and different.

We do not redistribute his files.

## T. B. Hughes and N. Mavrotheris: the prime case of the length laws

- T. B. Hughes, *How Many Prime Factors Could a Counterexample to Giuga's Conjecture Have?*, Palomar registry
  PALOMAR-2026-11-26-000006 (read: the paper's Prop. 14 and the Lean `giuga_card_mod_eight`,
  `giuga_reciprocity_rule` in its Challenge.lean). Proves ω(n) ≡ v + 1 (mod 8) for the prime-factor set of an
  odd Giuga number, by reciprocity.
- N. Mavrotheris, Zenodo 10.5281/zenodo.22085830 (August 2026; read): odd primary pseudoperfect numbers have
  ≥ 16 and odd Giuga numbers ≥ 18 prime factors, via ω(n) ≡ a − μ (mod 8) over prime divisors.

Both state the laws for **prime** factors only. C37–C40 extend the argument to pairwise-coprime odd terms
(Jacobi for Legendre symbols); C41 is their result, re-proved in our Lean. Our first draft claimed C37 as new
before this was found; the correction is in `CHANGELOG.md`.

## L. Mirsky (1949)

L. Mirsky, Amer. Math. Monthly 56 (1949), 17–19: primes p with p + a squarefree (the squarefree-shifted-primes
sieve). The proof of C30 is this method applied to n′ = m′p + m, linear in the largest prime p, run uniformly in
m. What is new in C30, if anything, is noticing the linearity and doing the bookkeeping uniformly.

## Bettin–Molteni–Sanna, Gambini–Tonon–Zaccagnini, Klurman–Munsch–Sun

- S. Bettin, G. Molteni, C. Sanna, "Small values of signed harmonic sums", C. R. Math. 356 (2018), 1062–1074
  (second-hand, via KMS): the short-interval divisor count.
- A. Gambini, R. Tonon, A. Zaccagnini, with an addendum by J. Benatar and A. Nishry, Rend. Sem. Mat. Univ. Pol.
  Torino 78 (2020), 125–141, arXiv:1911.11969 (read): a local limit theorem for random-sign sums of 1/p_n.
- O. Klurman, M. Munsch, Y. Sun, arXiv:2605.04694 (May 2026; read): small-ball lower bounds at the same
  exp(−c N^{1/3}) scale.

All three reach the N^{1/3} scale. C9 is a modest extension (0/1 subsets, Gaussian main term, explicit
constants); C11 explains why size-based arguments stop there.

## G. Halász

- G. Halász, "Estimates for the concentration function of combinatorial number theory and probability",
  Period. Math. Hungar. 8 (1977): the level-set lemma. Theorem M (C12) is a uniform-in-k case of it, with explicit
  constants; the referee rates its novelty modest / folklore.
- Halász's mean-value theorem for multiplicative functions (1968) is the input of C33.

## Barbeau, Johnson, MathOverflow 320838

MathOverflow question 320838 (read 2026-11-27) asks exactly prime #307. The accepted answer cites Erdős–Graham
p. 38 and E. J. Barbeau (J. Recreational Math. 9, 1976/77: "unknown"), Barbeau's 101-term set of products of two
distinct primes with reciprocal sum 1 (Eureka 3, 1977), and A. W. Johnson's 48-term set. C29 uses Johnson's set.
The unrestricted semiprime problem is solved (Johnson; Watanabe 2020, per Bonfioli); #307 is its rank-one case.

## P. Erdős and R. L. Graham

P. Erdős, R. L. Graham, *Old and New Problems and Results in Combinatorial Number Theory*, Monographies de
L'Enseignement Mathématique 28 (1980), p. 38: the problem. Listed as Erdős Problem #307 at erdosproblems.com/307
(the page could not be fetched; its contents, including Cambie's examples with 1 allowed, are
second-hand).

## Others cited in specific rows

- T. S. Motzkin and E. G. Straus, Canad. J. Math. 17 (1965), 533–540 (statement from secondary sources, original not read): the maximum of Σ_{uv∈E} x_u x_v over the simplex is (1 − 1/ω)/2, ω the clique number. C78(a) is the weaker colouring form (χ in place of ω), proved in Lean here. Heath-Brown (1978), Graham–Ringrose and Irving (2015): the q-analogue of van der Corput, of which Lemma C of C77 is an instance and which Lemma Q of C80 iterates. Bombieri, Amer. J. Math. 88 (1966), Thm. 5 (Weil bound for rational functions; quoted in its standard form, original not re-read; for C80 checked against a verbatim quotation in arXiv:2511.08788, Thm. 2.5): C77, C80. J. B. Friedlander, Proc. London Math. Soc. (3) 33 (1976) (integers whose primes lie in a band, Ψ(x; z, y); statement from secondary sources, original not read): the shell count of C80 is a routine Rankin bound of this kind.
- H. A. Helfgott and A. Venkatesh, *Integral points on elliptic curves and 3-torsion in class groups*, J. Amer. Math. Soc. 19 (2006), 527–550 (arXiv:math/0405180; passages read, including Prop. 3.7 and (3.26)): **the method of C81's Theorem R3 follows theirs.** They slice integral points so that any two in a slice are almost 60° apart, then apply the Kabatiansky–Levenshtein bound. They follow §4 of Helfgott, Acta Arith. 115 (2004), 349–402, and credit the idea that such points stay apart to Silverman (1987) and Gross–Silverman (1995) (none of these three read).
- G. A. Kabatiansky and V. I. Levenshtein (1978), bounds for spherical codes: **original not read.** C81's Theorems R3 and R4 use their asymptotic bound. C81's note now proves it (Proposition K) by the standard linear-programming (Christoffel–Darboux) method behind it, so the paper is no longer a dependency. **Proposition K is not a new bound.** The statement was read in Helfgott–Venkatesh, Prop. 3.7, and in Cohn–Zhao, Duke Math. J. (2014), arXiv:1212.5966, (2.6) (passages read), which attributes it to Theorem 4 of the 1978 paper. The exponent 0.4014 at 60° is the direct bound, not the best one known (Cohn–Zhao, footnote 1). Theorem R4 uses the known cap step in the next entry.
- Sardari–Zargar, arXiv:2001.00185, Prop. 2.2 (statement and proof read in part): together with the KL bound, it implies Lemma C of the support-count note, the cap step in C81's Theorem R4. They credit an earlier version to Sidelnikov and another to Barg–Musin, building on Agrell–Vardy–Zeger (**none of these read**). Lemma C of the support-count note is a known type of inequality. The note proves it directly and makes no novelty claim for it.
- Elias–Bassalygo and Plotkin: standard coding-theory arguments (no source read). C81's Theorems R and R2 use both, with the proofs written out in the note.
- Conlon et al., arXiv:2404.16016 (search summary only, paper not read): an entropy count of the subsets of {1, …, n} with a fixed reciprocal sum, a different problem. Related work only; C81 does not use it. P6 and determination in C81 are Bonfioli's. The separation lemmas and counts of this kind for #307 were not found in the sources searched (listed in `two-cycles/support-count/NOTE.md` §7); no further novelty claim.
- Ufnarovski–Åhlander, J. Integer Seq. 6 (2003), Art. 03.3.4 (Conjecture 4 = #307).
- Ufnarovski–Åhlander (same paper, read): squarefreeness and disjoint supports of 2-cycle members (C52). The method of C52 is modelled on Erdős 1955
  (amicable numbers, o(x)) and Pomerance's improvements (second-hand). Not found in the literature checked; not read: Barbeau 1961, Westrick, Kovič 2012,
  Haukkanen–Merikoski–Tossavainen, Pasten 2021.
- Erdős–Kátai, Acta Sci. Math. (Szeged) 41 (1979) and Koukoulopoulos, Acta Arith. 162 (2014) (Thm 1.1, read): concentration of additive functions, the model step of C53;
  Elliott, Bull. AMS 27 (1992) (read) for shifted primes. Not read: Wong, Acta Arith. 84 (1998).
- Friedlander 1976 and Saias I–III (integers with all prime factors in a range): not read; C58, C59 avoid them (only Φ(X,z) ≪ X/log z, Halberstam–Richert Thm 2.2).
  Pomerance 1981 and 2014/15 (amicable numbers, second-hand): much stronger bounds that use the divisor-sum structure of σ(n) − n, with no analogue for n′.
- Huxley, Invent. Math. 15 (1972) (primes in short intervals; statement taken from secondary sources arXiv 2407.05651 and 2512.02174, original not read; C60).
  Koukoulopoulos, Acta Arith. 162 (2014) and Lichtman, arXiv 1801.01925 (abstracts only); Pollack, *Amicable numbers*, arXiv 2610.05661 (upper bound only). No lower bound for
  additive functions in power-small windows and no method barrier for amicable numbers was found; the pinning device is probably folklore.
- Bonfioli's paper (read): the mass bound, the Legendre condition (N/ℓ | ℓ) = 1, the parity rule, and ≥ 1412 with min > 10^2519 in the all-odd case; the ingredients of C56 and C57. Combining the Legendre conditions as one GF(2) system over the whole support was not found there.
- I. O. Bado (2026), three preprints: (1) "Structural Constraints for an Erdős Unit-Fraction Problem over Primes" (Aix-Marseille; ResearchGate, DOI 10.13140/RG.2.2.32245.54245; read, 15 pp., PDF dated 16 August 2026); (2) "Primary-Pseudoperfect Sectors in Two-Cycles of the Arithmetic Derivative" (read, 7 pp., dated September 2026); (3) "A Weighted Model for Quadratic-Residue Constraints in Arithmetic-Derivative Two-Cycles" (not read).
  (1) proves the forcing identities A(P) = M(Q), A(Q) = M(P) (Thm 4.1); the valuation signature and the squarefree-numerator obstruction (Thm 7.1, Cor 7.2); the per-prime congruence M(Q) ≡ M(P)/p (mod p) for p ∈ P and its mirror (Prop 7.4), of which the Legendre condition (N/ℓ | ℓ) = 1 is the squared form (Bonfioli: the Legendre condition is not independent of it; the Legendre condition itself is not stated in (1)); the local zero-sum conditions Σ_{p∈P} p⁻¹ ≡ 0 (mod q) for q ∈ Q (Prop 9.1); the parity restrictions (2 ∈ P ⇒ |Q| even; 2 ∉ P ∪ Q ⇒ |P|, |Q| both odd; Prop 9.2); the union criterion A(U)² − 4M(U)² = □ with A(U) = M(P)² + M(Q)², uniqueness of the splitting and the Pythagorean form (Thm 8.1–8.5); the deviation parameter (Thm 8.6); and approximate pairs above any bound (Thm 11.2). No mod-8 or mod-16 law appears in (1). Bonfioli cites the congruence and the parity restrictions as Bado Prop. 8.1 and 8.2; in the version read here they are Prop 7.4 and Prop 9.2.
  (2) treats the sector in which one side is {primes of d} ∪ {q} with d primary pseudoperfect (d′ = d − 1): the defect identity d·e − (d − 1)·e′ = d², exclusion of the primes of d(d − 1) from the other side, and, for d = 42, an exact residue program mod 3, 7 and 41 over 75 primes (51,281 states) giving ω(e) ≥ 64 and |P ∪ Q| ≥ 68 for e > 125126, with the 64-prime case reduced to one divisibility condition. Its defect recurrence Δ(Rr) = rΔ(R) − (d − 1)R is the one-step identity D′ = xD − MB used here. The third preprint was not read and may overlap with C65.
- Density bounds for cycles of the arithmetic derivative (C61–C64): searched on 2026-11-28 in the Mathematics Stack Exchange and MathOverflow excerpts ("arithmetic derivative" cycle density, n″ = n, 2-cycle) and in the arXiv listings of the last six months
  for "arithmetic derivative"; no density bound for n″ = n was found. Pomerance, *On amicable numbers* (2015), Theorem 1.1, x/exp((1/2 + o(1))√(log x·log₃x)) (preprint read by a reviewer), and Pollack, arXiv 2610.05661 (2026), the much stronger
  x·exp(−(1/2 + o(1)) log x·log₃x/log₂x) (abstract read): both are for amicable numbers, a different problem, and Pollack's method does not transfer to 2-cycles because the logarithmic derivative n′/n is additive (Leibniz rule), not multiplicative like σ(n)/n.
  Estermann, Mathematika 8 (1961) 83–86, Weil, PNAS 34 (1948), and Iwaniec–Kowalski §11 (Kloosterman sums; statement confirmed through secondary quotations, primary papers not reached); Canfield–Erdős–Pomerance 1983 (not re-read);
  Rosser–Schoenfeld 1962, Theorem 9 (the only constant used, checked numerically; the primary paper could not be fetched) (C63).
  Bonfioli's prop:routeclosed uses Kloosterman-type phases heuristically for a different problem (the minus-layer density); no result of his applies Kloosterman or Estermann bounds to counting cycles (C61).
- Cilleruelo–Garaev, Geom. Funct. Anal. 21 (2011), 892–904, Thm. 1 (the box-principle count of solutions of xy ≡ a (mod q) in a box, q prime, after Heath-Brown; statement as cited, paper not re-read); C74 extends it to arbitrary modulus.
- Fouvry–Klüners, Invent. Math. 167 (2007) (Lemma 15 (18) checked in the source) and Ann. of Math. 172 (2010); Selberg–Delange (Tenenbaum II.5); Siegel (C65).
- The lines n′ = n + c (C66): Ufnarovski–Åhlander 2003 Theorems 4–6; Grau–Oller-Marcén–Sadornil, *On μ-Sondow numbers*, arXiv 2111.14211, Acta Math. Hungar. 168 (2022), Prop. 5; Bonfioli prop:lines, prop:lineanatomy, prop:gap, prop:mod8, prop:parityfloor;
  Kovič, J. Integer Seq. 15 (2012), Prop. 29 (ω ≥ 9 and 3·5·…·29); Luca–Pomerance–Shparlinski (counterexamples to Giuga's conjecture; the weak-Giuga count O(x^{2/3}) noted there); Grau–Oller-Marcén, arXiv 1103.2298, Prop. 3.
- Borwein–Borwein–Borwein–Girgensohn 1996 and Brenton–Hill 1988 (mod-4 length laws; C37).
- Lenstra, Math. Comp. 42 (1984); Coppersmith–Howgrave-Graham–Nagaraj, Math. Comp. 77 (2008) (C14).
- Birch 1962; Cook–Magyar 2014 (not read) (C8). Green–Tao 2010, Green–Tao–Ziegler 2012, Kai (C17).
- Prachar 1958, Hooley 1975 (not read), Nunes 2017 (C34). Feller–Tornier constant ∏(1 − 2/ℓ²) (C32).
- Near-misses (C91–C93): Saffari–Vaughan, Ann. Inst. Fourier 27 (1977), no. 2, 1–30 (the RH mean square for primes in short intervals; statement and range as quoted by Goldston–Yıldırım, arXiv:math/0206292, the 1977 paper not consulted); Gafni–Tao, arXiv:2505.24017 (unconditional exceptional-set bounds for primes in short intervals; the unconditional counterpart of the input to Lemma A, not about #307); Gilboa–Pinchasi, arXiv:1310.4348 (a structural comparison only); Caro–Wei; Kusmin–Landau (Graham–Kolesnik Thm 2.1). Bonfioli's near-miss results (infimum 0; the effective greedy ladder after Bado, with a certified witness; Zenodo 10.5281/zenodo.24726698, 1 December 2026) give instances, not a proved rate. Gap exponents for #307 were not found in the sources searched.
- Near-misses (C94, C95; `gap-ladder/NOTE-2.md` §9): I. O. Bado, *Structural constraints for an Erdős unit-fraction problem over primes* (Aix-Marseille, 2026; doi:10.13140/RG.2.2.32245.54245), for the qualitative approximation (Thm 11.2: disjoint P, Q above any bound with |σ(P)σ(Q) − 1| < ε; ineffective, no rate; |D| < εS in the notation of the note, i.e. τ = 1) and the deviation parameter; next to it, Bonfioli's greedy "Newton ladder" (prop:effapprox; each added prime the least prime above the target), which states no exponent; as a single chain it gives G(θ) for any proved prime-gap exponent θ (0.525 by Baker–Harman–Pintz, Proc. London Math. Soc. (3) 83 (2001); 1/2 under RH). Inputs credited: Gafni–Tao, arXiv:2505.24017, Thm 1.2 (exceptional sets for primes in short intervals); Guth–Maynard, arXiv:2405.20552 (zero density 15/(3 + 5σ), needed on [7/10, 4/5)); Ingham, Quart. J. Math. 11 (1940); Ivić, *The Riemann Zeta-Function* (1985) (3/(2σ), range as listed in Gafni–Tao Table 1); Heath-Brown, Quart. J. Math. 29 (1978) (twelfth moment; via Trudgian–Yang §2.1); Trudgian–Yang, arXiv:2306.05599, Math. Comp. 94 (2025), Thm 2.2 (moments, m_14 ≤ 259/114); Bourgain, arXiv:1408.5794, J. Amer. Math. Soc. 30 (2017), Thm 6 (exponent pair (13/84, 55/84)); van der Corput (Graham–Kolesnik); Huxley, Invent. Math. 15 (1972); Montgomery–Vaughan, Mathematika 20 (1973) (Brun–Titchmarsh) and J. London Math. Soc. (2) 8 (1974) (large sieve); Selberg, Arch. Math. Naturvid. 47 (1943) and Saffari–Vaughan (mean square under RH); von Koch (1901); Caro–Wei. An exponent below 1/2 for near-misses of #307 other than C91–C95, or an unconditional one below 0.525, was not found in the sources searched (arXiv math.NT, Zenodo, GitHub, the erdosproblems.com page and forum, as of 6 December 2026).
- Near-misses (C96, C97; `gap-ladder/NOTE-3.md` §9): inputs as for C94 (von Koch; Saffari–Vaughan, extending Selberg; Lindelöf; Montgomery–Vaughan's large sieve; Caro–Wei; Brun–Titchmarsh at the seed). Lemma C, Corollary C1 and the clustering of parents are elementary (divided differences, integrality, pigeonhole); the two-step device behind Lemma C (two common terms force a rational relation, three force collinearity or an integer-determinant lower bound) is in the spirit of Gilboa–Pinchasi, arXiv:1310.4348, as for C93. Trudgian–Yang, arXiv:2306.05599, Thm 2.2 at a non-integer moment, and the Gaussian moments of primes in short intervals conjectured by Montgomery–Soundararajan, enter only remarks of the note (§§8.1, 8.2), not claims. The search of `gap-ladder/NOTE-2.md` §9 (to 6 December 2026) was not repeated in full; Bonfioli's development at version 1.78.1 (ElVec1o/erdos307 and Zenodo record 25105023, December 2026; the record's abstract and metadata read, the full text not read) adds near-miss witnesses but states no exponent of the form G(τ). The curvature form of Lemma C, the clustering of parents before a step, an exponent below 5/16 for near-misses of #307, and a lock of the kind of C97 were not found in the sources searched.
- Other ratios (C98; `ratio-1-2/HALF-NOTE.md` §5): Erdős–Graham (1980), p. 38; Ufnarovski–Åhlander (2003), Conjecture 4 (read); Bonfioli (read); Kovič, J. Integer Seq. 15 (2012). The primality certificates use B. Mehta's PrimeCert (github.com/b-mehta/PrimeCert, rev d84a15c). erdosproblems.com/307 and its forum could not be fetched for this note (contents known second-hand). Prime solutions at ratios other than 1 were not found in the sources searched (web searches for the two 15-digit closers and for the weighted 2-cycle m′ = n, n′ = m/2, December 2026; a general web engine is not an exact-match search, so this is weak evidence).
- The closing condition (C99–C118, `anatomy/NOTE-4.md`): no literature search was made for this note. The square
  gate and the uniqueness of the split (C100) are Bado's union criterion (Bado (1), Thm 8.1–8.5); his deviation
  parameter (Thm 8.6) was not compared with the shift j. The equation m·n − a·n′ = d of C103 contains Bado's defect
  identity (Bado (2)) at (m, a, d) = (δ, δ − 1, δ²). Elkies' characterisation of ℤⁿ (Math. Res. Lett. 2 (1995),
  arXiv:math/9906019; read) is cited in C111; the congruence of characteristic norms is usually attributed to van der
  Blij (not read), and its statement was read in Elkies, who credits Serre, *A Course in Arithmetic*, Ch. V, Thm 2.
  Grau–Sánchez Galán (arXiv:2612.08266) cited in C103 and the large-sieve paper arXiv:2505.09637 cited in
  `anatomy/NOTE-4.md` §3.4 (formerly C107, withdrawn) were not read in full.
- Barriers and structure lemmas (C119–C130, `barriers/NOTE-5.md`): no literature search was made for this note.
  Inputs quoted with their standard statements: Dirichlet; the prime number theorem in progressions; Siegel–Walfisz
  and Hasse's bound (both secondhand, through lecture notes); the large sieve (cited as Montgomery–Vaughan,
  Mathematika 20 (1973); that paper not read); Agrawal–Kayal–Saxena; Chebyshev. The large Davenport constant is
  standard. One referee compared C121 (ii) with Wright, arXiv:1609.00231, Thm 7.1(ii) (read), which is not used.
- Meir–Moser rectangle packing and its literature (related to C27, different).
- Searched for the derivative density and not found: OEIS A328393, A328234, A003415; Pasten (arXiv 2106.16165);
  Haukkanen–Merikoski–Tossavainen. Not reached: MathSciNet, zbMATH full text, Barbeau 1961, Westrick 2003,
  Kovič 2012 full texts.
