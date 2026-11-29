# Pointwise margins on a fine grid (floats) to report actual slack; certification is in certify_ineq.py
import certify_ineq as C
from fractions import Fraction as F
best={}
N=200000
for i in range(N+1):
    b=C.LO+(C.HI-C.LO)*F(i,N)
    m=C.check_box(b,b)
    for k,v in m.items():
        if k not in best or v<best[k][0]: best[k]=(v,b)
for k,(v,b) in best.items(): print('%-45s %+.6f at beta=%.5f'%(k,float(v),float(b)))
