// maxprime_mod4_fixed.c — 64-bit-tail high-bit-pivoting GF(2) + mod-4 solver for Erdős #307 (largest-prime search).
// The mod-4 filter: c := #{odd p in U : p = 1 mod 4} = 2 (mod 4) when 2 is in U (proof in reviews/min-size-577/REVIEW.md, §2).
// This copy applies the one-line fix of the review (§3, defect 1) in check_full_64; run571.out was produced by
// maxprime_mod4.c, without the fix (the fixed case is unreachable at X = 571, target 2).
//
// Upgrades over an earlier version:
// 1. Splits variables at base = (n > 64) ? (n - 64) : 0. Above base (99.99%+ of all nodes for X <= 719),
//    ALL active basis rows, masks, pivots, and chosen bits fit in native 64-bit uint64_t registers
//    (entire Basis64 is 528 bytes, 100% L1-resident; 1-cycle ARM64 clz/cnt).
// 2. Collapses consecutive GF(2)-forced AND mass-forced variables in a tight loop without recursion.
// 3. Early mass-abort forward back-substitution in solve_dof0_64.
// 4. Built-in --shard IDX/CNT for resumable multi-run sweeps up to X = 599 (max >= 601).
//
// Usage: maxprime_mod4_fixed X [--threads T] [--split-depth D] [--shard IDX/CNT] [--no-mod4]
//                      [--target-num N --target-den M]

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>
#include <time.h>

typedef unsigned __int128 u128;

#define MAXN 128
#define SCALE 10000000000000000ULL  // 10^16

static int ps[MAXN], n, base_idx, n64;
static uint64_t w[MAXN], suffix_w[MAXN + 1];
static uint64_t w64[64], suffix_w64[65];
static uint64_t target_odd_w;
static u128 nr[MAXN];
static uint64_t nr_lo[64], nr_hi[64];
static int twoc[MAXN], twoc64[64];
static u128 mod1_mask;
static uint64_t mod1_lo, mod1_hi;
static int use_mod4 = 1;

typedef struct {
    u128 row[MAXN];
    u128 has;
    u128 rhs;
} Basis128;

typedef struct {
    uint64_t row[64];
    uint64_t has;
    uint64_t rhs;
} Basis64;

static inline int highbit128(u128 m) {
    uint64_t hi = (uint64_t)(m >> 64);
    if (hi) return 127 - __builtin_clzll(hi);
    return 63 - __builtin_clzll((uint64_t)m);
}

static inline int popcount128(u128 m) {
    return __builtin_popcountll((uint64_t)m) + __builtin_popcountll((uint64_t)(m >> 64));
}

static inline int parity128(u128 m) {
    return __builtin_parityll((uint64_t)m ^ (uint64_t)(m >> 64));
}

static inline int basis128_insert_hi(Basis128 *b, u128 m, int c, u128 mask_free, u128 chosen) {
    u128 mf = m & mask_free;
    while (mf) {
        int p = highbit128(mf);
        if ((b->has >> p) & 1) {
            m ^= b->row[p];
            c ^= (int)((b->rhs >> p) & 1);
            mf = m & mask_free;
        } else {
            b->row[p] = m;
            if (c) b->rhs |= ((u128)1 << p);
            else   b->rhs &= ~((u128)1 << p);
            b->has |= ((u128)1 << p);
            return p;
        }
    }
    return (parity128(m & chosen) == c) ? -2 : -1;
}

static inline int basis64_insert_hi(Basis64 *b, uint64_t m, int c, uint64_t mask_free, uint64_t chosen) {
    uint64_t mf = m & mask_free;
    uint64_t has = b->has;
    uint64_t rhs = b->rhs;
    uint64_t used = 0;
    while (mf) {
        int p = 63 - __builtin_clzll(mf);
        uint64_t pb = 1ULL << p;
        if (has & pb) {
            m ^= b->row[p];
            used |= pb;
            mf = m & mask_free;
        } else {
            c ^= __builtin_parityll(used & rhs);
            b->row[p] = m;
            b->has = has | pb;
            b->rhs = c ? (rhs | pb) : (rhs & ~pb);
            return p;
        }
    }
    c ^= __builtin_parityll(used & rhs);
    return (__builtin_parityll(m & chosen) == c) ? -2 : -1;
}

static int isprime(int x) {
    if (x < 2) return 0;
    for (int d = 2; d * d <= x; d++) if (x % d == 0) return 0;
    return 1;
}

