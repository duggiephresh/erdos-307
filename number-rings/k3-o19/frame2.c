// frame.c -- independent frame search for Erdos-307 analogue over O = Z[th], th^2 = t*th - n.
// Base (P0,Q0) of s distinct prime ideals (norm <= B), each with sign +/-; one closer added per side.
// A0 p - u N0 q = -M0 ; -u M0 p + B0 q = -N0 ;  D = A0 B0 - M0 N0
// p = (-M0 B0 - u N0^2)/D , q = (-A0 N0 - u M0^2)/D .
// Symmetry: first base element in P0 with sign +  (P<->Q swap, global sign).  Both sides nonempty.
// usage: frame t n absdisc B smin smax
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef __int128 I; typedef unsigned __int128 U; typedef long long ll; typedef unsigned long long ull;
typedef struct { I a, b; } G;
static ll T_, N_;
static G mul(G x, G y) { G r; r.a = x.a*y.a - N_*x.b*y.b; r.b = x.a*y.b + x.b*y.a + T_*x.b*y.b; return r; }
static G add(G x, G y) { G r = {x.a+y.a, x.b+y.b}; return r; }
static G neg(G x) { G r = {-x.a, -x.b}; return r; }
static G cj(G x) { G r = {x.a + T_*x.b, -x.b}; return r; }
static I nrm(G x) { return x.a*x.a + T_*x.a*x.b + N_*x.b*x.b; }
static int eqpm(G x, G y) { return (x.a==y.a && x.b==y.b) || (x.a==-y.a && x.b==-y.b); }
static double dabs(I x){ return x<0? -(double)x : (double)x; }
static U mulmod(U a, U b, U m) {
  if (m < ((U)1<<63)) return (a*b)%m;
  U r = 0; a %= m; while (b) { if (b&1) { r += a; if (r >= m) r -= m; } a += a; if (a >= m) a -= m; b >>= 1; } return r; }
static U powmod(U a, U e, U m) { U r = 1; a %= m; while (e) { if (e&1) r = mulmod(r,a,m); a = mulmod(a,a,m); e >>= 1; } return r; }
static int isprime(U n) {
  if (n < 2) return 0; static const int sp[] = {2,3,5,7,11,13,17,19,23,29,31,37,41,43,47};
  for (int i=0;i<15;i++){ if (n==(U)sp[i]) return 1; if (n%sp[i]==0) return 0; }
  U d = n-1; int s=0; while(!(d&1)){d>>=1;s++;}
  for (int i=0;i<13;i++){ U x = powmod(sp[i], d, n); if (x==1||x==n-1) continue; int ok=0;
    for (int r=1;r<s;r++){ x=mulmod(x,x,n); if(x==n-1){ok=1;break;} } if(!ok) return 0; }
  return 1; }
static ull isqrt_u(U n){ ull r=(ull)sqrtl((long double)n); while((U)r*r>n) r--; while((U)(r+1)*(r+1)<=n) r++; return r; }
// element prime in O (class number 1): norm prime, or norm p^2 with p inert and x = +-p
static int elprime(G x) { I Nx = nrm(x); if (Nx < 2) return 0; if (isprime((U)Nx)) return 1;
  ull r = isqrt_u((U)Nx); if ((U)r*r != (U)Nx || !isprime(r)) return 0;
  if (x.b != 0) return 0; // +-p must be rational; a rational p of norm p^2 is prime iff p inert
  // p inert iff x^2 - t x + n has no root mod p (p odd); p=2 handled generically
  ll p = (ll)r; for (ll z=0; z<p; z++) if ((( (z*z - T_*z + N_) % p) + p) % p == 0) return 0; return 1; }
