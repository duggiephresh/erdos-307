/* Count squarefree N <= X with (N/l | l) = 1 for every odd prime l | N.
   Also: diagonal D(X) = sum mu^2(N) 2^{-omega_odd(N)}; consistency law check;
   pass rate conditional on type-consistency, by parity and omega_odd. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int jacobi(uint64_t a, uint64_t n){ int t=1; a%=n; while(a){ while(!(a&1)){a>>=1; uint64_t r=n&7; if(r==3||r==5)t=-t;} uint64_t tmp=a;a=n;n=tmp; if((a&3)==3&&(n&3)==3)t=-t; a%=n;} return n==1?t:0; }
int main(int argc,char**argv){
  uint64_t X=strtoull(argv[1],0,10);
  uint32_t *spf=calloc(X+1,4); if(!spf){fprintf(stderr,"mem\n");return 1;}
  for(uint64_t i=2;i<=X;i++) if(!spf[i]) for(uint64_t j=i;j<=X;j+=i) if(!spf[j]) spf[j]=i;
  uint64_t pass=0, sqf=0, cons=0, passodd=0, passeven=0, viol=0;
  double D=0, H=0; uint64_t next=1000;
  static uint64_t byw_cons[2][40], byw_pass[2][40];
  printf("X sqf S(X) D(X) S/D H(X) S/H pass_odd pass_even consistent law_violations\n");
  for(uint64_t N=1;N<=X;N++){
    uint64_t m=N, ps[32]; int k=0, sq=1;
    while(m>1){ uint64_t p=spf[m]; m/=p; if(m%p==0){sq=0;break;} ps[k++]=p; }
    if(sq){
      sqf++; int ev=(N%2==0); int wodd=k-ev; D+=1.0/(double)(1ULL<<wodd);
      int ok=1, a=0, b=0;
      for(int i=0;i<k;i++){ uint64_t l=ps[i]; if(l==2) continue;
        if(l%4==3)a++; if(l%8==3||l%8==5)b++;
        if(jacobi((N/l)%l,l)!=1) ok=0; }
      int law = ((a*(a-1)/2) + (ev?b:0))%2==0;
      if(law){ H+=2.0/(double)(1ULL<<wodd); } if(law){cons++; byw_cons[ev][wodd]++; }
      if(ok){ pass++; if(ev)passeven++; else passodd++; byw_pass[ev][wodd]++; if(!law) viol++; }
    }
    if(N==next||N==X){ printf("%llu %llu %llu %.1f %.6f %.1f %.6f %llu %llu %llu %llu\n",(unsigned long long)N,(unsigned long long)sqf,(unsigned long long)pass,D,pass/D,H,pass/H,(unsigned long long)passodd,(unsigned long long)passeven,(unsigned long long)cons,(unsigned long long)viol); fflush(stdout);
      if(N==next){ if(next*2==next*2) next = (next%10==0 && (next/ (next/10*10/10))) ? next : next; }
      uint64_t t=next; /* sequence 1,2,5 x 10^k */
      uint64_t p10=1; while(p10*10<=t) p10*=10; uint64_t lead=t/p10;
      next = lead==1? 2*p10 : lead==2? 5*p10 : 10*p10; }
  }
  printf("\nby parity(0=odd,1=even) and omega_odd w: consistent  pass  pass/consistent  2^-(w-1)\n");
  for(int e=0;e<2;e++) for(int w=0;w<12;w++) if(byw_cons[e][w]) printf("%d %d %llu %llu %.5f %.5f\n",e,w,(unsigned long long)byw_cons[e][w],(unsigned long long)byw_pass[e][w],(double)byw_pass[e][w]/byw_cons[e][w], w? 1.0/(1<<(w-1)) : 1.0);
  return 0; }