static long long powmod(long long a, long long e, long long m) {
    long long r = 1;
    a %= m;
    while (e) {
        if (e & 1) r = r * a % m;
        a = a * a % m;
        e >>= 1;
    }
    return r;
}

static int nonres(int a, int p) {
    return powmod(a, (p - 1) / 2, p) != 1;
}

typedef struct {
    int j;
    uint64_t mass;
    u128 chosen;
    Basis128 b;
} Task;

static Task *tasks = NULL;
static int num_tasks = 0, cap_tasks = 0;
static int next_task = 0;
static pthread_mutex_t task_mtx = PTHREAD_MUTEX_INITIALIZER;
static pthread_mutex_t out_mtx = PTHREAD_MUTEX_INITIALIZER;

typedef struct {
    uint64_t nodes;
    uint64_t leaves;
    uint64_t linprune;
    uint64_t massprune;
    uint64_t dof_solves;
} Stats;

static inline void emit_leaf(u128 sol, Stats *st) {
    st->leaves++;
    pthread_mutex_lock(&out_mtx);
    printf("LEAF 2");
    for (int i = 0; i < n; i++) {
        if ((sol >> i) & 1) printf(" %d", ps[i]);
    }
    printf("\n");
    fflush(stdout);
    pthread_mutex_unlock(&out_mtx);
}

static inline void check_full_64(uint64_t chosen_lo, int mod1_lo_cnt, uint64_t sol_hi,
                                 uint64_t m_tot, int j_start, Stats *st) {
    if (m_tot < target_odd_w) {
        st->massprune++;
        return;
    }
    if (use_mod4 && ((mod1_lo_cnt + __builtin_popcountll(sol_hi & mod1_hi)) & 3) != 2) {
        st->linprune++;
        return;
    }
    uint64_t rem = (j_start < 64) ? (sol_hi >> j_start) : 0;
    int idx = j_start;
    while (rem) {
        int off = __builtin_ctzll(rem);
        int k = idx + off;
        int par = __builtin_parityll(nr_lo[k] & chosen_lo) ^ __builtin_parityll(nr_hi[k] & sol_hi);
        if (par != twoc64[k]) {
            st->linprune++;
            return;
        }
        rem = (off == 63) ? 0 : rem >> (off + 1);   /* fix: avoid a shift by 64 (undefined) */
        idx = k + 1;
    }
    u128 full_sol = (u128)chosen_lo | ((u128)sol_hi << base_idx);
    emit_leaf(full_sol, st);
}

static inline void solve_dof0_64(const Basis64 *b, uint64_t chosen_lo, int mod1_lo_cnt,
                                 int j, uint64_t mass, uint64_t chosen_hi, Stats *st) {
    st->dof_solves++;
    uint64_t sol = chosen_hi;
    uint64_t max_possible = mass + suffix_w64[j];
    uint64_t rhs = b->rhs;
    for (int k = j; k < n64; k++) {
        uint64_t kb = 1ULL << k;
        int xk = (int)((rhs >> k) & 1) ^ __builtin_parityll((b->row[k] ^ kb) & sol);
        if (xk) {
            sol |= kb;
        } else {
            max_possible -= w64[k];
            if (max_possible < target_odd_w) {
                st->massprune++;
                return;
            }
        }
    }
    check_full_64(chosen_lo, mod1_lo_cnt, sol, max_possible, j, st);
}

