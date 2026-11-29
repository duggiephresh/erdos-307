# Referee review: the largest-prime search with the mod-4 filter (2026-11-29)

The program reviewed, `maxprime_v2.c`, is published as `min-size/maxprime_mod4.c` (comments edited, code identical); `mpv2` below is its
binary. The run record `runs/x571_leaves.log` is `min-size/run571.out`; `check_x571_leaves.py` is `min-size/check_run571_leaves.py`.
The compiled binaries used for testing (`mpv2`, `mpv2_tsan`, `mp_tgt`, `brute`) are not included; their sources are
`maxprime_mod4.c`, `mpv2_assert.c` (here), `reviews/min-size/mp_tgt.c` and `reviews/min-size/brute.c`.

**Verdict: SOUND** for the claim "0 surviving leaves at X ⇒ no #307 solution with max(P∪Q) ≤ X",
for X ≤ 719 (n ≤ 128 odd primes) and target 2. Two latent defects do not affect the X = 571 run
(see §3), so it does **not** need to be redone. Its two leaves were checked exactly: neither is a solution.
That gives **max prime ≥ 577**, subject to one record-keeping caveat in §5.

There is one thing to fix in the process, not the math. `verify_leaves.py` reads **file arguments**.
`verify_leaves.py < log` silently checks 0 leaves. Confirmed:
- `verify_leaves.py < runs/x571_leaves.log` gives `leaves 0, survivors 0; runs complete: 0`
- `verify_leaves.py runs/x571_leaves.log` gives `leaves 2, survivors 0`

maxprime_hi.c (the earlier variant) was not reviewed.

## 1. What the program searches

- The search space is U = {2} ∪ S, where S is any subset of the odd primes ≤ X (n = 104 for X = 571; it prints n+1 = 105).
- Every subset is in scope. It does **not** require max U = X, so it covers "max ≤ X". That is more work, but it is sound.
- **2 ∈ U is WLOG.** Σ_{3≤p≤571} 1/p = 1.61525 < 2 (exact Fraction, `check_mod4_rule.py`), and T(U) > 2 is necessary (T = σ_P + σ_Q > 2 because A ≠ B).
- The prime 2 is handled in two places:
  - the 1/2 is taken out of the target: odd mass ≥ t − 1/2;
  - the factor 2 of N/ℓ appears as `twoc[ℓ]` = [(2|ℓ) = −1] in every Legendre equation.

## 2. The rules, one by one

