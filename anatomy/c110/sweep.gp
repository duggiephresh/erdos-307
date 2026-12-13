\\ For every odd prime p < PMAX in the generalised family G (16p^2-1 squarefree, every prime factor = 3 mod 4):
\\   iso1 = descent on E1: y^2 = x(x+1)(x+16p^2) -> E1bar: must give Sel = {+-1,+-p}, {1}, bound 0, nothing undetermined;
\\   own  = descent on E_{1/p}'s own isogeny (only for p < OMAX; it is slow, it loops over residues mod q1 ~ 4p): recorded; must give bound 0 whenever p is in the original family O;
\\   elltors(E_{1/p}) must be Z/4; ellrank(E_{1/p}) (for p < RMAX) must have upper bound 0.
read("tb_desc.gp");
sweep(PMAX, RMAX, OMAX) = {
  my(nG = 0, nO = 0, nR = 0, fail = List(), ownfailG = List(), t0 = getabstime());
  forprime(p = 3, PMAX,
    if (!genfam(p), next); nG++; my(inO = origfam(p)); if (inO, nO++);
    my(o = if (p < OMAX, own(p), [[1],[0,0,0,0],0,0]), i1 = iso1(p), tor = elltors(Ep(p))[2], rk = "-");
    if (p < RMAX, nR++; rk = ellrank(Ep(p))[1..3]);
    my(ok1 = i1[3] == 0 && i1[4] == 0 && Set(i1[1]) == Set([1, p, -1, -p]) && i1[2] == [1]);
    my(okown = o[3] == 0 && o[4] == 0 && o[1] == [1] && #o[2] == 4);
    if (!ok1 || tor != [4] || (rk != "-" && rk[2] != 0) || (inO && !okown), listput(fail, [p, o, i1, tor, rk]));
    if (!okown, listput(ownfailG, [p, o[3], rk]));
    if (nG % 25 == 0, print("  progress: p=", p, " G members so far ", nG, " ms ", getabstime() - t0)));
  print("PMAX=", PMAX, " RMAX=", RMAX, " OMAX=", OMAX, ": G members ", nG, " (in O: ", nO, "); ellrank run on ", nR);
  print("  FAILURES (E1 descent, torsion, ellrank, or own descent on an O member): ", Vec(fail));
  print("  G members where the OWN descent does not give 0 (none may be in O): ", #ownfailG, "; first 12 [p, own bound, ellrank]: ", Vec(ownfailG)[1..min(12, #ownfailG)]);
  print("  ms ", getabstime() - t0);
}
