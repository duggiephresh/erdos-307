\\ No rational 3-torsion on E_{1/p} for any prime p >= 5 (in fact: list every prime p at which a rational root of psi_3 exists).
\\ Integral model y^2 = x^3 + a x^2 + b x, a = 1-8p^2, b = 16p^4.  psi_3 = 3x^4 + 4a x^3 + 6b x^2 - b^2 (a6 = 0).
\\ Rational root theorem: x = u/w with u | b^2 = 2^8 p^8, w | 3.
a = 1 - 8*'p^2; b = 16*'p^4;
psi3(x) = 3*x^4 + 4*a*x^3 + 6*b*x^2 - b^2;
bad = List(); ncand = 0;
{for (s = 0, 1, for (i = 0, 8, for (j = 0, 8, for (k = 0, 1,
  ncand++; my(x = (-1)^s * 2^i * 'p^j / 3^k, P = numerator(psi3(x)), R);
  if (P == 0, listput(bad, [s,i,j,k,"identically zero"]); next);
  R = nfroots(, P);
  foreach(R, r, if (type(r) == "t_INT" && r >= 2 && isprime(r), listput(bad, [s,i,j,k,r])))))));}
print("candidates tested: ", ncand, "; candidates with a prime root p: ", bad);
\\ Z/8 test: the order-4 point T = (4p^2, 4p^2) is in 2E(Q) iff 4p+1 or 1-4p is a square (x-coordinates of the phi-hat-preimages)
E = ellinit([0, 1-8*'p^2, 0, 16*'p^4, 0]);
T = [4*'p^2, 4*'p^2]; print("T on E: ", ellisoncurve(E, T), "  4T = O: ", ellmul(E, T, 4));
\\ preimages under phi-hat: E': y^2 = x(x-1)(x+16p^2-1), phi-hat x-map y^2/(4x^2)
f = 'X*('X-1)*('X+16*'p^2-1); print("x(phihat(R)) = 4p^2 <=> ", factor(numerator(f/(4*'X^2) - 4*'p^2)));
print("y^2 at x=1+4p: ", factor(subst(f,'X,1+4*'p)), "   at x=1-4p: ", factor(subst(f,'X,1-4*'p)));
quit;