| Rule | Code | Necessary? |
|---|---|---|
| Mass prune | `mass + suffix_w[j] < target_odd_w` (dfs128, dfs64, solve_dof0 early abort, check_full_64) | **Yes.** Exact integer arithmetic with safe rounding: w_p = ⌈10^16/p⌉ ≥ 10^16/p (upper bound), and target_odd_w = ⌊10^16 (t − ½)⌋ ≤ the true target. A pruned node has Σ1/p ≤ Σw/10^16 < target. No floating point is used. Largest sum ≈ 1.6·10^16 < 2^64, so no overflow. Mass-"forced x=1" in dfs64 only removes a branch that would itself be mass-pruned. |
| Legendre / GF(2) | for each chosen odd ℓ = p_j: Σ_{i≠j, p_i nonres mod ℓ} x_i ≡ (2∣ℓ)-bit (mod 2) | **Yes.** This is (N/ℓ ∣ ℓ) = 1 (proved in `reviews/min-size/REVIEW.md`, A3), written in log form with 2 always present. `nr[l]` excludes i = l. nonres uses Euler's criterion with values < 571², so no overflow. |
| Elimination (high-bit pivot, lazy substitution) | `basis128_insert_hi`, `basis64_insert_hi` | **Correct.** The pivot is the highest *free* index (> j at insertion), so each row contains only bits ≤ its pivot, and every lower bit is decided by the time j reaches the pivot. A row's pivot value is rhs ⊕ parity(row∧chosen). A reduction to no free bits is checked exactly against `chosen` (−2 consistent / −1 contradiction). Each row is XORed at most once, so `used`-parity in the 64-bit version equals the 128-bit rhs folding. Only `has`/`rhs` are restored on backtrack, and rows are not. This is safe: a descendant writes `row[p]` only when bit p of `has` is clear, which means p was either absent at the ancestor or already consumed (p ≤ current j < every later pivot). |
| `linprune` | contradiction on insert, or failed equation at leaf | Same as above: a genuine 0 = 1. |
| dof solve (`rank == n64 − j`) | solve_dof0_64 | **Correct.** Distinct pivots ≥ j plus rank = n64 − j mean every remaining variable is a pivot, so the completion is unique. The equations of primes newly set to 1 by this solve were *not* inserted, and check_full_64 re-tests each one in full (lo part ⊕ hi part = twoc). Rank bookkeeping was verified by assertion (`mpv2_assert.c`: rank = popcount(has), no pivot below j, at every node). |
| mod-4 filter: c := #{p ∈ U odd, p ≡ 1 mod 4} ≡ 2 (mod 4) | parity row inserted at root, full mod 4 at leaf | **Yes, proved below** and checked by exhaustion (`check_mod4_rule.py`, 0 bad classes). |
| 128 → 64 split at base = n − 64 (= 40) | transition_to_64 | **Correct.** At j = base all pivots are ≥ base. The decided low bits are folded into rhs, and nr_lo/nr_hi split each equation consistently. |
| Task collection at split depth | dfs128 with collect_depth | **Complete.** The prefix DFS uses the same prunes, and each collected node stores a full copy of the basis. Split depth is clamped to ≤ base, and the collect test runs before the transition test. The subtrees of the collected nodes are exactly the tree. A task is processed twice in its first node only (a counter quirk, no effect on leaves). |
| Sharding | `idx % shard_cnt == shard_idx` over a deterministic task list | **A partition** (confirmed empirically, §4). |
| Threads | per-thread Stats, mutex on next_task and on printing | **No races.** ThreadSanitizer is clean. The X = 571 run used shard 0/1, i.e. everything. |

### Proof of the mod-4 rule (2 ∈ U)

1. Write U = P ⊔ Q with 2 ∈ P, A = ∏P = 2A′, B = ∏Q, A′ and B odd.
2. Rigidity gives N′ = A² + B² ≡ 4 + 1 = **5 (mod 8)**.
3. Also N = 2M, so N′ = M + 2Σ_{odd p} M/p.
4. Since p² ≡ 1 (mod 8), M/p ≡ Mp. Hence N′ ≡ M(1 + 2Σp) (mod 8), and Σp ≡ c − a (mod 4), where a = #(≡ 3 mod 4).
5. Write each prime mod 8 as ±5^δ, with 3 ≡ −5 and 7 ≡ −1. Then M ≡ (−1)^a 5^b (mod 8), where b = #(≡ 3,5 mod 8).
6. Multiply all the Legendre conditions together and apply reciprocity: (−1)^{b + C(a,2)} = 1, so 5^b = 5^{C(a,2)}.
7. Solve (−1)^a 5^{C(a,2)} (1 + 2(c − a)) ≡ 5 (mod 8) for each a mod 4. Every case gives 2c ≡ 4 (mod 8), i.e. **c ≡ 2 (mod 4)**.

A Lean statement of the same two-member reciprocity exists in a separate development; it was not rebuilt for this review. It is a genuinely extra condition: it comes from the square structure, not from the Legendre system. That is why v2 has fewer leaves than maxprime.c.

## 3. Defects found (none affects X = 571)

1. **Undefined shift in check_full_64.** `rem >>= (off + 1)` shifts by 64 if j_start = 0 and bit 63 of sol_hi is the lowest bit set. On ARM64 that is a no-op shift, which could loop and read `nr_lo[k]` out of bounds, k > 63, possibly pruning falsely.
   - It is reachable only through solve_dof0_64 at local j = 0 (full rank 64 at the transition) **and** with the max-mass check already passed while the hi half holds only the prime X.
   - At X = 571, target 2, the low 40 odd primes (3..179) plus 1/571 have odd mass ≈ 1.425 < 1.5. The mass check runs before the loop, so this case is unreachable.
   - Fix: `rem = (off == 63) ? 0 : rem >> (off + 1);`. Reaching it at all needs a lowered target.
