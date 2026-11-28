// C port of maxprime.py: complete DFS over subsets U of primes <= X containing 2,
// pruned by mass (float, safety margin) and GF(2) Legendre consistency (exact).
// Every leaf reached (float mass >= TGT - EPS, all Legendre conditions at odd l in U hold)
// is printed as a line of primes for exact verification in Python (verify_leaves.py).
// Usage: maxprime X [split_depth split_index split_count]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128;
#define MAXN 128
static int ps[MAXN], n;
static double inv[MAXN], suffix_[MAXN + 1];
static u128 nr[MAXN];
static int twoc[MAXN];
static const double EPS = 1e-9; static double TGT = 2.0;
static long long nodes = 0, leaves = 0, linprune = 0, massprune = 0;
static int chosen[MAXN], nch = 0;
static int split_depth = -1, split_idx = 0, split_cnt = 1;
static long long split_counter = 0;

typedef struct { u128 row[MAXN]; unsigned char c[MAXN]; u128 has; } Basis;
static Basis stack_[MAXN + 2];

static inline int lowbit(u128 m) {
    unsigned long long lo = (unsigned long long)m;
    if (lo) return __builtin_ctzll(lo);
    return 64 + __builtin_ctzll((unsigned long long)(m >> 64));
}
static int insert(Basis *b, u128 m, int c) {
    while (m) {
        int p = lowbit(m);
        if ((b->has >> p) & 1) { m ^= b->row[p]; c ^= b->c[p]; }
        else { b->row[p] = m; b->c[p] = c; b->has |= ((u128)1) << p; return 1; }
    }
    return c == 0;
}
static int isprime(int x) { if (x < 2) return 0; for (int d = 2; d * d <= x; d++) if (x % d == 0) return 0; return 1; }
static long long powmod(long long a, long long e, long long m) { long long r = 1; a %= m; while (e) { if (e & 1) r = r * a % m; a = a * a % m; e >>= 1; } return r; }
static int nonres(int a, int p) { return powmod(a, (p - 1) / 2, p) != 1; }

static void dfs(int j, double mass) {
    nodes++;
    if (mass + suffix_[j] < TGT - EPS) { massprune++; return; }
    if (j == split_depth) {
        long long k = split_counter++;
        if (k % split_cnt != split_idx) return;
    }
    if (j == n) {
        leaves++;
        printf("LEAF 2");
        for (int i = 0; i < nch; i++) printf(" %d", ps[chosen[i]]);
        printf("\n");
        return;
    }
    Basis *cur = &stack_[j], *nx = &stack_[j + 1];
    u128 bit = ((u128)1) << j;
    for (int x = 1; x >= 0; x--) {
        if (x == 0 && mass + suffix_[j + 1] < TGT - EPS) { massprune++; continue; }
        memcpy(nx, cur, sizeof(Basis));
        int ok = 1;
        if ((nx->has >> j) & 1) {
            u128 m = nx->row[j] ^ bit; int c = nx->c[j] ^ x;
            nx->has &= ~bit;
            ok = insert(nx, m, c);
        }
        if (ok && x == 1) {
            int c = twoc[j];
            for (int i = 0; i < nch; i++) c ^= (int)((nr[j] >> chosen[i]) & 1);
            u128 m = nr[j] & ~((bit << 1) - 1);
            ok = insert(nx, m, c);
        }
        if (!ok) { linprune++; continue; }
        if (x == 1) { chosen[nch++] = j; dfs(j + 1, mass + inv[j]); nch--; }
        else dfs(j + 1, mass);
    }
}

int main(int argc, char **argv) {
    int X = atoi(argv[1]); if (getenv("TGT")) TGT = atof(getenv("TGT"));
    if (argc >= 5) { split_depth = atoi(argv[2]); split_idx = atoi(argv[3]); split_cnt = atoi(argv[4]); }
    n = 0;
    for (int p = 3; p <= X; p++) if (isprime(p)) ps[n++] = p;
    if (n > MAXN) { fprintf(stderr, "too many primes\n"); return 1; }
    for (int i = 0; i < n; i++) inv[i] = 1.0 / ps[i];
    suffix_[n] = 0; for (int i = n - 1; i >= 0; i--) suffix_[i] = suffix_[i + 1] + inv[i];
    for (int l = 0; l < n; l++) {
        nr[l] = 0;
        for (int i = 0; i < n; i++) if (i != l && nonres(ps[i], ps[l])) nr[l] |= ((u128)1) << i;
        twoc[l] = nonres(2, ps[l]);
    }
    memset(&stack_[0], 0, sizeof(Basis));
    dfs(0, 0.5);
    fprintf(stderr, "X=%d n=%d nodes=%lld leaves=%lld linprune=%lld massprune=%lld split=%d/%d@%d\n",
            X, n + 1, nodes, leaves, linprune, massprune, split_idx, split_cnt, split_depth);
    printf("DONE X=%d nodes=%lld leaves=%lld\n", X, nodes, leaves);
    return 0;
}
