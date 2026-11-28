/* Numerics: Theta(X; z, y) = #{n <= X : every prime p | n has z < p <= y} (n = 1 included),
   and Phi(X, z) = #{n <= X : P^-(n) > z}. Linear sieve for the least prime factor up to 1e8.
   Output: one line per (X, z, y). Usage: ./theta  */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define N 100000000u
static const double ZS[] = {10, 30, 100, 1000, 10000};
static const double YS[] = {1e3, 1e4, 1e5, 1e6, 1e7, 1e8};
static const uint32_t XS[] = {1000000u, 10000000u, 100000000u};
enum { NZ = 5, NY = 6, NX = 3 };
int main(void) {
    uint32_t *lp = calloc(N + 1, sizeof(uint32_t));
    uint32_t *pr = malloc(sizeof(uint32_t) * 6000000);
    if (!lp || !pr) return 1;
    uint32_t np = 0;
    for (uint32_t i = 2; i <= N; i++) {
        if (!lp[i]) { lp[i] = i; pr[np++] = i; }
        for (uint32_t j = 0; j < np && pr[j] <= lp[i] && (uint64_t)i * pr[j] <= N; j++) lp[i * pr[j]] = pr[j];
    }
    /* hist[x][a][b]: a = #z-thresholds < P^-(n) (0..NZ), b = first y index with P^+ <= y (0..NY-1), NY = none */
    static uint64_t hist[NX][NZ + 1][NY + 1];
    hist[0][NZ][0]++; /* n = 1 (counted once; tables are cumulative in X) */
    int xi = 0;
    for (uint32_t n = 2; n <= N; n++) {
        while (n > XS[xi]) xi++;
        uint32_t m = n, pmin = lp[n], pmax = 0;
        while (m > 1) { uint32_t p = lp[m]; pmax = p; while (m % p == 0) m /= p; }
        int a = 0; while (a < NZ && ZS[a] < pmin) a++;
        int b = 0; while (b < NY && YS[b] < pmax) b++;
        hist[xi][a][b]++;
    }
    for (int x = 0; x < NX; x++)
        for (int iz = 0; iz < NZ; iz++) {
            uint64_t phi = 0;
            for (int xx = 0; xx <= x; xx++) for (int a = iz + 1; a <= NZ; a++) for (int b = 0; b <= NY; b++) phi += hist[xx][a][b];
            for (int iy = 0; iy < NY; iy++) {
                uint64_t th = 0;
                for (int xx = 0; xx <= x; xx++) for (int a = iz + 1; a <= NZ; a++) for (int b = 0; b <= iy; b++) th += hist[xx][a][b];
                printf("%u %.0f %.0f %llu %llu\n", XS[x], ZS[iz], YS[iy], (unsigned long long)th, (unsigned long long)phi);
            }
        }
    return 0;
}