2. **No realloc NULL check** on `tasks`. A failure would crash, not leave a silent gap, so it is not a soundness issue.
3. Cosmetic: "nodes" double-counts collected tasks (+num_tasks), and the header comment's "mod-4" filter is not explained in the file (the published copy now points to §2 here).

## 4. Empirical cross-checks (nice 15, ≤ 4 threads)

`compare.py X num den` runs:
- v2 `--no-mod4`;
- v2 as shipped;
- the reviewed `mp_tgt` (maxprime.c with the target as a parameter);
- optionally the reviewed independent `brute`.

It then compares LEAF sets, re-checks every v2 leaf exactly, and requires v2(mod4) = {ref leaves with c ≡ 2 mod 4}.

| X / t | n odd | base | v2 no-mod4 | ref | brute | v2 mod4 = ref∣c≡2 | result |
|---|---|---|---|---|---|---|---|
| 60 / 1.3 | 16 | 0 | 25 | 25 | 25 | 6 = 6 | AGREE |
| 80 / 1.45 | 21 | 0 | 37 | 37 | 37 | 8 = 8 | AGREE |
| 100 / 1.6 | 24 | 0 | 4 | 4 | 4 | 1 = 1 | AGREE |
| 120 / 1.55 | 29 | 0 | 193 | 193 | 193 | 49 = 49 | AGREE |
| 140 / 1.6 | 33 | 0 | 316 | 316 | 316 | 74 = 74 | AGREE |
| 300 / 2 | 61 | 0 | 0 | 0 | 0 | 0 | AGREE |
| 330 / 2 | 65 | 1 | 0 | 0 | 0 | 0 | AGREE |
| 331 / 1.87 | 66 | 2 | 188 | 188 | – | 37 = 37 | AGREE |
| 360 / 1.91 | 71 | 7 | 9 | 9 | – | 5 = 5 | AGREE |

- No borderline-mass differences occurred, and there were no duplicates. (Files: small_cases.txt, mid_331_187.txt, mid_360_191.txt.)
- **Shards and threads** (`shard_test.sh`, shard_test.txt): for 331/1.87 and 360/1.91 (7 tasks at depth 7), with split depths 1, 3 and 25 (clamped), the union of shards 0..2/3 equals the 1-thread leaf set, with no duplicates.
  - In the 4-thread versus 1-thread runs, every counter is identical except nodes (+num_tasks).
- **Sanitizers.**
  - UBSan + assertions (`mpv2_assert`): X = 60/1.3, 140/1.6, 331/1.9, 400/1.96, and 400/1.96 with 4 threads. Clean.
  - TSan (`mpv2_tsan`): 140/1.6 and 331/1.9 with 4 threads. Clean.
- **Target-2 reruns.**
  - X = 400: 0 leaves. X = 450: 0 leaves (the ref also gives 0, with 2.83e8 nodes).
  - X = 500, 4 threads: 10,455 tasks at depth 25, base 30, 1.63e10 nodes, 0 leaves (x500_v2.*). This reproduces the reviewed "max ≥ 503".
- Limitation: leaf-producing lowered-target cases with base > 7 were too expensive for the reference. The 128-bit prefix code is the same at depth 7 and depth 40, and the 64-bit tail is fully exercised in every case.

## 5. The X = 571 run

- Both leaves pass Legendre, have c ≡ 2 (mod 4) and T > 2, and **neither N′ − 2N nor N′ + 2N is a square** (`check_x571_leaves.py`, x571_leaves_check.txt).
- Record: at the time of this review the log held only the 2 LEAF lines; the `DONE ... leaves=2` line and the stderr statistics
  (nodes 3,485,326,143,838) were added afterwards from the terminal output (`min-size/run571.out`).
  - The run itself does not need to be repeated.
- I did not rerun X = 571 (3.5e12 nodes is far beyond the budget).