static void dfs64(Basis64 *b, uint64_t chosen_lo, int mod1_lo_cnt,
                  int j, uint64_t mass, uint64_t chosen_hi, int rank, Stats *st) {
    uint64_t saved_has = b->has;
    uint64_t saved_rhs = b->rhs;

    // Tight loop collapsing both GF(2)-forced and mass-forced variables without recursion
    while (1) {
        st->nodes++;
        if (mass + suffix_w64[j] < target_odd_w) {
            st->massprune++;
            b->has = saved_has;
            b->rhs = saved_rhs;
            return;
        }
        if (j == n64) {
            check_full_64(chosen_lo, mod1_lo_cnt, chosen_hi, mass, n64, st);
            b->has = saved_has;
            b->rhs = saved_rhs;
            return;
        }
        if (rank == n64 - j) {
            solve_dof0_64(b, chosen_lo, mod1_lo_cnt, j, mass, chosen_hi, st);
            b->has = saved_has;
            b->rhs = saved_rhs;
            return;
        }
        uint64_t bit = 1ULL << j;
        int x;
        if (b->has & bit) {
            x = (int)((b->rhs >> j) & 1) ^ __builtin_parityll((b->row[j] ^ bit) & chosen_hi);
            b->has &= ~bit;
            rank--;
        } else if (mass + suffix_w64[j + 1] < target_odd_w) {
            // x = 0 would fail mass; x = 1 is forced!
            st->massprune++;
            x = 1;
        } else {
            break;
        }

        if (x == 1) {
            chosen_hi |= bit;
            mass += w64[j];
            int c = twoc64[j] ^ __builtin_parityll(nr_lo[j] & chosen_lo);
            uint64_t mask_next = (j + 1 < 64) ? (~0ULL << (j + 1)) : 0ULL;
            int res = basis64_insert_hi(b, nr_hi[j], c, mask_next, chosen_hi);
            if (res == -1) {
                st->linprune++;
                b->has = saved_has;
                b->rhs = saved_rhs;
                return;
            }
            if (res >= 0) rank++;
        }
        j++;
    }

    // Both x = 1 and x = 0 are feasible at j
    uint64_t bit = 1ULL << j;
    uint64_t cur_has = b->has;
    uint64_t cur_rhs = b->rhs;
    uint64_t mask_next = (j + 1 < 64) ? (~0ULL << (j + 1)) : 0ULL;

    // x = 1 branch
    {
        uint64_t nchosen = chosen_hi | bit;
        int c = twoc64[j] ^ __builtin_parityll(nr_lo[j] & chosen_lo);
        int res = basis64_insert_hi(b, nr_hi[j], c, mask_next, nchosen);
        if (res == -1) {
            st->linprune++;
        } else {
            dfs64(b, chosen_lo, mod1_lo_cnt, j + 1, mass + w64[j], nchosen, rank + (res >= 0), st);
        }
        b->has = cur_has;
        b->rhs = cur_rhs;
    }

    // x = 0 branch (mass already verified >= target_odd_w, ZERO basis_insert calls!)
    dfs64(b, chosen_lo, mod1_lo_cnt, j + 1, mass, chosen_hi, rank, st);

    b->has = saved_has;
    b->rhs = saved_rhs;
}

static void transition_to_64(const Basis128 *b128, uint64_t mass, u128 chosen, int rank, Stats *st) {
    Basis64 b64;
    b64.has = (uint64_t)(b128->has >> base_idx);
    b64.rhs = 0;
    uint64_t chosen_lo = (uint64_t)chosen;
    u128 low_mask = (base_idx == 0) ? (u128)0 : (((u128)1 << base_idx) - 1);
    uint64_t h = b64.has;
    while (h) {
        int p = __builtin_ctzll(h);
        int orig_p = base_idx + p;
        u128 r = b128->row[orig_p];
        b64.row[p] = (uint64_t)(r >> base_idx);
        int c = (int)((b128->rhs >> orig_p) & 1) ^ parity128((r & low_mask) & chosen);
        if (c) b64.rhs |= (1ULL << p);
        h &= h - 1;
    }
    int mod1_lo_cnt = __builtin_popcountll(chosen_lo & mod1_lo);
    dfs64(&b64, chosen_lo, mod1_lo_cnt, 0, mass, 0ULL, rank, st);
}

