// meet-in-middle exact-frame hash search. usage: mim primefile t n  (reads gen.py output)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64; typedef __int128 I; typedef unsigned __int128 U;
static u64 P, R; static int K; static long long A[64], B[64], NN[64];
static u64 mm(u64 a,u64 b){return (u64)((U)a*b%P);}
static u64 pw(u64 a,u64 e){u64 r=1;while(e){if(e&1)r=mm(r,a);a=mm(a,a);e>>=1;}return r;}
typedef struct {u64 key, code;} E;
static E *tab; static u64 cnt=0; static u64 inv1[64];
// code: bits 0..K-1 support, bits 32..32+K-1 sign(1=minus)
static void dfs(int i,u64 v,u64 sup,u64 sg){
  if(i==K){ if(sup){ tab[cnt].key=v; tab[cnt].code=sup|(sg<<32); cnt++; } return; }
  dfs(i+1,v,sup,sg);
  if(sup==0){ dfs(i+1,(v+inv1[i])%P,sup|1ULL<<i,sg); }
  else { dfs(i+1,(v+inv1[i])%P,sup|1ULL<<i,sg); dfs(i+1,(v+P-inv1[i])%P,sup|1ULL<<i,sg|1ULL<<i); }
}
static int cmp(const void*a,const void*b){u64 x=((E*)a)->key,y=((E*)b)->key;return x<y?-1:x>y;}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); long long t=atoll(argv[2]),n=atoll(argv[3]);
  fscanf(f,"%llu %llu %d",&P,&R,&K);
  for(int i=0;i<K;i++){fscanf(f,"%lld %lld %lld",&A[i],&B[i],&NN[i]);
    long long a=A[i],b=B[i]; // value a+b*th mod P
    u64 x=(u64)(((I)a%(I)P+P)%P); u64 y=(u64)(((I)b%(I)P+P)%P);
    u64 val=(x+mm(y,R))%P; if(!val){fprintf(stderr,"zero\n");return 1;} inv1[i]=pw(val,P-2);}
  u64 total=1; for(int i=0;i<K;i++) total*=3; total=(total-1)/2;
  fprintf(stderr,"K=%d entries=%llu\n",K,total);
  tab=malloc(sizeof(E)*total); dfs(0,0,0,0);
  fprintf(stderr,"built %llu\n",cnt);
  qsort(tab,cnt,sizeof(E),cmp);
  fprintf(stderr,"sorted\n");
  u64 nz=0,hits=0;
  for(u64 i=0;i<cnt;i++){
    u64 v=tab[i].key; if(!v) continue; nz++;
    u64 w=pw(v,P-2);
    for(int s=0;s<2;s++){
      u64 q=s?(P-w)%P:w;
      // binary search lower bound
      u64 lo=0,hi=cnt; while(lo<hi){u64 m=(lo+hi)/2; if(tab[m].key<q) lo=m+1; else hi=m;}
      for(u64 j=lo;j<cnt&&tab[j].key==q;j++){
        u64 sa=tab[i].code&0xffffffffULL, sb=tab[j].code&0xffffffffULL;
        if(sa&sb) continue;
        if(i>j) continue; // each unordered pair once
        hits++; printf("HIT %llx %llx %llx %llx\n",sa,tab[i].code>>32,sb,tab[j].code>>32); fflush(stdout);
      }
    }
  }
  fprintf(stderr,"done nonzero=%llu hits=%llu\n",nz,hits);
}
