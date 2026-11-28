// sym.c: conjugation-symmetric solutions Q = conj(P) of the #307 analogue over O = Z[th], th^2 = t th - n.
// S_Q = conj(S_P) so S_P S_Q = |S_P|^2; with P = P0 u {pi} the condition is A_P = eps*conj(M_P), eps = +-1:
//   A0 pi + M0 = eps conj(M0) conj(pi)  ==>  pi = -(M0 conj(A0) + eps conj(M0)^2) / R ,  R = N(A0) - N(M0) in Z.
// P0: s distinct split prime ideals, no two conjugate; each ideal: one of its 2 generators x 2 signs; global sign fixed.
// usage: sym t n absdisc B smin smax
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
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
static void pr(G x){ printf("[%lld,%lld]", (ll)x.a, (ll)x.b); }
#define MAXK 400
static G pp[MAXK]; static ll ppN[MAXK]; static int KP=0;
static int isp64(ll n){ if(n<2) return 0; for(ll d=2;d*d<=n;d++) if(n%d==0) return 0; return 1; }
int main(int argc,char**argv){
  T_=atoll(argv[1]); N_=atoll(argv[2]); double absd=atof(argv[3]); ll B=atoll(argv[4]); int smin=atoi(argv[5]), smax=atoi(argv[6]);
  for(ll p=2;p<=B;p++) if(isp64(p)){ int roots=0; for(ll z=0;z<p;z++) if((((z*z-T_*z+N_)%p)+p)%p==0) roots++;
    if(roots!=2) continue; int found=0; ll RB=(ll)sqrt(4.0*p/(4.0*N_-T_*T_))+2, RA=(ll)(2*sqrt((double)p))+2+RB;
    for(ll b=1;b<=RB&&!found;b++) for(ll a=-RA;a<=RA&&!found;a++){ G x={a,b}; if(nrm(x)==p){ pp[KP]=x; ppN[KP++]=p; found=1; } }
    if(!found){fprintf(stderr,"fail %lld\n",p);return 1;} }
  printf("# sym t=%lld n=%lld B=%lld split pairs=%d\n",T_,N_,B,KP);
  double cdens=sqrt(absd)/M_PI;
  for(int s=smin;s<=smax;s++){
    ull nb=0,nint=0,npr=0,nok=0; double E=0,EC=0; int c[16]; for(int i=0;i<s;i++) c[i]=i;
    ll nm=1LL<<(2*s-1);
    while(1){
      for(ll m=0;m<nm;m++){
        G E0[16]; double boost=1;
        for(int i=0;i<s;i++){ G x=pp[c[i]]; int bits = (i==0)? (int)(m&1) : (int)((m>>(2*i-1))&3); if(bits&1) x=cj(x); if(bits&2) x=neg(x); E0[i]=x; boost*=(double)ppN[c[i]]/(ppN[c[i]]-1); }
        nb++;
        G M0={1,0},A0={0,0}; for(int i=0;i<s;i++){ A0=add(mul(A0,E0[i]),M0); M0=mul(M0,E0[i]); }
        I R = nrm(A0)-nrm(M0); if(R==0) continue;
        G X = mul(M0,cj(A0)), Y = mul(cj(M0),cj(M0));
        for(int e=1;e>=-1;e-=2){
          G num = neg(add(X, e==1?Y:neg(Y)));
          double ar = dabs(R);
          double Npi = dabs(nrm(num))/(ar*ar); double rr = Npi>2.5? cdens/log(Npi):0; if(rr>1)rr=1; double rc=rr*boost; if(rc>1)rc=1;
          E += rr/ar; EC += rc/ar;
          if(num.a%R || num.b%R) continue;
          G pi={num.a/R,num.b/R}; nint++;
          I Np=nrm(pi); if(Np<2 || !isprime((U)Np)) continue; // split prime needed (rational inert primes are self-conjugate)
          npr++;
          int ok=1; for(int i=0;i<s&&ok;i++) if(eqpm(pi,E0[i])||eqpm(pi,cj(E0[i]))) ok=0;
          if(eqpm(pi,cj(pi))) ok=0;
          if(!ok) continue;
          nok++;
          printf("HIT s=%d e=%d P=",s,e); for(int i=0;i<s;i++) pr(E0[i]); pr(pi); printf(" Q="); for(int i=0;i<s;i++) pr(cj(E0[i])); pr(cj(pi)); printf(" Npi=%.0f\n",(double)Np);
        }
      }
      int i=s-1; while(i>=0&&c[i]==KP-s+i) i--; if(i<0) break; c[i]++; for(int j=i+1;j<s;j++) c[j]=c[j-1]+1;
    }
    printf("SYM s=%d (total primes %d) bases=%llu int=%llu prime=%llu ok=%llu | E=%.4f Eboost=%.4f\n",s,2*s+2,nb,nint,npr,nok,E,EC); fflush(stdout);
  }
  return 0; }
