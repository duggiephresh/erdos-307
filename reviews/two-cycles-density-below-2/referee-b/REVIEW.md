# Referee B: independent report on the first version of the proof of C80

Date: 2026-11-30  
Target: the first version of the proof (the version Referee A reviewed)  
Independence: Written without reading Referee A's report.  
Line numbers refer to the version reviewed; section numbers are those of the published note (`../../../two-cycles/density-below-2/NOTE.md`), in which the corrections listed here have been applied. The output `test_lemma_q.out` was produced by re-running the script unchanged for publication.

---

## Verdicts

| Component | Verdict | Summary |
|---|---|---|
| **Lemma Q (§2)** | **REPAIRABLE** | Core $q$-van der Corput + Postnikov + uniform Rankin/CRT argument is **sound** (given Bombieri 1966). Found 5 concrete errors/omissions (**E1–E5**), all locally repairable without changing the conclusion or uniformity in $\delta \to 0$. |
| **Tree & Thin Row (§0–§1)** | **REPAIRABLE** | Shell structure, Rankin shell count ($u \log(1/\delta) = c'S/\kappa$), near-miss, pin, and Credit Lemma are **sound**. Found 1 real error in Row T (**E6**: missing division by $\prod_{i<k} R_i$ inside $\Psi$) plus minor constant slack in Near-miss/Pin; cleanly repairable. |
| **Theorem 2 overall** | **REPAIRABLE** | Once **E1–E6** are repaired, **$N(x) \le x\exp(-(c+o(1))\sqrt{\log x\log_2 x})$ for every fixed $c < 2$ holds**, given the cited inputs (in particular Bombieri 1966 and the cited repo lemmas). No fatal flaw found. |

---

## Provenance of Checks

- **Re-derived from scratch by hand:** §0 parameter scaling; §1 Row T, Row N, Shell structure, Rankin shell count, Near-miss, Pin, Credit Lemma, AM-GM; §2.1 orthogonality; §2.2 small moduli; §2.3(i) Rankin tail with $\beta = b/\log\log N$; §2.3(ii) greedy block decomposition; §2.3(iii) Weyl–van der Corput A-step, Postnikov mod $l^2$ 2-step cancellation, and iterated Hölder chain; §2.3(iv) Möbius coprimality inclusion-exclusion and Pólya–Vinogradov completion; §2.3(v) elementary type-2 complete sum bound ($|K_{c,l}| \le 2^{K+1}l$), Artin–Schreier non-degeneracy for type-1 primes, and $\omega(B^*)$ loss; §2.3(vi) degeneracy probabilities for single $l^*$ and composite $B^*$ via CRT; §2.3(vii) assembly.
- **Computed (exact toy-scale tests in `test_lemma_q.py`, 1 thread):**
  1. Exact Postnikov 2-step cancellation for $q' = l^2 (l^*)^2$ at $(l, l^*) \in \{(5,7), (7,11), (11,13)\}$: 2nd difference is identically $0 \pmod{l^2}$ and periodic mod $(l^*)^2$.
  2. Exact complete sums $K_{c, l}(y)$ for $K' = 2$, $l \in \{7, 11, 13, 17, 19\}$, all $y$: type-1 max $\le 2^{K'+1}\sqrt{l}$ and type-2 max $\le 2^{K'+1} l$ (0 failures).
  3. Toy count $M_d(C)$ for $d = 15, |I| = 14, k = 3$ (sanity check only).
  - *What toy tests do NOT show:* They cannot test the asymptotic $\delta \to 0$, $k \asymp L^{c'} \to \infty$ regime, the Rankin tail uniformity, or the $\omega(B^*)$ composite-block regime. Those were verified analytically.
- **Taken on citation (not re-read from primary sources):** Bombieri (1966, Theorem 6) for type-1 rational-function exponential sums over $\mathbb{F}_l$ (checked that our rational function has a simple pole at $0$ with unit residue, so it is never Artin–Schreier degenerate $g^l - g + c$, and its polar divisor has $r, D \le 2^{K'} + 1$, giving $(D + r - 2)\sqrt{l} \le 2^{K'+1}\sqrt{l}$); cited repo lemmas (WINDOW Lemma 1.1 & §4 [C62], SUBEXP Lemma 1 [C61], BASE Lemma 2(b) [C77], FREE_WINDOWS Lemma F [C69], Theorem V H-cases [C75], $\Psi$ upper bound).

---

## Detailed Error List and Minimal Repairs

### E1 [Lemma Q, §2.3, line 154] — Renaming `N := N_i` breaks `rad(q') >= N^{delta/4}`
- **Problem:** At line 154, the first version derives `rad(q') >= N^{delta/4}` from $q' > N^{\delta/2}$ (using the lemma's lower length $N = \min_i N_i$), and then immediately writes `Write J = I_i and N := N_i (>= the N of the lemma)`. In §2.3(ii) (lines 171–173), the greedy block construction requires `rad(q') >= N^{delta/4}` with the *same* $N$ used in $B^* \in [N^{\delta/4}, N^{\delta/2})$ and $N' \ge N^{1-\delta/16}$. Because $N_i$ can be as large as $N^{2M/\kappa_{\min}} \gg N$, $q' > N^{\delta/2}$ does **not** imply $\mathrm{rad}(q') \ge N_i^{\delta/4}$, so the greedy block $B^*$ cannot be formed at scale $N_i^{\delta/4}$.
- **Minimal repair:** Keep $N = \min_i N_i$ fixed throughout §2.3. For any interval $I_i$ of length $N_i \ge N$, partition $I_i$ into $\lfloor N_i / N \rfloor$ subintervals of length $\in [N, 2N)$, apply the §2.3 pointwise bound on each subinterval (using the fixed $N$), and sum by the triangle inequality. This gives $|S_i(h)| \le 2 N_i \cdot N^{-\delta\varepsilon/(64\cdot 2^K) + o(\delta)}$, which is all Lemma Q's conclusion needs.

### E2 [Lemma Q, statement line 125 & §2.2 line 150] — Missing upper bound on $k$
- **Problem:** Lemma Q states only `k >= K0/delta` with no upper bound on $k$, while §2.2 (line 150) invokes `k N^{-1/4} -> 0` to get $(1 + N^{-1/4})^k = 1 + o(1)$. For arbitrarily large $k$ (e.g., $k = N$), this fails.
- **Minimal repair:** Add $k \le N^{1/8}$ (or $k = \lceil K_0/\delta \rceil$) to the hypotheses of Lemma Q. In the application, $k = \lceil K_0/\delta \rceil = O(L^{c'}) \ll N^{1/8}$.

### E3 [Lemma Q, §2.3(iii), line 180] — Missing factor of $H$ in the single-step Weyl–van der Corput inequality
- **Problem:** Line 180 states
  $$|\sum F|^2 \le (2N'^2 / H)\bigl(1 + 2\mathbb{E}_{1 \le t < H} |\sum_m F(m+tB)\overline{F(m)}|/N'\bigr).$$
  This is false (for $F \equiv 1$, LHS $= N'^2$ while RHS $= 6N'^2/H \ll N'^2$): the $1/H$ factor was wrongly pulled outside the off-diagonal expectation.
- **Minimal repair:** Replace line 180 with the true inequality
  $$|\sum F|^2 \le \frac{2 N'^2}{H} + 4 N' \, \mathbb{E}_{1 \le t < H}\left|\sum_m F(m + tB)\overline{F(m)}\right|.$$
  The iterated Hölder bound on line 186, $(|T_e|/N')^{2^{K'}} \le C_K(N^{-\delta/2} + \mathbb{E}_t x(t))$, is already correct with this fix.

### E4 [Lemma Q, §2.3(iv), lines 198–200 & §2.3(vii), lines 229–232] — Missing $G' = N^{\delta/16}$ factor on the Pólya–Vinogradov error term
- **Problem:** On line 198, completion mod $q^*$ gives $|\sum_j| \le (N''/(e'q^*) + 1 + \log q^*)\max_y |K_c(y)|$. Line 200 then sums over $e' \le G'$ and $\beta \in \mathrm{Bad}(e')$ using only $\sum_{e'} (2^K)^{\omega(e')}/e' \le (\log N)^{2^K}$. That covers the first term $N''/(e'q^*)$, **not** the second term $(1 + \log q^*)$, which has no $1/e'$ factor. Summing the second term over $e' \le G' = N^{\delta/16}$ and $\beta \in \mathrm{Bad}(e')$ multiplies it by
  $$\sum_{\substack{e' \mid D_{\mathrm{ann}} \\ e' \le G'}} (2^K)^{\omega(e')} \le G' \sum_{e' \mid d} \frac{(2^K)^{\omega(e')}}{e'} \le N^{\delta/16} (\log N)^{2^K}.$$
- **Minimal repair:** Include this $N^{\delta/16}$ factor in §2.3(vii). Checking all three cases of $B^*$ with $N' \ge N^{1-\delta/16}/2$:
  - Single type-2 $l^* \le N^{1-\delta}$: $G' \cdot l^* / N' \le 2 N^{\delta/16 + (1-\delta) - (1-\delta/16)} = 2 N^{-7\delta/8}$.
  - Single type-1 $l^* \le N^{1-\delta}$: $G' \cdot (l^*)^{1/2} / N' \ll N^{-1/4}$.
  - Composite $B^* < N^{\delta/2}$: $(q^*)^{1/2} \le B^* < N^{\delta/2}$, so $G' (q^*)^{1/2} / N' \ll N^{-1/2}$.
  Every case still fits comfortably inside the $N^{-\delta/8}$ (and $N^{-\delta\varepsilon/64}$) budget.

### E5 [Lemma Q, lines 130, 170, 196, 221–226, 232, 235, 240] — Constant mismatches in statement and composite CRT bound
- **Problem:**
  1. Line 130 states the error term as $\prod N_i \cdot N^{-k\delta/2^{K+6}}$ (independent of $\varepsilon$), while lines 170, 196, 232, 235, 240 use `40` (self-flagged as `64` on line 170) and carry $\varepsilon$ in the exponent.
  2. Line 224 claims `g <= B* <= H` so `(1 + g/H)^{K'} <= 2^K`. In fact $B^* < N^{\delta/2}$ while $H = \lfloor N^{1-\delta/2}/B_j \rfloor$ only satisfies $H \ge N^{\delta/2}/2$, so $g/H \le 2$ (not $\le 1$). Padding each interval $[1, H_i)$ to a multiple of $g$ gives factor $\prod_{i=1}^{K'} (H_i + g)/(H_i - 1) \le 4^{K'} \le 4^K$ instead of $2^K$.
- **Minimal repair:** Update Lemma Q's error term to $\prod N_i \cdot N^{-k\delta\varepsilon/(64 \cdot 2^{K+1})}$, set $K_0 := 64 \cdot 2^{K+1}(2\lambda + 2M + c)/(\varepsilon\kappa_{\min})$, change `40` to `64` throughout §2.3–2.4, and replace $2^K$ by $4^K$ on lines 221–226.

### E6 [Tree, §1 Row T, line 45] — Missing division by $\prod_{i<k} R_i$ inside $\Psi$
- **Problem:** Line 45 bounds the Row T class size by `prod_{i<k} 2R_i * Psi(x, 2R_k)`. Since $\prod_{i<k} R_i$ can be as large as $e^{kMS} = e^{\omega(S)}$ (as $kMS \asymp L^{1/2+c'}\sqrt{\log_2 x} \gg S$), multiplying $\Psi(x, 2R_k)$ by $\prod_{i<k} 2R_i$ without dividing $x$ by $\prod_{i<k} R_i$ destroys the saving $c$.
- **Minimal repair:** Writing $Y = r_1 \cdots r_{k-1} m'$ with $r_i \in (R_i, 2R_i]$ gives $m' \le X_0 x / \prod_{i<k} R_i$, so the class has at most
  $$\left(\prod_{i < k} 2 R_i\right) \Psi\!\left(\frac{X_0 x}{\prod_{i < k} R_i},\; 2 R_k\right) \le 2^k X_0 x \cdot e^{-(1/(2\kappa_Y) - o(1))S},$$
  since $\prod_{i<k} R_i$ cancels and $kMS = o(L)$ shifts $u\log u$ by $O((kM/\kappa_Y)\log u) = o(S)$ (exactly as already done in Row N on line 61).

*(Minor non-fatal wording fixes in §1: on line 88, $\omega(a) \le L/\log 2$ gives $\delta_0 \le 4X_0 L/Z$ rather than $2X_0 L/Z$; on line 94, $\sigma(Y_{\le Z}) \ge 1/(2X_0)$ gives $|I(d)| \le (4X_0^2 + 2)L/Z$. Neither affects $e^{o(S)}$.)*

---

## Sanity & Adversarial Checks

1. **Can this argument "prove" $c > 2$?** No. Three independent constraints all hit the exact same threshold $c' < 1/2$:
   - Class count $(2L)^{2k} = \exp(O(L^{c'}\log L)) = e^{o(S)}$ requires $c' < 1/2$.
   - Variable product $k M S = O(L^{1/2 + c'}\sqrt{\log_2 x}) = o(L)$ requires $c' < 1/2$.
   - Lemma Q's uniformity condition $\delta \log N \ge (\log N)^\varepsilon$ requires $L^{-c'} S \ge S^\varepsilon$, i.e. $c' < 1/2$.
   Since $\sup_{c' < 1/2} \sqrt{2 + 4c'} = 2$, the method stops sharply at $c < 2$.
2. **Does it prove anything false about a random model?** No. The Rankin shell count $G \exp(-u\log(u/(4\delta)) + u)$ matches the true density $\approx (e\delta/u)^u$ of integers $\le G$ all of whose prime factors lie in a narrow shell $(Q^{1-\delta}, Q]$ of harmonic weight $\asymp \delta$.
3. **Key subtle point verified in §2.3(vi):** Taking $\max_{y \bmod q^*} |K_c(y)|$ inside $\mathbb{E}_t$ does **not** suffer from a max/expectation swap bug, because the CRT bound $|K_c(y)| \le (2^{K+2})^{\omega(B^*)}(q^*)^{1/2}\prod_{l \text{ deg}(t)} l^{e_l/2}$ is uniform in $y$ before taking $\mathbb{E}_t$.
4. **Edge case $K' = 0$ (no annihilated blocks):** When $B^* = \mathrm{rad}(q')$, there are no shifts $t$, no degeneracy, and $D_{\mathrm{ann}} = 1$, so §2.3(v) directly gives $|K_c(y)| \le (2^2)^{\omega(B^*)}(q^*)^{1/2}$.
