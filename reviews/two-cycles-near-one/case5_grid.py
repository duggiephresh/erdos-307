# Exponent-level check of Case 5' of Theorem S''' (NEAR_ONE.md, section 6): over the forced band
# mu>=(1-eps)alpha, alpha>=(1-eps)mu, both in (l0,14], check smoothness, size, savings.
import itertools
eta=1/22
for c in [0.8,0.9,0.95,0.99,0.999]:
    xi=(1-c)/8; eps=xi; nu=xi/4; l0=1/(2*c)
    worst_margin=9; worst_size=9; worst_sav=9
    N=700
    for i in range(N+1):
        al=l0+1e-9+(14-l0)*i/N
        for j in range(41):
            # mu across the allowed band
            lo=max(l0+1e-9,(1-eps)*al); hi=min(14,al/(1-eps))
            mu=lo+(hi-lo)*j/40
            if al<(1-eps)*mu-1e-12: continue
            d=c-1/(2*al); e=c-1/(2*mu); m=min(al,mu)
            marg=(1-eps)*m-(d+e)                 # need >0 : T <= P_k^{1-eps}, R_k^{1-eps}
            size=min(al,mu)-2*eta*max(2*d+e,d+2*e)  # need >0 : D2^{2eta}<=P_k, E2^{2eta}<=R_k
            s1=1/(2*al)+(1-nu)*d; s2=1/(2*mu)+(1-nu)*e
            worst_margin=min(worst_margin,marg); worst_size=min(worst_size,size); worst_sav=min(worst_sav,s1,s2)
    print(f"c={c}: min smooth margin={worst_margin:.5f} (claimed >= 14xi={14*xi:.5f}), min size margin={worst_size:.3f}, min saving={worst_sav:.5f} (c(1-nu)={c*(1-nu):.5f})")
