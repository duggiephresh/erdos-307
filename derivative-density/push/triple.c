// push/triple.c : X <= 1e8 counts using an spf table.
//   S(X) = #{n<=X : n, n' squarefree}
//   T(X) = #{n<=X : n, n', n'' squarefree}
//   P(X) = #{n<=X : n' prime}, with the peeled Hardy-Littlewood prediction
//          H(X) = sum_{n=m*p sqfree composite, p=P+(n)} S(m)/log(n'),
//          S(m) = 2*C2 * 1[2 | m m'] * prod_{l | m m', l>2} (l-1)/(l-2).
//   local stats: P(l^2 | n'' | n,n' sqfree) for l=2,3,5,7.
// usage: triple X
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef unsigned long long u64;
static uint32_t *spf; static u64 YMAX;
static const double C2 = 0.66016181584686957;

// factor x (<= YMAX) ; returns number of distinct primes, sets *sqf
static int fac(u64 x, u64 *pr, int *sqf){
  int k=0; *sqf=1;
  while(x>1){ u64 p=spf[x]; int e=0; while(x%p==0){x/=p;e++;} if(e>1)*sqf=0; pr[k++]=p; }
  return k;
}
static int is_sqfree_big(u64 x){ // x may exceed YMAX
  if(x<=YMAX){ while(x>1){u64 p=spf[x]; x/=p; if(x%p==0) return 0;} return 1; }
  for(u64 p=2;p*p<=x;p++){ if(x%(p*p)==0) return 0; if(p*p*p>x) { /* remaining check */ } }
  return 1;
}
int main(int argc,char**argv){
  u64 X = (u64)atof(argv[1]);
  YMAX = 4*X + 100;
  spf = calloc(YMAX+1,sizeof(uint32_t));
  // spf sieve
  for(u64 i=2;i<=YMAX;i++) if(!spf[i]){ spf[i]=(uint32_t)i; if(i*i<=YMAX) for(u64 j=i*i;j<=YMAX;j+=i) if(!spf[j]) spf[j]=(uint32_t)i; }
  fprintf(stderr,"spf done\n");
  u64 S=0,T=0,P=0; double H=0; u64 nl2[8]={0},cnt_sq2=0;
  int L[4]={2,3,5,7};
  u64 next=100000;
  u64 pr[32], pr2[32], pr3[32];
  u64 Peven=0, Podd=0; u64 dev=0, dodd=0, dodd_we=0, dodd_4=0;
  for(u64 n=2;n<=X;n++){
    int sq; int k=fac(n,pr,&sq);
    if(sq){
      u64 d=0; for(int i=0;i<k;i++) d+=n/pr[i];
      if(k>=2){
        // prime test of d
        int isp = (d<=YMAX) ? (spf[d]==d) : 0;
        if(d>YMAX){ fprintf(stderr,"d>YMAX\n"); return 1; }
        if(isp){ P++; if(n%2==0) Peven++; else Podd++; }
        // HL weight
        u64 p=pr[k-1]; u64 m=n/p; u64 mp=(d-m)/p;
        int s2; int k2=fac(mp,pr2,&s2);
        int two=(m%2==0)||(mp%2==0);
        if(two){
          double w=2*C2;
          for(int i=0;i<k-1;i++) if(pr[i]>2) w*=(double)(pr[i]-1)/(pr[i]-2);
          for(int i=0;i<k2;i++) if(pr2[i]>2) w*=(double)(pr2[i]-1)/(pr2[i]-2);
          H+=w/log((double)d);
        }
      }
      int sqd; int kd = (d>1)?fac(d,pr3,&sqd):(sqd=1,0);
      if(sqd){
        S++;
        u64 dd=0; for(int i=0;i<kd;i++) dd+=d/pr3[i];
        if(d>1){ if(d%2==0) dev++; else { dodd++; if(kd%2==0) dodd_we++; if(dd%4==0) dodd_4++; } cnt_sq2++; for(int j=0;j<4;j++){u64 l2=(u64)L[j]*L[j]; if(dd%l2==0) nl2[j]++;} }
        if(d>1 && is_sqfree_big(dd)) T++;  // n prime: n″=0, excluded
      }
    }
    if(n==next||n==X){
      printf("X=%llu S=%llu T=%llu P=%llu Peven=%llu Podd=%llu H=%.1f | l2|n'' among n,n' sqfree (n'>1): %llu %llu %llu %llu of %llu | n'even %llu, n'odd %llu (omega even %llu, 4|n'' %llu)\n",
        n,S,T,P,Peven,Podd,H,nl2[0],nl2[1],nl2[2],nl2[3],cnt_sq2,dev,dodd,dodd_we,dodd_4);
      fflush(stdout); next = (next*10>X && next<X)? X : next*10;
    }
  }
  return 0;
}