static void dfs128(Basis128 *b, int j, uint64_t mass, u128 chosen, int rank, int collect_depth, Stats *st) {
    st->nodes++;
    if (mass + suffix_w[j] < target_odd_w) {
        st->massprune++;
        return;
    }
    if (collect_depth >= 0 && j == collect_depth) {
        if (num_tasks == cap_tasks) {
            cap_tasks = cap_tasks ? cap_tasks * 2 : 4096;
            tasks = (Task *)realloc(tasks, (size_t)cap_tasks * sizeof(Task));
        }
        Task *t = &tasks[num_tasks++];
        t->j = j;
        t->mass = mass;
        t->chosen = chosen;
        t->b = *b;
        return;
    }
    if (collect_depth < 0 && j == base_idx) {
        transition_to_64(b, mass, chosen, rank, st);
        return;
    }

    u128 bit = ((u128)1 << j);
    u128 saved_has = b->has;
    u128 saved_rhs = b->rhs;
    u128 mask_next = ~((bit << 1) - 1);

    if ((saved_has >> j) & 1) {
        int x = (int)((saved_rhs >> j) & 1) ^ parity128((b->row[j] ^ bit) & chosen);
        b->has = saved_has & ~bit;
        int next_rank = rank - 1;
        if (x == 0) {
            if (mass + suffix_w[j + 1] >= target_odd_w) {
                dfs128(b, j + 1, mass, chosen, next_rank, collect_depth, st);
            } else {
                st->massprune++;
            }
        } else {
            u128 nchosen = chosen | bit;
            int res = basis128_insert_hi(b, nr[j], twoc[j], mask_next, nchosen);
            if (res == -1) {
                st->linprune++;
            } else {
                if (res >= 0) next_rank++;
                dfs128(b, j + 1, mass + w[j], nchosen, next_rank, collect_depth, st);
            }
        }
        b->has = saved_has;
        b->rhs = saved_rhs;
        return;
    }

    {
        u128 nchosen = chosen | bit;
        int next_rank = rank;
        int res = basis128_insert_hi(b, nr[j], twoc[j], mask_next, nchosen);
        if (res == -1) {
            st->linprune++;
        } else {
            if (res >= 0) next_rank++;
            dfs128(b, j + 1, mass + w[j], nchosen, next_rank, collect_depth, st);
        }
        b->has = saved_has;
        b->rhs = saved_rhs;
    }

    if (mass + suffix_w[j + 1] >= target_odd_w) {
        dfs128(b, j + 1, mass, chosen, rank, collect_depth, st);
    } else {
        st->massprune++;
    }
}

static int shard_idx = 0, shard_cnt = 1;

static void *worker(void *arg) {
    Stats *st = (Stats *)arg;
    memset(st, 0, sizeof(Stats));
    while (1) {
        int idx;
        pthread_mutex_lock(&task_mtx);
        idx = next_task++;
        pthread_mutex_unlock(&task_mtx);
        if (idx >= num_tasks) break;
        if (idx % shard_cnt != shard_idx) continue;
        Task t = tasks[idx];
        int rank = popcount128(t.b.has);
        if (t.j == base_idx) {
            transition_to_64(&t.b, t.mass, t.chosen, rank, st);
        } else {
            dfs128(&t.b, t.j, t.mass, t.chosen, rank, -1, st);
        }
    }
    return NULL;
}

