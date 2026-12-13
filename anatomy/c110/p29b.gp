read("tb_desc.gp");
\\ descents from the full-2-torsion curve E1bar: y^2 = x(x-R^2)(x-S^2), R = 4p-1, S = 4p+1, each 2-torsion point moved to 0
fromfull(e) = vector(3, i, my(o = setminus([1,2,3], [i]), u = e[i]-e[o[1]], v = e[i]-e[o[2]]); [e[i], isobound(u+v, u*v)]);
p = 29; R = 4*p-1; S = 4*p+1;
print("E1bar roots [0,R^2,S^2]: ");
foreach(fromfull([0, R^2, S^2]), t, print("   kernel x=", t[1], ": ", t[2]));
F = ellinit([0, -(R^2+S^2), 0, R^2*S^2, 0]); print("   E1bar tors ", elltors(F)[2], " ellrank ", ellrank(F)[1..3], "  j-check vs isogeny class curve 4: ", ellinit([1,1,1,-3776090,2811413630]).j == F.j);
print("full 2-Selmer of E1bar (ell2cover count, includes E[2]): ", #ell2cover(F));
quit;
