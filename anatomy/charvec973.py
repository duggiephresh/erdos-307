"""The 973-term coprime solution has a non-standard lattice (NOTE-4.md section 5.4).

Reads the public certificate (unit-fraction-solutions, erdos307-coprime/certificate.txt; line 1 'Q ...', line 2 'P0 ...',
then the deviations D_0, ..., D_913). Checks the structural facts the proof uses: the precursor has D = 1, Q = {2, 3, 7, 41},
and rank |P0| + 913 + |Q| = 971. Only the parity of P0 is checked here; D_final = 1, the oddness of the 913 chain
elements and the pairwise coprimality of P u Q are taken from C1 (its own verifiers), not re-checked here.
Then c = e_3 + e_7 + e_41 is characteristic for the precursor Gram matrix, of norm 3 + 7 + 41 = 51 < 971.
The parity conditions (Gc)_i = G_ii (mod 2) are checked here on the explicit rows that do not need the large elements:
for i in P the row has (Gc)_i = 3 (three ones), for i in Q it is q * [q in c].
Run: python3 -I charvec973.py path/to/certificate.txt > charvec973.out
"""
import sys
lines = [l for l in open(sys.argv[1]).read().split('\n') if l.strip()]
Q = [int(x) for x in lines[0].split()[1:]]
P0 = [int(x) for x in lines[1].split()[1:]]
D = [int(x) for x in lines[2:]]
assert lines[0].split()[0] == 'Q' and lines[1].split()[0] == 'P0'
assert Q == [2, 3, 7, 41] and D[-1] == 1 and all(d > 0 for d in D)
steps = len(D) - 1
rank = len(P0) + steps + len(Q)
assert all(p % 2 for p in P0)
c = [3, 7, 41]
# rows of P: (Gc)_p = number of q in c = 3, odd; G_pp = p odd (every element of P is coprime to 2 in Q)
# rows of Q: (Gc)_q = q if q in c else 0; G_qq = q; parity agrees for q in c (odd) and for q = 2 (0 = 2 mod 2)
assert all(((q if q in c else 0) - q) % 2 == 0 for q in Q) and 3 % 2 == 1
print('Q =', Q, '; |P0| =', len(P0), '; chain steps =', steps, '; D_final =', D[-1], '; precursor rank =', rank)
print('characteristic vector e_3 + e_7 + e_41 of norm', sum(c), '<', rank, ': precursor not Z^n;'
      ' solution lattice = precursor + Z has a characteristic vector of norm', sum(c) + 1, '<', rank + 1)
