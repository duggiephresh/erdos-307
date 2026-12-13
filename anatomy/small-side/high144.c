// Bound 139-element reciprocal sums immediately below 105/71.
// All stored reciprocals are rounded down in units of 2^-104.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef __int128 I;
typedef unsigned long long U;
#define S (((I)1)<<104)
#define MAXP 3000
static int p[MAXP],sel[139],n,parts,me;
static I w[MAXP],pref[MAXP+1],target;
static U nodes,leaves,hard,split;
static void report(int k,U x){
    hard++; printf("CHECK %d %llu",k,x);
    for(int j=0;j<k;j++)printf(" %d",sel[j]);
    puts("");
}
static void search(int i,int k,I t){
    if(k==131 && (split++%parts)!=me)return;
    nodes++;
    int need=138-k;
    for(int j=i;j+need<=n;j++){
        // maximal remaining sum includes the next need primes and a copy of the last
        if(pref[j+need]-pref[j]+w[j+need-1]+1000<t)return;
        I r=t-w[j];
        if(r<0)continue;
        sel[k]=p[j];
        if(need>1){ search(j+1,k+1,r);continue; }
        leaves++;
        // |r - S/x| <= 141 if 0 < deficit < 2^-104
        if(r<=((I)1<<65)){report(138,0);continue;}
        // Find smallest x with x*(r+141)>=S. Use floating estimate then exact repair.
        U x=(U)((double)S/(double)(r+141));
        while((I)x*(r+141)<S)x++;
        while(x>1 && (I)(x-1)*(r+141)>=S)x--;
        if(x<=p[j])x=p[j]+1;
        if((I)x*(r-141)<=S)report(138,x);
    }
}
int main(int argc,char**argv){
  parts=atoi(argv[1]);me=atoi(argv[2]);
  for(int i=2;i<=MAXP;i++){
    if(i==3||i==5||i==7||i==71)continue;
    int ok=1;for(int j=2;j*j<=i;j++)if(!(i%j))ok=0;
    if(ok){p[n]=i;w[n]=S/i;pref[n+1]=pref[n]+w[n];n++;}
  }
  target=S*105/71;
  if(argc>3)target=pref[138]+S/853;
  if(target-pref[137]-1000<=2*S/MAXP)return 2;
  search(0,0,target);
  printf("DONE %d nodes %llu leaves %llu checks %llu\n",me,nodes,leaves,hard);
}