int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "Usage: %s X [--threads T] [--split-depth D] [--shard I/M] [--no-mod4] [--target-num N --target-den M]\n", argv[0]);
        return 1;
    }
    int X = atoi(argv[1]);
    int nthreads = 1;
    int split_depth = -1;
    uint64_t target_num = 2, target_den = 1;

    for (int i = 2; i < argc; i++) {
        if (strcmp(argv[i], "--threads") == 0 && i + 1 < argc) nthreads = atoi(argv[++i]);
        else if (strcmp(argv[i], "--split-depth") == 0 && i + 1 < argc) split_depth = atoi(argv[++i]);
        else if (strcmp(argv[i], "--shard") == 0 && i + 1 < argc) {
            if (sscanf(argv[++i], "%d/%d", &shard_idx, &shard_cnt) != 2 || shard_cnt < 1 || shard_idx < 0 || shard_idx >= shard_cnt) {
                fprintf(stderr, "Invalid --shard format; expected IDX/CNT (0 <= IDX < CNT)\n");
                return 1;
            }
        }
        else if (strcmp(argv[i], "--no-mod4") == 0) use_mod4 = 0;
        else if (strcmp(argv[i], "--target-num") == 0 && i + 1 < argc) target_num = strtoull(argv[++i], NULL, 10);
        else if (strcmp(argv[i], "--target-den") == 0 && i + 1 < argc) target_den = strtoull(argv[++i], NULL, 10);
    }

    n = 0;
    for (int p = 3; p <= X; p++) if (isprime(p)) ps[n++] = p;
    if (n > MAXN) { fprintf(stderr, "too many primes: %d > %d\n", n, MAXN); return 1; }

    base_idx = (n > 64) ? (n - 64) : 0;
    n64 = n - base_idx;

    if (2 * target_num <= target_den) {
        target_odd_w = 0;
    } else {
        u128 num = (u128)SCALE * (2 * target_num - target_den);
        target_odd_w = (uint64_t)(num / (2 * target_den));
    }

    for (int i = 0; i < n; i++) w[i] = (SCALE + (uint64_t)ps[i] - 1) / (uint64_t)ps[i];
    suffix_w[n] = 0;
    for (int i = n - 1; i >= 0; i--) suffix_w[i] = suffix_w[i + 1] + w[i];

    for (int i = 0; i < n64; i++) w64[i] = w[base_idx + i];
    suffix_w64[n64] = 0;
    for (int i = n64 - 1; i >= 0; i--) suffix_w64[i] = suffix_w64[i + 1] + w64[i];

    mod1_mask = 0;
    for (int l = 0; l < n; l++) {
        nr[l] = 0;
        for (int i = 0; i < n; i++) {
            if (i != l && nonres(ps[i], ps[l])) nr[l] |= ((u128)1 << i);
        }
        twoc[l] = nonres(2, ps[l]);
        if (ps[l] % 4 == 1) mod1_mask |= ((u128)1 << l);
    }

    u128 low_mask = (base_idx == 0) ? (u128)0 : (((u128)1 << base_idx) - 1);
    mod1_lo = (uint64_t)(mod1_mask & low_mask);
    mod1_hi = (uint64_t)(mod1_mask >> base_idx);
    for (int i = 0; i < n64; i++) {
        nr_lo[i] = (uint64_t)(nr[base_idx + i] & low_mask);
        nr_hi[i] = (uint64_t)(nr[base_idx + i] >> base_idx);
        twoc64[i] = twoc[base_idx + i];
    }

    Basis128 root;
    memset(&root, 0, sizeof(Basis128));
    int root_rank = 0;
    if (use_mod4 && mod1_mask) {
        u128 mask_all = (n == 128) ? ~(u128)0 : (((u128)1 << n) - 1);
        int res = basis128_insert_hi(&root, mod1_mask, 0, mask_all, 0);
        if (res >= 0) root_rank++;
    }

    struct timespec t0, t1;
    clock_gettime(CLOCK_MONOTONIC, &t0);

    Stats total;
    memset(&total, 0, sizeof(Stats));

    if (nthreads <= 1 && shard_cnt == 1) {
        dfs128(&root, 0, 0, 0, root_rank, -1, &total);
    } else {
        if (split_depth < 0) split_depth = (base_idx > 25) ? 25 : base_idx;
        if (split_depth > base_idx) split_depth = base_idx;
        Stats pre;
        memset(&pre, 0, sizeof(Stats));
        dfs128(&root, 0, 0, 0, root_rank, split_depth, &pre);
        total.nodes += pre.nodes;
        total.leaves += pre.leaves;
        total.linprune += pre.linprune;
        total.massprune += pre.massprune;
        total.dof_solves += pre.dof_solves;

        fprintf(stderr, "Collected %d tasks at depth %d (base64=%d); shard %d/%d on %d threads...\n",
                num_tasks, split_depth, base_idx, shard_idx, shard_cnt, nthreads);
        pthread_t *ths = (pthread_t *)malloc((size_t)nthreads * sizeof(pthread_t));
        Stats *sts = (Stats *)malloc((size_t)nthreads * sizeof(Stats));
        for (int i = 0; i < nthreads; i++) pthread_create(&ths[i], NULL, worker, &sts[i]);
        for (int i = 0; i < nthreads; i++) {
            pthread_join(ths[i], NULL);
            total.nodes += sts[i].nodes;
            total.leaves += sts[i].leaves;
            total.linprune += sts[i].linprune;
            total.massprune += sts[i].massprune;
            total.dof_solves += sts[i].dof_solves;
        }
        free(ths);
        free(sts);
        free(tasks);
    }

    clock_gettime(CLOCK_MONOTONIC, &t1);
    double elapsed = (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec);

    fprintf(stderr, "X=%d n=%d mod4=%d shard=%d/%d threads=%d nodes=%llu dof_solves=%llu leaves=%llu linprune=%llu massprune=%llu time=%.3fs\n",
            X, n + 1, use_mod4, shard_idx, shard_cnt, nthreads,
            (unsigned long long)total.nodes, (unsigned long long)total.dof_solves,
            (unsigned long long)total.leaves, (unsigned long long)total.linprune,
            (unsigned long long)total.massprune, elapsed);
    printf("DONE X=%d mod4=%d shard=%d/%d nodes=%llu leaves=%llu time=%.3fs\n",
           X, use_mod4, shard_idx, shard_cnt, (unsigned long long)total.nodes, (unsigned long long)total.leaves, elapsed);
    return 0;
}
