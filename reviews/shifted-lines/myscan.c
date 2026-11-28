// Independent: nontrivial (no p^p | n) n<=N with 0<|n'-n|<=C
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int a,char**v){uint32_t N=atol(v[1]);long C=atol(v[2]);
 uint32_t*s=malloc(4ul*(N+1)); for(uint64_t i=0;i<=N;i++)s[i]=0;
 for(uint64_t i=2;i<=N;i++) if(!s[i]) for(uint64_t j=i;j<=N;j+=i) if(!s[j]) s[j]=i;
 for(uint32_t n=1;n<=N;n++){ uint64_t m=n; __int128 L=0; int triv=0; // n' = sum e*n/p
   __int128 d=0;
   while(m>1){uint32_t p=s[m];int e=0;while(m%p==0){m/=p;e++;} if(e>=p)triv=1; d+=(__int128)e*(n/p);}
   long diff=(long)(d-(__int128)n);
   if(!triv && diff!=0 && diff>=-C && diff<=C) printf("%u %ld\n",n,diff);}
 return 0;}
