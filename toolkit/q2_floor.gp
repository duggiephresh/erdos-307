\\ q2_floor.gp -- the crossing of 10/3 by the prime reciprocal sums, with an exact integer enclosure.
\\ Used by the floor |P u Q| >= 114,916,200 for a solution with 2 in P and |Q| = 2 (anatomy/NOTE-4.md, section 6.1).
\\ H(n) = 1/p_1 + ... + 1/p_n. With S = 10^30 and L(n) = sum floor(S/p_i): L(n) <= S*H(n) < L(n) + n.
\\ Run: gp -q q2_floor.gp   (PARI/GP 2.15 or later; about 20 s, one core)
S = 10^30; P0 = 2358926351;
L = 0; n = 0;
forprime(p = 2, P0 - 1, n++; L += S \ p);
\\ now n = pi(P0 - 1) and L <= S*H(n) < L + n
up = L + n;                     \\ strict upper bound for S*H(n)
lo1 = L + S \ P0;               \\ lower bound for S*H(n+1)
print("isprime(P0) = ", isprime(P0), "   n = pi(P0 - 1) = ", n);
print("H(n)   < 10/3 - ", (10*S - 3*up)/(3*S) * 1.0, "   (upper bound below 10/3: ", 3*up < 10*S, ")");
print("H(n+1) > 10/3 + ", (3*lo1 - 10*S)/(3*S) * 1.0, "   (lower bound above 10/3: ", 3*lo1 > 10*S, ")");
\\ the floor: H(k+1) >= 10/3 - 10^-39 forces k + 1 >= n + 1, so |P u Q| = k + 2 >= n + 2
if(3*up < 10*S - 3*S/10^39 && 3*lo1 > 10*S, print("FLOOR |P u Q| >= ", n + 2), print("CHECK FAILED"));
quit;
