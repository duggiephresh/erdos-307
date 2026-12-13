\\ lattice.gp -- the bipartite Gram lattice of NOTE-4.md section 5 (PARI/GP 2.15 or later).
\\ Run: gp -q lattice.gp > lattice.out   (seconds)
\\ For a split (P, Q): G = [diag(P), J; J~, diag(Q)] with J the all-ones block.
\\ Checks on random prime configurations and on the 101 prime solutions at ratios r < 1 in ratio-1-2/solutions.csv,
\\ read from ../ratio-1-2/solutions.csv (the repository layout; run from anatomy/). The script stops with an error if
\\ that file is missing.
\\   det G = MN - AB = D; the (p, q) cofactor is -(M/p)(N/q); the Smith form of G is diag(1, ..., 1, |D|);
\\   with alpha = G^-1 1_P, beta = G^-1 1_Q: alpha.alpha = AN/D, beta.beta = BM/D, alpha.beta = -AB/D.
gram(P, Q) = {
  my(s = #P, t = #Q, G = matrix(s + t, s + t));
  for (i = 1, s, G[i, i] = P[i]; for (j = 1, t, G[i, s + j] = 1; G[s + j, i] = 1));
  for (j = 1, t, G[s + j, s + j] = Q[j]);
  G;
}
check(P, Q) = {
  my(s = #P, t = #Q, G = gram(P, Q), M = prod(i = 1, s, P[i]), N = prod(j = 1, t, Q[j]),
     A = sum(i = 1, s, M / P[i]), B = sum(j = 1, t, N / Q[j]), D = M*N - A*B, adj, S, uP, uQ, al, be);
  if (matdet(G) != D, error("det"));
  if (D == 0, return(1));
  adj = matadjoint(G);
  for (i = 1, s, for (j = 1, t, if (adj[i, s + j] != -(M / P[i]) * (N / Q[j]), error("cofactor"))));
  S = matsnf(G);
  if (abs(S[1]) != abs(D) || #select(x -> x != 1, S[2..#S]) > 0, error("smith"));
  uP = concat(vector(s, i, 1), vector(t, j, 0))~; uQ = concat(vector(s, i, 0), vector(t, j, 1))~;
  al = matsolve(G, uP); be = matsolve(G, uQ);
  if (uP~ * al != A*N/D || uQ~ * be != B*M/D || uP~ * be != -A*B/D, error("pairings"));
  1;
}
{
  my(n = 0, pr = primes([2, 60]));
  setrand(307);
  for (trial = 1, 400,
    my(k = 2 + random(9), perm = numtoperm(#pr, random((#pr)!)), U, s, P, Q);
    U = vecextract(pr, perm)[1..k]; s = 1 + random(k - 1);
    P = vecsort(U[1..s]); Q = vecsort(U[s + 1..k]);
    n += check(P, Q));
  print("[5.1] random prime configurations (2 to 10 primes below 60, random split): ", n, " passed");
}
{
  my(rows = 0, f, L);
  iferr(f = readstr("../ratio-1-2/solutions.csv"), E, f = 0);
  if (f == 0, error("../ratio-1-2/solutions.csv not found: run lattice.gp from anatomy/ in the repository layout"));
  for (i = 2, #f, L = strsplit(f[i], ",");
    my(P = apply(eval, strsplit(L[3], " ")), Q = apply(eval, strsplit(L[4], " ")));
    rows += check(P, Q));
  if (rows != 101, error("expected 101 rows, found ", rows));
  print("[5.1] solutions at ratios r < 1 (ratio-1-2/solutions.csv): ", rows, " rows passed (det = MN(1 - r) > 0, cyclic Z/D)");
}
quit;