static int dvd(G num, G D, G *q) { G c = mul(num, cj(D)); I m = nrm(D); if (c.a % m || c.b % m) return 0; q->a = c.a/m; q->b = c.b/m; return 1; }
static void pr(G x){ printf("[%lld,%lld]", (ll)x.a, (ll)x.b); }
#define MAXK 400
static G pool[MAXK]; static ll poolN[MAXK]; static int K=0;
static int isp64(ll n){ if(n<2) return 0; for(ll d=2;d*d<=n;d++) if(n%d==0) return 0; return 1; }
int main(int argc, char **argv) {
  T_ = atoll(argv[1]); N_ = atoll(argv[2]); double absd = atof(argv[3]); ll B = atoll(argv[4]); int smin = atoi(argv[5]), smax = atoi(argv[6]);
  // prime ideals of norm <= B, one generator each (up to sign)
  for (ll p = 2; p <= B; p++) if (isp64(p)) {
    int roots=0; for (ll z=0; z<p; z++) if ((((z*z - T_*z + N_) % p)+p)%p==0) roots++;
    if (roots==0) { if (p*p <= B) { pool[K]=(G){p,0}; poolN[K++]=p*p; } continue; }
    // find generators of norm p
    int found=0; G gs[2]; ll RB=(ll)sqrt(4.0*p/(4.0*N_-T_*T_))+2, RA=(ll)(2*sqrt((double)p))+2+RB;
    for (ll b=0;b<=RB && found<2;b++) for (ll a=-RA;a<=RA && found<2;a++){ G x={a,b}; if(nrm(x)!=p) continue; if(b==0&&a<0) continue;
      int dup=0; for(int i=0;i<found;i++) if(eqpm(gs[i],x)) dup=1; if(!dup) gs[found++]=x; }
    int need = (roots==1)?1:2; if (found<need){fprintf(stderr,"gen fail p=%lld\n",p); return 1;}
    for (int i=0;i<need;i++){ pool[K]=gs[i]; poolN[K++]=p; }
  }
  // sort by norm
  for(int i=1;i<K;i++){G g=pool[i]; ll v=poolN[i]; int j=i-1; while(j>=0&&poolN[j]>v){pool[j+1]=pool[j];poolN[j+1]=poolN[j];j--;} pool[j+1]=g;poolN[j+1]=v;}
  fprintf(stderr,"t=%lld n=%lld B=%lld K=%d\n",T_,N_,B,K);
  printf("# t=%lld n=%lld B=%lld K=%d pool:",T_,N_,B,K); for(int i=0;i<K;i++){pr(pool[i]);printf("N%lld ",poolN[i]);} printf("\n");
  double cdens = sqrt(absd)/M_PI;
  for (int s = smin; s <= smax; s++) {
    ull nb=0, nD=0, nint1=0, nint2=0, nprime1=0, nprime2=0, ndist=0;
    ull D2=0, D3=0, NDle[6]={0}; double sumInv=0, Eint=0, Ehit=0, sumInvD2=0, EhitU=0, sumInvU=0, EhitC=0; double expk[40]={0}, expkc[40]={0}; ull obsk[40]={0}, obskc[40]={0}, nblk=0;
    // D-norm histogram buckets: 1, <=4, <=9, <=25, <=100
    int c[16]; for(int i=0;i<s;i++) c[i]=i;
    int nm = 1<<(s-1);
    while (1) {
      for (int am = 0; am < nm; am++) {          // assignment: bit i (i>=1) => element i in Q; element 0 in P
        for (int sm = 0; sm < nm; sm++) {        // sign: bit i (i>=1) => negate element i
          G E[16]; int inQ[16]; int na=0, nq=0;
          for (int i=0;i<s;i++){ G x=pool[c[i]]; if(i>0 && (sm>>(i-1))&1) x=neg(x); E[i]=x; inQ[i]= i>0 && ((am>>(i-1))&1); if(inQ[i]) nq++; else na++; }
          if (nq==0) continue;
          nb++;
          G M0={1,0}, A0={0,0}, N0={1,0}, B0={0,0};
          for (int i=0;i<s;i++){ if(!inQ[i]){ A0 = add(mul(A0,E[i]), M0); M0 = mul(M0,E[i]); } else { B0 = add(mul(B0,E[i]), N0); N0 = mul(N0,E[i]); } }
          G D = add(mul(A0,B0), neg(mul(M0,N0)));
          I ND = nrm(D); if (ND==0) continue;
          nD++;
          if (D.a%2==0 && D.b%2==0) D2++; if (D.a%3==0 && D.b%3==0) D3++;
          if (ND==1) NDle[0]++; else if (ND<=4) NDle[1]++; else if (ND<=9) NDle[2]++; else if (ND<=25) NDle[3]++; else if (ND<=100) NDle[4]++; else NDle[5]++;
          double boost=1; for(int i=0;i<s;i++){ ll Ni=(ll)nrm(E[i]); boost*= (double)Ni/(Ni-1); }
          int kk=(int)floor(log10((double)ND)); int blk=0; { G qq; for(int i=0;i<s;i++) if(dvd(D,E[i],&qq)) {blk=1;break;} } if(blk) nblk++;
          G MB = mul(M0,B0), N2 = mul(N0,N0), AN = mul(A0,N0), M2 = mul(M0,M0);
          for (int u = 1; u >= -1; u -= 2) {
            G pn = neg(add(MB, u==1?N2:neg(N2)));
            G qn = neg(add(AN, u==1?M2:neg(M2)));
            double inv = 1.0/(double)ND; sumInv += inv;
            double Np = dabs(nrm(pn))/(double)ND, Nq = dabs(nrm(qn))/(double)ND;
            double rp = Np>2.5? cdens/log(Np):1, rq = Nq>2.5? cdens/log(Nq):1; if(rp>1)rp=1; if(rq>1)rq=1;
            if (Np < 1.5 || Nq < 1.5) { rp = 0; }
            Ehit += inv*rp*rq; if(!blk){ EhitU += inv*rp*rq; sumInvU += inv; double a=rp*boost, b=rq*boost; if(a>1)a=1; if(b>1)b=1; EhitC += inv*a*b; }
            G p, q;
            expk[kk]+=inv; if(!blk) expkc[kk]+=inv;
            if (!dvd(pn, D, &p)) continue;
            nint1++; obsk[kk]++; if(!blk) obskc[kk]++;
            if (!dvd(qn, D, &q)) continue;
            nint2++;
            int pp = elprime(p), qq = elprime(q);
            if (!(pp||qq)) continue;
            nprime1++;
            if (!(pp&&qq)) continue;
            nprime2++;
            int ok = !eqpm(p,q); for (int i=0;i<s&&ok;i++) if (eqpm(p,E[i])||eqpm(q,E[i])) ok=0;
            if (!ok) continue;
            ndist++;
            printf("HIT s=%d u=%d P=",s,u); for(int i=0;i<s;i++) if(!inQ[i]) pr(E[i]); pr(p); printf(" Q="); for(int i=0;i<s;i++) if(inQ[i]) pr(E[i]); pr(q); printf("\n");
          }
        }
      }
      int i=s-1; while(i>=0 && c[i]==K-s+i) i--; if(i<0) break; c[i]++; for(int j=i+1;j<s;j++) c[j]=c[j-1]+1;
    }
    printf("FUNNEL s=%d bases=%llu Dnz=%llu int1=%llu int2=%llu prime1=%llu prime2=%llu distinct=%llu | sum1/ND(per closer-pair)=%.2f Ehit=%.4f sum1/ND_unblk=%.2f EhitU=%.4f EhitC=%.4f | D:2|D=%llu 3|D=%llu ND=1:%llu <=4:%llu <=9:%llu <=25:%llu <=100:%llu >100:%llu\n",
      s,nb,nD,nint1,nint2,nprime1,nprime2,ndist,sumInv,Ehit,sumInvU,EhitU,EhitC,D2,D3,NDle[0],NDle[1],NDle[2],NDle[3],NDle[4],NDle[5]);
    printf("  blocked(base prime | D)=%llu\n  log10ND: exp_all/obs_all | exp_unblocked/obs_unblocked\n",nblk);
    for(int k=0;k<40;k++) if(expk[k]>0||obsk[k]) printf("   %2d: %9.3f %5llu | %9.3f %5llu\n",k,expk[k],obsk[k],expkc[k],obskc[k]);
    fflush(stdout);
  }
  return 0;
}
