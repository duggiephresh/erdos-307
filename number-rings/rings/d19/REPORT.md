# Erdos 307 analogue over O_{-19} (theta^2 = theta - 5), exhaustive small-norm search
Primes up to sign, norm <= 47 (17): 2 (N4, inert), 3 (N9, inert), 19 ramified (1-2theta... = 1+2*(theta-1)... elt (1,-2), N19, one prime),
split pairs (a+b*theta): N5 (0,1),(1,-1); N7 (1,1),(2,-1); N11 (2,1),(3,-1); N17 (3,1),(4,-1); N23 (1,2),(3,-2); N43 (1,-3),(2,-3); N47 (6,1),(7,-1).
Norm = a^2+ab+5b^2. (Full list with the inert ones in pr_d19_47.txt; cap 61 adds N61 (7,1),(8,-1) -> 19 primes.)
Method (mim.c): each prime in {absent,+,-}; enumerate all signed subsets (sign of first element normalised to +, as overall sign is free)
= (3^K-1)/2 values of sum(+-1/pi) reduced via ring hom O->F_p (p=2^61-ish prime splitting, theta->r). Sort; for each P-subset look up
Q-subsets with v_Q = +-1/v_P, require disjoint support; every hit re-verified exactly over Q (verify.py, Fractions).
Exhaustive: a true solution has S_P*S_Q=1 so reduction mod p matches; both sums are nonzero mod p because with S_P=A/D, S_Q=B/D, AB=D^2 and p coprime to D.
The search covers all 5^K assignments with P,Q nonempty (3^K signed supports x 2-coloring is implicit: every ordered pair of disjoint signed subsets is tested).
Validation (17-prime lists incl. the known solutions): O_{-11} refound P={th,1+th,-1+2th,2+3th},Q={1-th,7+th,1-5th} plus a smaller one P={th,1+th},Q={1-th,2-th};
Z[sqrt-2] refound the 521 solution. All exact-verified. (Norm cap 47 impossible for -2: 521>47, so lists were built around the known primes.)
Results: d=-19 norms <= 47 (K=17, 64,570,081 signed subsets): 0 hits -> NO solution. 
