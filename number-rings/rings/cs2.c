// cs2.c : Erdos-307 analogue in O = Z[th], th^2 = t*th - n (class number 1), FREE associates.
// Forced-P search: enumerate Q (k primes of norm <= B, unit pattern with first unit = 1),
// numerator nQ must be a squarefree product of primes of norm <= PB  -> P forced;
// unit of each P-term forced mod pi (unique unless pi | (u - u')), then exact check.
// usage: cs2 t n B PB k rank nproc
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef __int128 I; typedef long long ll; typedef unsigned long long ull;
typedef struct { I a, b; } G;
static ll T_, N_;
static G mul(G x, G y) { G r; r.a = x.a * y.a - N_ * x.b * y.b; r.b = x.a * y.b + x.b * y.a + T_ * x.b * y.b; return r; }
static G add(G x, G y) { G r = {x.a + y.a, x.b + y.b}; return r; }
static G sub(G x, G y) { G r = {x.a - y.a, x.b - y.b}; return r; }
static G cj(G x) { G r = {x.a + T_ * x.b, -x.b}; return r; }
static I nrm(G x) { return x.a * x.a + T_ * x.a * x.b + N_ * x.b * x.b; }
static int eq(G x, G y) { return x.a == y.a && x.b == y.b; }
static int dvd(G y, G x, G *q) { G c = mul(x, cj(y)); I m = nrm(y); if (c.a % m || c.b % m) return 0; if (q) { q->a = c.a / m; q->b = c.b / m; } return 1; }
static G U[8]; static int nu = 0;
static int isp(ll n) { if (n < 2) return 0; for (ll d = 2; d * d <= n; d++) if (n % d == 0) return 0; return 1; }
static G canon(G x) { G best = x; for (int i = 0; i < nu; i++) { G y = mul(x, U[i]); if (y.a > best.a || (y.a == best.a && y.b > best.b)) best = y; } return best; }
// prime tables
#define MAXR 200000
static ll rp[MAXR]; static int nrp = 0; static int inert[MAXR]; static G above[MAXR][2]; static int nab[MAXR];
static G *pool; static ll *poolN; static int npool = 0;
static int idx_of(ll p) { int lo = 0, hi = nrp - 1; while (lo <= hi) { int m = (lo + hi) / 2; if (rp[m] == p) return m; if (rp[m] < p) lo = m + 1; else hi = m - 1; } return -1; }
int main(int argc, char **argv) {
  if (argc < 8) { fprintf(stderr, "usage\n"); return 1; }
  T_ = atoll(argv[1]); N_ = atoll(argv[2]); ll B = atoll(argv[3]), PB = atoll(argv[4]); int K = atoi(argv[5]), RANK = atoi(argv[6]), NP = atoi(argv[7]);
  for (int a = -1; a <= 1; a++) for (int b = -1; b <= 1; b++) { G x = {a, b}; if (nrm(x) == 1) U[nu++] = x; }
  // rational primes <= PB
  for (ll p = 2; p <= PB; p++) if (isp(p)) { rp[nrp] = p; inert[nrp] = 1; nab[nrp] = 0; nrp++; }
  double dd = N_ - T_ * T_ / 4.0; ll RB = (ll)sqrt(PB / dd) + 2, RA = (ll)(2 * sqrt((double)PB)) + 2 + RB;
  for (ll b = -RB; b <= RB; b++) for (ll a = -RA; a <= RA; a++) {
    G x = {a, b}; I Nx = nrm(x); if (Nx < 2 || Nx > PB) continue;
    if (isp((ll)Nx)) { int j = idx_of((ll)Nx); inert[j] = 0; G c = canon(x); if (!eq(c, x)) continue;
      int dup = 0; for (int q = 0; q < nab[j]; q++) if (eq(above[j][q], c)) dup = 1; if (!dup) above[j][nab[j]++] = c; }
  }
  for (int j = 0; j < nrp; j++) if (inert[j]) { G x = {rp[j], 0}; above[j][0] = canon(x); nab[j] = 1; }
  // pool: primes of norm <= B, sorted by norm
  pool = malloc(sizeof(G) * 100000); poolN = malloc(sizeof(ll) * 100000);
  for (int j = 0; j < nrp; j++) for (int q = 0; q < nab[j]; q++) { ll Np = inert[j] ? rp[j] * rp[j] : rp[j]; if (Np <= B) { pool[npool] = above[j][q]; poolN[npool++] = Np; } }
  // sort pool by norm (insertion)
  for (int i = 1; i < npool; i++) { G g = pool[i]; ll v = poolN[i]; int j = i - 1; while (j >= 0 && poolN[j] > v) { pool[j + 1] = pool[j]; poolN[j + 1] = poolN[j]; j--; } pool[j + 1] = g; poolN[j + 1] = v; }
  fprintf(stderr, "t=%lld n=%lld units=%d pool=%d\n", T_, N_, nu, npool);
  int c[16]; for (int i = 0; i < K; i++) c[i] = i;
  ull cntQ = 0, cntS = 0, hits = 0, cntU = 0; double sumE = 0, disc = 4.0 * N_ - (double)T_ * T_; ll iter = 0;
  int npat = 1; for (int i = 1; i < K; i++) npat *= nu;
  while (1) {
    if ((iter++ % NP) == RANK) {
      G Qs[16]; for (int i = 0; i < K; i++) Qs[i] = pool[c[i]];
      G pre[17], suf[17]; pre[0] = (G){1, 0}; for (int i = 0; i < K; i++) pre[i + 1] = mul(pre[i], Qs[i]);
      suf[K] = (G){1, 0}; for (int i = K - 1; i >= 0; i--) suf[i] = mul(suf[i + 1], Qs[i]);
      G MQ = pre[K]; G cof[16]; for (int i = 0; i < K; i++) cof[i] = mul(pre[i], suf[i + 1]);
      for (int pat = 0; pat < npat; pat++) {
        cntQ++;
        G nQ = cof[0]; int pp = pat; for (int i = 1; i < K; i++) { nQ = add(nQ, mul(U[pp % nu], cof[i])); pp /= nu; }
        I Nn = nrm(nQ); if (Nn < 2) continue;
        // trial factor norm
        ull rem = (ull)Nn; if ((I)rem != Nn) continue;
        G P[32]; int m = 0, bad = 0; G x = nQ;
        for (int j = 0; j < nrp && !bad; j++) {
          ll p = rp[j];
          if ((ull)p * (ull)p > rem) break;
          if (rem % p) continue;
          int e = 0; while (rem % p == 0) { rem /= p; e++; }
          for (int q = 0; q < nab[j]; q++) { G y; if (dvd(above[j][q], x, &y)) { x = y; if (dvd(above[j][q], x, 0)) { bad = 1; break; } if (m >= 32) { bad = 1; break; } P[m++] = above[j][q]; } }
        }
        if (bad) continue;
        if (rem > 1) { if ((ll)rem > PB) continue; int j = idx_of((ll)rem); if (j < 0) continue;
          int f = 0; for (int q = 0; q < nab[j]; q++) { G y; if (dvd(above[j][q], x, &y)) { x = y; P[m++] = above[j][q]; f = 1; break; } } if (!f) continue; }
        if (nrm(x) != 1 || m < 2) continue;  // x = unit u with nQ = u * MP
        cntS++;
        G u = x; G target = mul(MQ, cj(u));  // MQ / u
        G MP = {1, 0}; for (int i = 0; i < m; i++) MP = mul(MP, P[i]);
        { double pr = 1, mass = 0; for (int i = 0; i < m; i++) { double Np = (double)nrm(P[i]); pr *= (Np - 1 > nu ? nu / (Np - 1) : 1.0); mass += 1 / sqrt(Np); }
          double Rl = mass + sqrt((double)nrm(MQ) / (double)nrm(MP)); double nl = 3.14159265 * Rl * Rl * 2 / sqrt(disc); if (nl < 1) nl = 1; sumE += pr / nl; }
        G Mi[32]; int cand[32][8], nc[32]; int ok = 1; long combos = 1;
        for (int i = 0; i < m && ok; i++) { G y; dvd(P[i], MP, &y); Mi[i] = y; nc[i] = 0;
          for (int s = 0; s < nu; s++) if (dvd(P[i], sub(target, mul(U[s], Mi[i])), 0)) cand[i][nc[i]++] = s;
          if (!nc[i]) ok = 0; combos *= nc[i] ? nc[i] : 1; }
        if (!ok || combos > 4096) continue;
        cntU++;
        if (getenv("LAMBDA")) { long r0 = 0; G sum = {0, 0}; for (int i = 0; i < m; i++) { int ci = cand[i][r0 % nc[i]]; sum = add(sum, mul(U[ci], Mi[i])); }
          G lam; if (dvd(MP, sub(sum, target), &lam)) printf("LAM %lld %lld m=%d combos=%ld\n", (ll)lam.a, (ll)lam.b, m, combos); else printf("LAM nondiv\n"); }
        int ch[32] = {0};
        for (long cc = 0; cc < combos; cc++) {
          long r = cc; G sum = {0, 0};
          for (int i = 0; i < m; i++) { ch[i] = cand[i][r % nc[i]]; r /= nc[i]; sum = add(sum, mul(U[ch[i]], Mi[i])); }
          if (eq(sum, target)) {
            hits++; printf("HIT t=%lld n=%lld Q=", T_, N_); pp = pat;
            for (int i = 0; i < K; i++) { G q = Qs[i]; if (i) { q = mul(U[pp % nu], q); pp /= nu; } /* term u/rho = 1/(rho/u) */ G qq = mul(Qs[i], cj(i ? U[(pat / (int)pow(nu, i - 1)) % nu] : (G){1, 0})); printf("[%lld,%lld]", (ll)qq.a, (ll)qq.b); }
            printf(" P="); for (int i = 0; i < m; i++) { G pq = mul(P[i], cj(U[ch[i]])); printf("[%lld,%lld]", (ll)pq.a, (ll)pq.b); }
            printf("\n"); fflush(stdout);
          }
        }
      }
    }
    int i = K - 1; while (i >= 0 && c[i] == npool - K + i) i--; if (i < 0) break; c[i]++; for (int j = i + 1; j < K; j++) c[j] = c[j - 1] + 1;
  }
  printf("DONE t=%lld n=%lld B=%lld PB=%lld k=%d rank=%d/%d pool=%d Q=%llu smooth=%llu hits=%llu signpass=%llu expected=%.3f\n", T_, N_, B, PB, K, RANK, NP, npool, cntQ, cntS, hits, cntU, sumE);
  return 0;
}
