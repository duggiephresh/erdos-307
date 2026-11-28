import sys, itertools
from fractions import Fraction
def sizes(S, squares):
    out=[]
    for i,p in enumerate(S):
        for q in S[i:]:
            if p==q and not squares: continue
            out.append((p,q))
    return out
def solve(S, squares, limit=10**6):
    L=1
    for p in S: L*=p
    sz=sizes(S,squares)
    sz.sort(key=lambda t:-(L*L//(t[0]*t[1])))
    a=[L*L//(p*q) for p,q in sz]
    suf=[0]*(len(a)+1)
    for i in range(len(a)-1,-1,-1): suf[i]=suf[i+1]+a[i]
    sols=[]
    def dfs(i,rem,ch):
        if len(sols)>=limit: return
        if rem==0: sols.append(list(ch)); return
        if i==len(a) or suf[i]<rem: return
        if a[i]<=rem:
            ch.append(sz[i]); dfs(i+1,rem-a[i],ch); ch.pop()
        dfs(i+1,rem,ch)
    dfs(0,L*L,[])
    return L,sols
if __name__=="__main__":
    P=[2,3,5,7,11,13,17,19,23]
    for k in range(2,len(P)+1):
        for sq in (False,True):
            L,s=solve(P[:k],sq)
            # only those using all primes? count any
            print(k,P[k-1],"squares" if sq else "nosq",len(s),flush=True)
