\\ ec.gp -- the deletion curves of NOTE-4.md section 4 (PARI/GP 2.15 or later).
\\ Run: gp -q ec.gp > ec.out   (about a minute)
\\ E_c : V^2 = X^3 + (c^2 - 8) X^2 + 16 X, for c = u/v written as the integral model [0, u^2 - 8v^2, 0, 16v^4, 0].
\\ ellrank returns [r_lower, r_upper, ...]; r_upper = 0 is an unconditional proof of rank 0 (2-descent).
default(parisize, 10^8);
Ec(u,v) = ellinit([0, u^2 - 8*v^2, 0, 16*v^4, 0]);

\\ 1. the quartic of the deletion condition has Jacobian E_c (equal reduced minimal models = isomorphic over Q)
{
  my(bad = 0, cs = [1/2, 1/3, 1/5, 1/11, 1/2 + 1/5, 1/3 + 1/7, 7/30, 35/22]);
  for (i = 1, #cs, my(c = cs[i], Q = (x^2 - c*x + 1)^2 - 4*x^2, W = ellinit(ellfromeqn(y^2 - Q)));
    if (ellminimalmodel(W)[1..5] != ellminimalmodel(Ec(numerator(c), denominator(c)))[1..5], bad++; print("not isomorphic at c = ", c)));
  print("[4.2] Jacobian of W^2 = (X^2 - cX + 1)^2 - 4X^2 is isomorphic to E_c at ", #cs, " values of c; failures: ", bad);
}

\\ 2. depth 1, c = 1/p, p <= 59: rank bounds and torsion
{
  print("[4.3] depth 1, c = 1/p:");
  forprime (p = 2, 59, my(E = Ec(1, p), R = ellrank(E), T = elltors(E));
    print("  p = ", p, "  rank in [", R[1], ", ", R[2], "]  torsion ", T[2]));
}

\\ 3. depth 2, c = 1/p + 1/q
{
  my(L = [[2,5],[2,7],[2,11],[2,17],[2,19],[3,5],[3,11],[3,19],[2,3],[3,7],[5,7]]);
  print("[4.3] depth 2, c = 1/p + 1/q:");
  for (i = 1, #L, my(p = L[i][1], q = L[i][2], E = Ec(p + q, p*q), R = ellrank(E), T = elltors(E));
    print("  (", p, ", ", q, ")  rank in [", R[1], ", ", R[2], "]  torsion ", T[2]));
}

\\ 4. the rational points of the quartic model that come from torsion: for p = 2 the extra points are degenerate
{
  my(c = 1/2, pts = List());
  for (n = -60, 60, for (dd = 1, 12, my(X = n/dd, Q = (X^2 - c*X + 1)^2 - 4*X^2);
      if (gcd(n, dd) == 1 && issquare(Q), listput(pts, X))));
  print("[4.3] c = 1/2: X with a rational point, |num| <= 60, den <= 12: ", Set(Vec(pts)));
}

\\ 5. root numbers: W(E_{1/p}) = (-1)^(number of prime factors of 16p^2 - 1 that are 1 mod 4), odd p <= 400
w1(n) = my(f = factor(n)[,1]); sum(i = 1, #f, f[i] % 4 == 1);
{
  my(bad = 0, n = 0);
  forprime (p = 3, 400, my(E = Ec(1, p)); n++;
    if (ellrootno(E) != (-1)^w1(16*p^2 - 1), bad++; print("  mismatch at p = ", p)));
  print("[4.4] root number formula: ", n, " odd primes p <= 400 checked, mismatches: ", bad);
}

\\ 6. the family p = 2 mod 3, 4p - 1 prime, (4p + 1)/3 prime: members <= 2000 and their rank bounds
{
  my(L = List());
  forprime (p = 3, 2000, if (p % 3 == 2 && isprime(4*p - 1) && (4*p + 1) % 3 == 0 && isprime((4*p + 1)/3), listput(L, p)));
  print("[4.5] family members p <= 2000: ", Vec(L));
  for (i = 1, #L, my(p = L[i], R = ellrank(Ec(1, p)));
    print("  p = ", p, "  p mod 4 = ", p % 4, "  rank in [", R[1], ", ", R[2], "]"));
}

\\ 7. a positive-rank point that is not realised: p = 11, X = 35/22
{
  my(c = 1/11, X = 35/22, Q = (X^2 - c*X + 1)^2 - 4*X^2, T = 35*22, dT(n) = my(f = factor(n)[,1]); sum(i = 1, #f, n/f[i]));
  print("[4.6] c = 1/11, X = 35/22: quartic value is a square: ", issquare(Q),
        "; T = ", T, ", T' = ", dT(T), " vs 35^2 + 22^2 = ", 35^2 + 22^2, "; T/11 = ", T/11, ", (T/11)' = ", dT(T/11),
        " vs 7^2 + 10^2 = ", 7^2 + 10^2);
}
quit;
