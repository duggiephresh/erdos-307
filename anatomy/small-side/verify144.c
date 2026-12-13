// Second traversal using 62-bit fixed-point upper weights.
// Checks the real target and a nearby planted example in the same traversal.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
typedef uint64_t U;
#define S (UINT64_C(1)<<62)
static int p[3001],n,used[138];
static U h[3001],v[3001],goal,plant,rows,emitted,recovered;
static int parts,job;
static U splitno;
static void show(U t, U u,U x) {
    if(t==plant){
        if(x==2111 && used[137]==1801 && used[136]==811)recovered++;
        return;
    }
    emitted++;printf("E %llu %llu", (unsigned long long)u,(unsigned long long)x);
    for(int i=0;i<138;i++)printf(" %d",used[i]);
    puts("");
}
static inline void tail(U t,U u,int j) {
    // u is an upper approximation to first 138. Last scaled reciprocal
    // lies in [t-u-2,t-u+140] for the real target, with similar plant tolerance.
    if(u>t+142)return;
    U hi=t+142-u;
    if(!hi)return;
    U x=(S-1)/hi+1;
    if(x<=p[j])x=p[j]+1;
    if(u+2>=t || (__uint128_t)x*(t-u-2)<=S) show(t,u,x);
}
static void visit(int i,int k,U u){
    if(k==130 && (splitno++%parts)!=job)return;
    int need=138-k;
    if(u>plant+142)return;
    for(;i+need<=n;i++){
        if(u+(h[i+need]-h[i])+v[i+need-1]+2<goal)return;
        used[k]=p[i];
        if(need==1){
            rows++;
            tail(goal,u+v[i],i);
            tail(plant,u+v[i],i);
        }else visit(i+1,k+1,u+v[i]);
    }
}
int main(int argc,char **argv){
    parts=atoi(argv[1]);job=atoi(argv[2]);
    int mark[3001]={0};
    for(int i=2;i<=3000;i++)if(!mark[i]){
        for(int j=i+i;j<=3000;j+=i)mark[j]=1;
        if(105%i==0 || i==71)continue;
        p[n]=i;v[n]=(S-1)/i+1;h[n+1]=h[n]+v[n];n++;
    }
    goal=(U)((__uint128_t)105*S/71);
    plant=h[137]+S/1801+S/2111;
    if(plant<goal||p[136]!=811)return 2;
    visit(0,0,0);
    printf("DONE %d rows %llu flags %llu plants %llu\n",job,(unsigned long long)rows,(unsigned long long)emitted,(unsigned long long)recovered);
}
