"""Reproducible low-band certificate, and Q4 mass thresholds. Python 3.9+."""
from math import prod,isqrt
from fractions import Fraction as F
from bisect import bisect_left
pr=[p for p in range(2,20000) if all(p%i for i in range(2,isqrt(p)+1))]
P=[p for p in pr if p not in (3,5,7,71)]
S=10**40
H=[0];B=[1]
for p in P[:400]:
 H.append(H[-1]+(S+p-1)//p);B.append(B[-1]*p)
C=0
for i,p in enumerate(P[:150]):
 c=(-11025*pow(71,-1,p)%p)*p
 C+=B[i]**2*((c-C)*pow(B[i]**2,-1,p*p)%(p*p))
assert all((71*C+11025*p)%(p*p)==0 for p in P[:150])
assert B[140]-105>=11025*S  # 71z = M - 105 >= 11025*S: the mass slack 11025/(71M) < 1/S
def run(X,cap):
 tally=[0,0,0,0]
 def rec(i,miss,R,j):
  top=cap+j
  while B[top]>X*R:top-=1
  if top<i or (H[top]-miss)*71<105*S-1:return
  tally[0]+=1
  F=B[i]//R
  if F*F>X:
   tally[1]+=1
   if C%(F*F)>X:return
   tally[2]+=1
  if i==150 or i==top:
   tally[3]+=1
   return
  rec(i+1,miss,R,j)
  rec(i+1,miss+H[i+1]-H[i],R*P[i],j+1)
 rec(0,0,1,0)
 print('digits, cap, nodes, CRT, pass, unresolved',len(str(X))-1,cap,*tally,flush=True)
 assert tally[3]==0
def threshold(W,forbid=True,S=S):
 u=prod(W);a=sum(u//z for z in W)
 e=set(W)
 if forbid:e.update(p for p in pr if a%p==0)
 # eps covers the final Q prime's reciprocal
 s=k=0
 for p in pr:
  if p in e:continue
  k+=1;s+=(S+p-1)//p
  if s*(S*a+u)>=u*S*S:return k
def mass():
 # For k >= 140, N=M' >= M/2 >= 140#/2, hence q4 > 10^40.
 assert prod(pr[:140])>2*10**160
 # t<=1 and s+t>=t+1/t. The largest possible sum without q4 is H_{k+3}.
 for W in [(3,5,11),(3,7,11),(5,7,11),(3,5),(3,5,37)]:
  t=sum(F(1,p) for p in W)+F(1,S)
  s=0
  for j,p in enumerate(pr,1):
   s+=(S+p-1)//p
   if F(s+1,S)>=t+1/t:
    print('mass threshold',W,j-3);break
  else:print('mass threshold',W,'>',len(pr)-3)
 for r in (7,11,13,17,19,23,29,31,37,41,43):
  print('3 5',r, threshold((3,5,r),False),threshold((3,5,r)))
 # For k<=195 mass alone forces W=(3,5,7); at 196..207 W=(3,5,11) needs 103 not dividing M (threshold 208), and every
 # other W has sum <= that of (3,5,13). These need only z > 10^20, which holds for every k (checked below).
 assert threshold((3,5,11))==208
 assert threshold((3,7,11))==409
 # 196..207 with W other than {3,5,7} and (3,5,11): every such W has sum <= that of (3,5,13), generic threshold 227
 g=threshold((3,5,13),False);print('generic threshold (3, 5, 13):',g);assert g>=208
 # for k < 140 only z > 10^20 is known (C3: k >= 56, N = A > M > 10^80, z >= N^(1/4)); the thresholds are unchanged
 # at that slack
 want={((3,5,7),True):138,((3,5,11),False):196,((3,5,11),True):208,((3,5,13),False):227,
       ((3,7,11),False):389,((3,7,11),True):409,((3,7,13),False):482}
 for (W,fb),v in want.items():
  assert threshold(W,fb)==v and threshold(W,fb,10**20)==v,(W,fb)
 print('thresholds at slack 10^-40 and 10^-20:',' '.join('%s%s:%d'%(''.join(map(str,W)),'*' if fb else '',v) for (W,fb),v in want.items()))
 t=F(1,3)+F(1,7)+F(1,13)+F(1,S)
 assert F(1+sum((S+p-1)//p for p in pr[:411]),S)<t+1/t
 assert prod(pr[:400])>4*10**1080
 assert prod(pr[:196])>4*1000**3*10**360
 # For k<=399 q3<1000 since t<=1/3+1/5+1/1000+eps otherwise
 t=F(1,3)+F(1,5)+F(1,1000)+F(1,S)
 assert F(1+sum((S+p-1)//p for p in pr[:402]),S)<t+1/t
 assert 71*10**360+105<B[148]
 # Upper band if no 139-element near miss
 assert F(H[140],S)-F(105,71)+F(1,S)<F(27,10000)
 assert F(H[137],S)+F(3,3000)<F(105,71)-F(1,S)
 assert B[138]*3**9*(2**105)**2 < 10**410
 # the factor 3^9: with x_i = p_i/e_i (p_i the i-th prime of P, e_i the i-th eligible prime, p_138 < 3000),
 # sum_{i<=140} (1/e_i - 1/p_i) <= H_140 - Sum_P < beta, and (x_i - 1)/3000 <= 1/e_i - 1/p_i for i <= 138, so
 # sum (x_i - 1) < 3000 beta <= 8.1 and prod x_i <= e^8.1 < 3^9 (e < 3).
 beta=F(H[140],S)-F(105,71)+F(1,S)
 assert beta<F(27,10000) and 3000*beta<=F(81,10)
 # second route: log(p/e_i) <= lam (1/e_i - 1/p) for eligible e_i < p < 3000, i <= 138; prod x_i <= e^(lam beta) < 47
 from math import log,exp
 lam=max(log(q/P[i])/(F(1,P[i])-F(1,q)) for i in range(138) for q in P if P[i]<q<3000)
 assert 1464<lam<1465 and float(beta)<0.0026196 and exp(1465*0.0026196)<47<3**9
 print('3^9 step: beta = %.7f, 3000 beta = %.4f, lambda = %.2f, e^(lambda beta) = %.2f'%(float(beta),float(3000*beta),lam,exp(lam*float(beta))))
 print('height comparisons passed',flush=True)
if __name__=='__main__':
 mass()
 run(10**410,140)
 run(71*10**360+105,147)
