// Exact scan: all n <= N with 0 < |n' - n| <= C that are NOT trivial
// (trivial: n = p^p r with r' = c/p^p). Output "n c".  Also counts trivial per c.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static uint32_t *spf;
static uint64_t der(uint64_t m){ uint64_t d=0,b=1; while(m>1){uint32_t p=spf[m]; m/=p; d=d*p+b; b*=p;} return d; }
int main(int argc,char**argv){
  uint32_t N=atol(argv[1]); long C=atol(argv[2]);
  spf=calloc(N+1,4);
  for(uint32_t i=2;i<=N;i++) if(!spf[i]){ for(uint64_t j=i;j<=N;j+=i) if(!spf[j]) spf[j]=i; }
  long pp[4]={4,27,3125,823543};
  static long ntriv[601];
  for(uint32_t n=1;n<=N;n++){
    long diff=(long)((int64_t)der(n)-(int64_t)n);
    if(diff==0 || diff<-C || diff>C) continue;
    int triv=0;
    for(int k=0;k<4;k++){ long q=pp[k]; if(diff%q==0 && n%q==0 && diff>0 && (long)der(n/q)==diff/q){triv=1;break;} }
    if(triv){ ntriv[diff+C]++; continue; }
    printf("%u %ld\n",n,diff);
  }
  for(long c=-C;c<=C;c++) if(ntriv[c+C]) fprintf(stderr,"trivial c=%ld count=%ld\n",c,ntriv[c+C]);
  return 0;
}
