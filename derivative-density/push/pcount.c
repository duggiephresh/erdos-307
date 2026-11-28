// push/pcount.c : segmented count to X (<= ~2e9) of
//   P(X) = #{n<=X : n' prime}  (n' prime forces n squarefree composite)
//   S(X) = #{n<=X : n, n' squarefree}? -- not here (see ../extend); we count P and the
//   peeled Hardy-Littlewood prediction H(X) = sum S(m)/log n', with S(m) truncated:
//   l | m exact, l | m' tested for l <= 97 only, times tail factor TAU (passed as argv[2]).
// usage: pcount X TAU
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static u64 mulmod(u64 a,u64 b,u64 m){ return (u64)((u128)a*b%m); }
static u64 powmod(u64 a,u64 e,u64 m){u64 r=1;a%=m;while(e){if(e&1)r=mulmod(r,a,m);a=mulmod(a,a,m);e>>=1;}return r;}
static int mr(u64 n){
  if(n<2) return 0;
  static const u64 sp[]={2,3,5,7,11,13,17,19,23,29,31,37};
  for(int i=0;i<12;i++){ if(n==sp[i]) return 1; if(n%sp[i]==0) return 0; }
  u64 d=n-1; int s=0; while(!(d&1)){d>>=1;s++;}
  static const u64 B[]={2,325,9375,28178,450775,9780504,1795265022};
  for(int i=0;i<7;i++){ u64 a=B[i]%n; if(!a) continue; u64 x=powmod(a,d,n); if(x==1||x==n-1) continue;
    int ok=0; for(int r=1;r<s;r++){ x=mulmod(x,x,n); if(x==n-1){ok=1;break;} } if(!ok) return 0; }
  return 1;
}
static const double C2 = 0.66016181584686957;
int main(int argc,char**argv){
  u64 X=(u64)atof(argv[1]); double TAU=atof(argv[2]);
  u64 R=(u64)sqrt((double)X)+2;
  char *isc=calloc(R+1,1); u64 *pr=malloc(sizeof(u64)*R); int np=0;
  for(u64 i=2;i<=R;i++) if(!isc[i]){ pr[np++]=i; for(u64 j=i*i;j<=R;j+=i) isc[j]=1; }
  const u64 SEG=1<<24;
  u64 *rem=malloc(8*SEG), *acc=malloc(8*SEG), *lp=malloc(8*SEG); char *bad=malloc(SEG); double *fp=malloc(8*SEG);
  int *om=malloc(sizeof(int)*SEG);
  int smallp[25]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97};
  u64 P=0,Pev=0; double H=0, LI=0;
  u64 cps[]={1000000ULL,10000000ULL,100000000ULL,300000000ULL,1000000000ULL,2000000000ULL}; int ci=0;
  for(u64 lo=2; lo<=X; lo+=SEG){
    u64 hi=lo+SEG; if(hi>X+1) hi=X+1; u64 len=hi-lo;
    for(u64 i=0;i<len;i++){ rem[i]=lo+i; acc[i]=0; lp[i]=1; bad[i]=0; fp[i]=1.0; om[i]=0; }
    for(int k=0;k<np;k++){ u64 p=pr[k]; if(p*p>hi) break;   // primes up to sqrt(hi)
      u64 st=((lo+p-1)/p)*p;
      double f=(p>2)?(double)(p-1)/(p-2):1.0;
      for(u64 n=st;n<hi;n+=p){ u64 i=n-lo; if(bad[i]) continue; rem[i]/=p; if(rem[i]%p==0){bad[i]=1;continue;}
        acc[i]+=n/p; lp[i]=p; fp[i]*=f; om[i]++; }
    }
    for(u64 i=0;i<len;i++){
      u64 n=lo+i;
      if(bad[i]) goto cp;
      u64 Pp; double fm;
      if(rem[i]>1){ Pp=rem[i]; acc[i]+=n/Pp; om[i]++; fm=fp[i]; }  // big prime P+ ; fp has only m's primes
      else { Pp=lp[i]; fm=fp[i]/((Pp>2)?(double)(Pp-1)/(Pp-2):1.0); }
      if(om[i]<2) goto cp;
      { u64 d=acc[i]; u64 m=n/Pp; u64 mp=(d-m)/Pp;
        // HL weight
        int two=((m&1)==0)||((mp&1)==0);
        if(two){ double w=2*C2*fm;
          for(int j=1;j<25;j++){ u64 l=smallp[j]; if(mp%l==0 && m%l!=0) w*=(double)(l-1)/(l-2); }
          H+=TAU*w/log((double)d); }
        if((d&1) && d%3 && d%5 && d%7 ? mr(d) : (d==3||d==5||d==7)){ P++; if(!(n&1)) Pev++; }
      }
      cp:
      LI += 1.0/log((double)n);
      if(ci<6 && n==cps[ci]){
        printf("X=%llu P=%llu Peven=%llu H=%.1f  X/logX=%.1f  sum1/logn=%.1f  P/(X/logX)=%.6f P/H=%.6f\n",
          n,P,Pev,H,(double)n/log((double)n),LI,P/((double)n/log((double)n)),P/H); fflush(stdout); ci++; }
    }
  }
  return 0;
}
