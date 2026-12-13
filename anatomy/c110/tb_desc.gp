\\ Tiebreak (C110): independent 2-isogeny descent.  Written from scratch; does not reuse desc.gp or desc.py.
\\ Curve y^2 = x(x^2 + a x + b), a,b integers, b != 0, a^2-4b != 0.
\\ Homogeneous space for class d (squarefree divisor of b):  N^2 = d M^4 + a M^2 e^2 + (b/d) e^4.

\\ square class of a nonzero l-adic number known modulo l^prec: 1 = square, 0 = nonsquare, -1 = undetermined
sqclass(z, l, prec) = {
  my(v, u, need = if(l == 2, 3, 1));
  if (z == 0, return(-1));
  v = valuation(z, l); if (v + need > prec, return(-1));
  if (v % 2, return(0));
  u = z / l^v;
  if (l == 2, u % 8 == 1, kronecker(u, l) == 1);
}
\\ is y^2 = g(t) soluble with t in Z_l ?  (g integral polynomial with no root in Z_l)
solz(g, l, depth) = {
  my(c0, mu, k, h, r, und = 0, v);
  if (depth > 60, return(-1));
  if (g == 0, return(1));
  v = vecmin(vector(poldegree(g) + 1, i, my(c = polcoef(g, i - 1)); if (c == 0, oo, valuation(c, l))));
  if (v >= 2, return(solz(g / l^(2 * (v \ 2)), l, depth)));
  c0 = polcoef(g, 0);
  mu = vecmin(vector(poldegree(g), i, my(c = polcoef(g, i)); if (c == 0, oo, valuation(c, l))));
  \\ every value in Z_l is c0 + (multiple of l^mu)
  r = if (c0 == 0, -1, sqclass(c0, l, mu));
  if (r >= 0, return(r));
  for (t = 0, l - 1,
    h = subst(g, 'x, t + l * 'x);
    r = solz(h, l, depth + 1);
    if (r == 1, return(1)); if (r == -1, und = 1));
  if (und, -1, 0);
}
hasroot(f, l) = #polrootspadic(f, l, 30) > 0;
\\ local solubility of N^2 = d M^4 + a M^2 e^2 + (b/d) e^4 over Q_l
locsol(d, a, b, l) = {
  my(f1 = d * 'x^4 + a * 'x^2 + b / d, f2, r1, r2);
  if (hasroot(f1, l), return(1));
  f2 = d + a * l^2 * 'x^2 + (b / d) * l^4 * 'x^4;     \\ M = 1, e = l t
  r1 = solz(f1, l, 0); if (r1 == 1, return(1));
  r2 = solz(f2, l, 0); if (r2 == 1, return(1));
  if (r1 == -1 || r2 == -1, -1, 0);
}
realsol(d, a, b) = (d > 0) || (b / d > 0) || (a > 0 && a^2 - 4 * b >= 0);
\\ Selmer group; places = oo, 2, and the primes of b(a^2-4b) (or, with bug = 1, only the primes of 2b: referee B's set)
selmer(a, b, bug = 0) = {
  my(Pb = factor(abs(b))[, 1]~, gens, places, res = List(), d, ok, r, und = 0);
  gens = concat([-1], Pb);
  places = if (bug, Set(concat([2], Pb)), Set(concat([2], factor(abs(b * (a^2 - 4 * b)))[, 1]~)));
  forvec(ex = vector(#gens, i, [0, 1]),
    d = prod(i = 1, #gens, gens[i]^ex[i]); ok = realsol(d, a, b);
    if (ok, for (j = 1, #places, r = locsol(d, a, b, places[j]);
               if (r == 0, ok = 0; break); if (r == -1, und++)));
    if (ok, listput(res, d)));
  [Vec(res), und];
}
\\ rank bound from the pair (a,b) <-> (-2a, a^2-4b): r <= log2(|S||S'|) - 2
isobound(a, b, bug = 0) = {
  my(S1 = selmer(a, b, bug), S2 = selmer(-2 * a, a^2 - 4 * b, bug));
  [S1[1], S2[1], valuation(#S1[1] * #S2[1], 2) - 2, S1[2] + S2[2]];
}
\\ E = E_{1/p} (integral model), own isogeny:      a = 1-8p^2,  b = 16p^4
own(p, bug = 0) = isobound(1 - 8 * p^2, 16 * p^4, bug);
\\ E1 = x(x+1)(x+16p^2) (isomorphic to E' = E/<(0,0)>), isogeny with kernel (0,0) of E1
iso1(p) = isobound(16 * p^2 + 1, 16 * p^2);
\\ third isogeny of E': move the root 1-16p^2 to 0
iso2(p) = isobound(-(32 * p^2 - 1), 16 * p^2 * (16 * p^2 - 1));
\\ generalised family: p odd prime, 16p^2-1 squarefree, every prime factor = 3 mod 4
genfam(p) = p % 2 && isprime(p) && issquarefree(16 * p^2 - 1) && vecmax(apply(q -> q % 4, factor(16 * p^2 - 1)[, 1])) == 3 && vecmin(apply(q -> q % 4, factor(16 * p^2 - 1)[, 1])) == 3;
origfam(p) = p % 2 && isprime(p) && isprime(4 * p - 1) && (4 * p + 1) % 3 == 0 && isprime((4 * p + 1) / 3);
Ep(p) = ellinit([0, 1 - 8 * p^2, 0, 16 * p^4, 0]);
