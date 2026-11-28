# Symbolic check: 2+1 regime (P0 + {p1,p2}, Q0 + {q}) reduces to a hyperbola (divisor problem).
import sympy as sp
p1,p2,q,M0,A0,N0,B0=sp.symbols('p1 p2 q M0 A0 N0 B0')
AP=A0*p1*p2+M0*(p1+p2); MP=M0*p1*p2
AQ=B0*q+N0; MQ=N0*q
qs=sp.solve(sp.Eq(AQ,MP),q)[0]          # frame-2: A(Q)=M(P)
E=sp.expand((AP-N0*qs)*B0)              # frame-1: A(P)=M(Q) cleared
D0=M0*N0-A0*B0
hyp=sp.expand((D0*p1-B0*M0)*(D0*p2-B0*M0)-(B0**2*M0**2-D0*N0**2))
print("E*D0 + hyp == 0 ?", sp.simplify(E*D0+hyp)==0, sp.simplify(E*D0-hyp)==0)
print(sp.factor(E))
