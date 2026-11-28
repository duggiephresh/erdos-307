// Brute force (independent of maxprime.c): enumerate U = {2} u (odd primes <= X) \ O
// over all omitted sets O with sum_{O} 1/p < slack, slack = T(all) - TGT  (i.e. T(U) > TGT),
// then test (N/l | l) = 1 for every odd l in U directly (product mod l, Euler criterion).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int ps[200], n; static long double slack; static int omit[200];
static long long cand = 0, surv = 0, border = 0;
static long long pw(long long a, long long e, long long m){long long r=1;a%=m;while(e){if(e&1)r=r*a%m;a=a*a%m;e>>=1;}return r;}
static void check(void){
  cand++;
  for (int l = 0; l < n; l++) if (!omit[l]) {
    long long L = ps[l], prod = 2 % L;
    for (int i = 0; i < n; i++) if (i != l && !omit[i]) prod = prod * ps[i] % L;
    if (pw(prod, (L-1)/2, L) != 1) return;
  }
  surv++; printf("SURV 2"); for (int i=0;i<n;i++) if(!omit[i]) printf(" %d", ps[i]); printf("\n");
}
static void rec(int i, long double used){
  if (i == n) { check(); return; }
  rec(i+1, used);                       // keep ps[i]
  long double u2 = used + 1.0L/ps[i];   // omit ps[i]
  if (fabsl(u2 - slack) < 1e-15L) border++;
  if (u2 < slack) { omit[i]=1; rec(i+1, u2); omit[i]=0; }
}
int main(int c, char**v){
  int X = atoi(v[1]); long double TGT = strtold(v[2], 0);
  for (int p=3;p<=X;p++){int ok=1;for(int d=2;d*d<=p;d++) if(p%d==0){ok=0;break;} if(ok) ps[n++]=p;}
  long double T = 0.5L; for (int i=0;i<n;i++) T += 1.0L/ps[i];
  slack = T - TGT; if (slack <= 0) { printf("X=%d TGT=%Lg candidates=0 survivors=0\n", X, TGT); return 0; }
  // omit in order of largest primes first is irrelevant for correctness; recursion is over all i
  rec(0, 0);
  printf("X=%d TGT=%Lg candidates=%lld survivors=%lld borderline=%lld\n", X, TGT, cand, surv, border);
}
