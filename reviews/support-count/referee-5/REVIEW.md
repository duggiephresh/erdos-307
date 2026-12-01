# Referee 5: Proposition K, Lemma C and Theorem R4 (Referee 4's report, §§3, 4.1 and 4.2)

> Editor's note (2026-11-30). The report as written, anonymised (the referees are numbered 1–5), with details of how the work was
> organised removed; every finding, verdict, evidence label and stated limit is kept. Referee 5 did not write the proofs reviewed
> here. The report reviewed is Referee 4's (`../referee-4/REVIEW.md` and `../referee-4/ADDENDUM.md`). The line numbers in the
> original belong to an earlier copy of that report, so they are replaced by section numbers. The results, with both clarifications
> in §4 below applied, are in `two-cycles/support-count/NOTE.md` (claim C81). "Lemma C" here is Lemma C of the support-count note,
> not any other Lemma C in this repository (for example, in C69–C70, C77 and C80). `referee_verify.py` was re-run for this repository (`referee_verify.out`, about 30 seconds). Its
> output is byte-identical to the original. Only one path in the script's opening comment was changed.
>
> **Editor's note on the rounding in `referee_verify.py`** (not part of the report). The opening comment says 50 digits, but the
> code uses 60. A few steps run outside the 60-digit directed-rounding context, so the description "60-digit outward-rounded"
> isn't exact for them. The halving or doubling that prepares a logarithm's argument, the sign change of the series' tail bound and
> the final addition for each cell use Python's default 28 digits, rounded to nearest. Part 1 was repeated with the default
> precision raised to 400 digits, which makes these steps exact, and it printed the same lines. In the two tail bounds, which are
> below 10⁻⁶⁹, the powers and the factor 1 − u² are still not rounded in the safe direction. That can only change them by a tiny
> relative amount. The smallest margin in Part 1 is above 7·10⁻⁷, far larger than any of these effects. The upper bound
> κ* < 0.400945 < log₂1.3204 also has Referee 4's separate certificate. Because of these gaps, the note now uses a separate
> certificate, `two-cycles/support-count/certify_r4.py`, for κ(60°) < log₂1.321 and for both bounds on κ*, including κ* > log₂1.3203.
> It uses only integers and exact fractions, with explicit safe rounding. It was added after this report, and Referee 5 did not
> review it.

**Date:** 2026-11-30  
**Scope:** Independent audit of the three unrefereed results in `../referee-4/REVIEW.md` (§3 Prop K, §4.1 Lemma C, §4.2 Theorem R4) and `../referee-4/ADDENDUM.md`.  
**Prior-review check:** Searched the working notes, including the working log (which confirms that Prop K, Lemma C, and Theorem R4 are unrefereed) and all review folders; no prior review exists.  
**Independent code:** `referee_verify.py` (output in `referee_verify.out`; imports nothing from `../referee-4/checks.py`).

---

## Verdicts

| Result | Location in Referee 4's report | Verdict | Summary |
|---|---|---|---|
| **Proposition K** (self-contained asymptotic KL bound) | §3 | **VERIFIED** | Finite bound, Gegenbauer recurrence, Jacobi eigenvalue lower bound, and asymptotic limit all re-derived in full; 0 errors. Proves everything Theorem R3 needs without citing KL 1978. |
| **Lemma C** (spherical-cap reduction) | §4.1 | **VERIFIED** | Geometry, projection injectivity, elementary integral lower bound, averaging, and limit order ($n \to \infty$, then $\eta \downarrow 0$, then $\varphi \uparrow \theta'$) all re-derived in full; 0 errors. |
| **Theorem R4** ($1.3204^{\pi(y)}$ bound) | §4.2 | **VERIFIED** | Existence of $\theta^* \in (60^\circ, 90^\circ)$, length-range slicing, small-support cutoff, limit order, and constant independently certified with 60-digit outward-rounded interval arithmetic (`0.400878 < κ* ≤ 0.400944233359 < 0.400945 < log₂ 1.3204`). |

*(No fatal errors or gaps found; two tiny expositional notes are listed in §4 below, neither affecting any verdict.)*

---

## 1. Audit of Proposition K (Referee 4, §3)

### 1.1 Full Re-Derivation (`RE-DERIVED`)
Let $n \ge 4$, $k \ge 1$, $s = \cos\theta$, and let $\nu$ be the probability law of $t = \langle x, y \rangle$ for independent uniform $x, y \in S^{n-1}$, with density proportional to $(1-t^2)^{(n-3)/2}$ on $[-1, 1]$. Let $\{q_j\}_{j \ge 0}$ be the orthonormal polynomials in $L^2([-1,1], \nu)$ with positive leading coefficients ($q_0 \equiv 1$).

1. **Positive definiteness & $q_j(1)^2 = d_j$ (`RE-DERIVED` from standard spherical harmonics):**
   By the Addition Theorem for an orthonormal basis $\{Y_{j,r}\}_{r=1}^{d_j}$ of degree-$j$ spherical harmonics $\mathcal{H}_j(S^{n-1})$ ($d_j = \dim \mathcal{H}_j$), $\sum_{r=1}^{d_j} Y_{j,r}(x) Y_{j,r}(y) = d_j P_j(\langle x, y \rangle)$ with $P_j(1) = 1$. Squaring and integrating over $S^{n-1} \times S^{n-1}$ gives $\int P_j(t)^2 d\nu(t) = 1/d_j$, so $q_j(t) = \sqrt{d_j} P_j(t)$. Hence $q_j(1)^2 = d_j$ and $\sum_{x, y \in C} q_j(\langle x, y \rangle) = d_j^{-1/2} \sum_r (\sum_{x \in C} Y_{j,r}(x))^2 \ge 0$.
2. **Nonnegative linearization via Schur product (`RE-DERIVED`):**
   For any $i, j$, $g(\langle x, y \rangle) := q_i(\langle x, y \rangle) q_j(\langle x, y \rangle)$ is a continuous positive-definite kernel on $S^{n-1} \times S^{n-1}$ (Schur product theorem). Expanding $g(t) = \sum_{m=0}^{i+j} c_m q_m(t)$ and integrating against $Y_{m,1}(x) Y_{m,1}(y)$ gives $0 \le \iint g(\langle x, y \rangle) Y_{m,1}(x) Y_{m,1}(y) d\sigma(x) d\sigma(y) = c_m / \sqrt{d_m}$, so $c_m \ge 0$ for all $m$.
3. **Polynomial choice $f(t) = (t - s) F(t)^2$ of degree $2k + 1$ (`RE-DERIVED`):**
   Let $\lambda$ be the largest zero of $q_{k+1}$ and $F(t) = \sum_{j=0}^k q_j(\lambda) q_j(t)$ ($\deg F = k$). By interlacing of orthogonal-polynomial zeros and positive leading coefficients, $q_j(\lambda) > 0$ for all $0 \le j \le k$. Christoffel–Darboux at $q_{k+1}(\lambda) = 0$ gives $(t - \lambda) F(t) = a_{k+1} q_k(\lambda) q_{k+1}(t)$, so
   $$f(t) = a_{k+1} q_k(\lambda) q_{k+1}(t) F(t) + (\lambda - s) F(t)^2.$$
   - For $s < \lambda$, both terms have nonnegative $q$-expansions (by step 2 and $a_{k+1}, q_j(\lambda), \lambda - s > 0$).
   - The first term has $\nu$-mean $0$ since $\deg F = k < k + 1$; hence $f_0 = (\lambda - s) \sum_{j=0}^k q_j(\lambda)^2 > 0$.
   - For $t \in [-1, s]$, $f(t) = (t - s) F(t)^2 \le 0$.
   - Delsarte LP + Cauchy–Schwarz: $M^2 f_0 \le \sum_{x, x' \in C} f(\langle x, x' \rangle) \le M f(1) = M(1 - s) F(1)^2 \le M(1 - s)(\sum_{j=0}^k q_j(\lambda)^2)(\sum_{j=0}^k q_j(1)^2)$, giving
     $$M \le \frac{1-s}{\lambda - s} \sum_{j=0}^k d_j = \frac{1-s}{\lambda - s} \left(\binom{n+k-1}{k} + \binom{n+k-2}{k-1}\right)$$
     (telescoping $d_j = \binom{n+j-1}{j} - \binom{n+j-3}{j-2}$ verified by induction for all $k \ge 1$).
4. **Recurrence coefficient & root asymptotics (`RE-DERIVED`):**
   From the standard Gegenbauer recurrence $(j+1)C_{j+1}^{(\alpha)} = 2(j+\alpha) t C_j^{(\alpha)} - (j+2\alpha-1)C_{j-1}^{(\alpha)}$ and norm ratio $h_j/h_{j-1} = (j+2\alpha-1)(j+\alpha-1)/(j(j+\alpha))$ at $\alpha = (n-2)/2$, the orthonormal recurrence $t q_j = a_{j+1} q_{j+1} + a_j q_{j-1}$ has
   $$a_j^2 = \frac{j(j + n - 3)}{(2j + n - 2)(2j + n - 4)} = \frac{1}{4}\cdot\frac{z^2 - (n-3)^2}{z^2 - 1} \qquad (z = 2j + n - 3).$$
   For $n \ge 4$, $(n-3)^2 - 1 \ge 0$, so $a_j$ is nondecreasing in $j$. (At $n = 3$, $a_j$ is decreasing, so $n \ge 4$ is genuinely needed and correctly stated.)
   The zeros of $q_{k+1}$ are the eigenvalues of the $(k+1) \times (k+1)$ Jacobi matrix $J_{k+1}$ with $0$ on the diagonal and $a_1, \dots, a_k$ on the super/sub-diagonal. Restricting to the last $L$ rows and columns ($2 \le L \le k + 1$, indices $k-L+1, \dots, k$) gives off-diagonal entries $a_{k-L+2}, \dots, a_k \ge a_{k-L+2}$ (exact index!). By Cauchy interlacing and the Rayleigh quotient on the positive Perron eigenvector $u_r = \sin(\pi r/(L+1))$ of the $L \times L$ path adjacency matrix, $\lambda \ge 2 a_{k-L+2} \cos(\pi/(L+1))$.
   Setting $k = \lceil \tau n \rceil$ ($\tau > 0$ fixed), letting $n \to \infty$ (so $k - L + 2 = \tau n + O_L(1)$ and $k \ge L - 1$ eventually), then $L \to \infty$ gives
   $$\liminf_{n \to \infty} \lambda \ge \frac{2\sqrt{\tau(1+\tau)}}{1 + 2\tau} = \sqrt{1 - (1 + 2\tau)^{-2}}.$$
   For $0 < \theta < \pi/2$, this strictly exceeds $s = \cos\theta$ iff $\tau > \rho := (1 - \sin\theta)/(2\sin\theta) > 0$. For any fixed $\tau > \rho$, $\lambda - s$ is bounded strictly away from $0$ for large $n$, so $(1/n)\log_2((1-s)/(\lambda-s)) \to 0$, while $\binom{n+k-1}{k} + \binom{n+k-2}{k-1}$ grows at rate $(1+\tau)\log_2(1+\tau) - \tau\log_2\tau$ by Stirling. Letting $\tau \downarrow \rho$ yields $\kappa(\theta)$.

### 1.2 Exact Range, Uniformity, Outside Results, and Independence from KL 1978
- **Exact range of angles proved:** Every fixed $\theta \in (0, \pi/2)$. (At $\theta = 0$, $\rho = \infty$; at $\theta = \pi/2$, $\rho = 0$ and the proof even gives $\limsup \le 0$.)
- **Uniformity in $\theta$:** Prop K proves a **pointwise** bound for each fixed $\theta \in (0, \pi/2)$ (not uniform in $\theta$). Theorem R3 does **not** need uniformity: for fixed $\varepsilon \in (0, 1/4)$, all $O_\varepsilon(1)$ length ranges use the single fixed angle $\varphi_\varepsilon = \arccos(1/2 + \varepsilon)$; $y \to \infty$ is taken first at fixed $\varepsilon$, then $\varepsilon \to 0$ using continuity of $\kappa$ at $60^\circ$.
- **Complete list of outside results used by Prop K (all standard textbook theorems):**
  1. Spherical harmonics: Addition Theorem and $\dim \mathcal{H}_j(S^{n-1}) = \binom{n+j-1}{j} - \binom{n+j-3}{j-2}$, plus orthogonality of $\mathcal{H}_j$ in $L^2(S^{n-1})$.
  2. Schur product theorem (entrywise product of PSD matrices is PSD).
  3. Orthogonal polynomials: Gegenbauer three-term recurrence and $L^2$-norm formula, interlacing of zeros, Christoffel–Darboux identity, and Jacobi-matrix characterization of zeros.
  4. Linear algebra: Cauchy interlacing (or Rayleigh quotient) and the largest eigenvalue $2\cos(\pi/(L+1))$ (with positive eigenvector) of the $L \times L$ path adjacency matrix.
  5. Asymptotics: Stirling's formula (or elementary binary-entropy upper bound on $\binom{n+k}{k}$).
- **Does Prop K prove everything Theorem R3 needs without citing KL 1978 or an equivalent bound?**  
  **YES.** Theorem R3 requires only $\limsup_{n\to\infty} (1/n) \log_2 A(n, \theta) \le \kappa(\theta)$ for fixed $\theta \in (0, \pi/2)$, which Prop K establishes completely from the textbook facts above. (Note: Referee 4's §3 is of course an exposition of the classical Levenshtein / Kabatiansky–Levenshtein LP method, not a new bound; it removes the citation dependency on the unread 1978 paper.)

---

## 2. Audit of Lemma C (Referee 4, §4.1) and Theorem R4 (Referee 4, §4.2)

### 2.1 Lemma C (`RE-DERIVED`)
- **Geometry & projection:** For fixed $0 < \theta < \theta' < \pi/2$, $0 < \sin(\theta/2)/\sin(\theta'/2) < 1$ defines a unique $\rho \in (0, \pi/2)$. For $\eta \in (0, \rho)$ and $x, x' \in T(w) = \{z \in S^{n-1} : \angle(z, w) \in [\rho - \eta, \rho]\}$, $\sin\alpha, \sin\alpha' > 0$, so writing $x = \cos\alpha \cdot w + \sin\alpha \cdot u$ ($u \in S^{n-2} \subset w^\perp$) yields $\langle u, u' \rangle \le (\cos\theta - \cos\alpha\cos\alpha')/(\sin\alpha\sin\alpha')$. At $\alpha = \alpha' = \rho$, this equals $1 - (1-\cos\theta)/\sin^2\rho = 1 - 2\sin^2(\theta'/2) = \cos\theta' < \cos\varphi < 1$ for any fixed $\varphi \in (0, \theta')$. Continuity at $(\rho, \rho)$ gives $\eta_0(\theta, \theta', \varphi) > 0$ such that $\eta < \eta_0 \implies \langle u, u' \rangle \le \cos\varphi < 1$, forcing $u \neq u'$ and $|C \cap T(w)| \le A(n-1, \varphi)$ for every $w \in S^{n-1}$.
- **Integral lower bound:** $\int_0^\pi \sin^{n-2}t \, dt \le \pi$ (since $\sin t \le 1$), and since $\sin t$ is increasing on $[\rho - \eta, \rho] \subset (0, \pi/2)$, $\int_{\rho-\eta}^\rho \sin^{n-2}t \, dt \ge \int_{\rho-\eta/2}^\rho \sin^{n-2}t \, dt \ge (\eta/2)\sin^{n-2}(\rho-\eta/2)$. Thus $\mu \ge (\eta/(2\pi))\sin^{n-2}(\rho-\eta/2)$ holds unconditionally with no asymptotics needed.
- **Averaging & order of limits:** Rotational invariance gives $\mathbb{E}_w[|C \cap T(w)|] = |C|\mu \le A(n-1, \varphi)$. Fixing $\varphi < \theta'$ and $\eta < \eta_0(\varphi)$, letting $n \to \infty$ (with $n - 1 \ge 4$ for Prop K) gives $\limsup (1/n)\log_2 A(n, \theta) \le \kappa(\varphi) - \log_2 \sin(\rho - \eta/2)$. Letting $\eta \downarrow 0$ first (critical, since $\eta_0$ depends on $\varphi$), then $\varphi \uparrow \theta'$ (using continuity of $\kappa$), yields $\kappa(\theta') + \log_2(\sin(\theta'/2)/\sin(\theta/2))$. **100% rigorous.**

### 2.2 Theorem R4 (`RE-DERIVED` + `CERTIFIED`)
- **Optimization & existence of $\theta^*$:** $g(\theta') = \kappa(\theta') + \log_2(2\sin(\theta'/2))$ is continuous on $[60^\circ, 90^\circ)$, with $g(60^\circ) = \kappa(60^\circ) \approx 0.401414$ and $\lim_{\theta' \uparrow 90^\circ} g(\theta') = 0 + \log_2(\sqrt{2}) = 1/2 > \kappa(60^\circ)$. Since $g(\arccos 0.454) < 0.400945 < \kappa(60^\circ)$, the minimum $\kappa^* = g(\theta^*)$ is attained at some $\theta^* \in (60^\circ, 90^\circ)$, with $\kappa^* > 0$.
- **Different vector lengths & small supports:** Inheriting Lemma S2 and R3's verified inner-product bound $\langle x, x' \rangle < (|x|^2 + |x'|^2)/4 + \log X$ (taken from Referee 4's §2.1 and §2.3, which were already refereed), choosing $\varepsilon \in (0, 1/4)$ with $h(\varepsilon) + \varepsilon < \kappa^*$ gives:
  - $|U| \le \varepsilon N$: $\le 2^{(h(\varepsilon)+\varepsilon)N}$ solutions.
  - $|U| > \varepsilon N$: squared lengths $|x|^2 = \theta(U) \in [\varepsilon y/2, 2y]$ for large $y$ (PNT), split into $O_\varepsilon(1)$ geometric ranges $[R, (1+\varepsilon)R)$. Within each range, $\langle x, x' \rangle / (|x||x'|) < 1/2 + \varepsilon/2 + (\log X)/R \le 1/2 + \varepsilon < 3/4 < 1$ for large $y$ (including when $\langle x, x' \rangle \le 0$). Thus distinct solutions map to distinct unit vectors at angle $\ge \varphi_\varepsilon = \arccos(1/2 + \varepsilon) \in (0, 60^\circ)$.
  - Applying Lemma C at $(\varphi_\varepsilon, \theta^*)$ to each of the $O_\varepsilon(1)$ ranges gives $\limsup_{y\to\infty} (1/N)\log_2(\text{solutions}) \le E_\varepsilon = \kappa(\theta^*) + \log_2(\sin(\theta^*/2)/\sin(\varphi_\varepsilon/2)) > \kappa^* > h(\varepsilon) + \varepsilon$, and letting $\varepsilon \downarrow 0$ sends $E_\varepsilon \downarrow \kappa^*$.
- **Independent Outward-Rounded Interval Certification (`COMPUTED`, `referee_verify.py`, 60-digit `Decimal` with `ROUND_FLOOR`/`ROUND_CEILING`, exact 130-digit squaring check for `sqrt`, argument-reduced `atanh` series with explicit tail bound):**
  - $\kappa(60^\circ) \in [0.401413546085729,\, 0.401413546085729] < \log_2(1.321) \in [0.401630466584741,\, 0.401630466584741]$.
  - $g(\arccos 0.454) \in [0.400944233358968,\, 0.400944233358968] < 0.400945 < \log_2(1.3204) \in [0.400975043673087,\, 0.400975043673087]$.
  - **Global lower bound on $\kappa^*$** (200 coarse + 11,600 refined cells covering $\cos\theta' \in [0, 0.5]$ without gaps): $\kappa^* \ge 0.400878475470 > \log_2(1.3203) \in [0.400865777566253,\, 0.400865777566253]$, independently certifying that $1.3203$ is unreachable by Theorem R4.

---

## 3. Sanity & Falsification Checks (`COMPUTED`, `referee_verify.py`)

1. **Direct polynomial test of Prop K (`f(t) = (t-s)F(t)^2`):** Checked `(n, k, s) ∈ {(4,3,0.5), (5,4,0.5), (8,5,0.5), (4,5,(1+√5)/4)}`. In all 4 cases: $q_{k+1}(\lambda) = 0$, $q_j(\lambda) > 0$ ($j \le k$), $\max_{[-1,s]} f \le 0$, every Gegenbauer coefficient $f_m \ge 0$, and $f_0$ matches $(\lambda - s)\sum q_j(\lambda)^2$ to 8+ digits.
2. **Known spherical codes across multiple angles (floating-point check):**
   - Kissing numbers ($60^\circ$): $D_4$ ($24 \le 33.80$), $D_5$ ($40 \le 64.66$), $E_6$ ($72 \le 120.14$), $E_7$ ($126 \le 226.24$), $E_8$ ($240 \le 461.00$), $\Lambda_{16}$ ($4320 \le 23500.28$), $\Lambda_{24}$ ($196560 \le 629190.21$) — reproduces Referee 4's check 4.
   - Other angles: 600-cell in $\mathbb{R}^4$ ($36^\circ$: $120 \le 184.25$), cross-polytopes at $90^\circ$ ($n=4: 8 \le 10.00$, $n=8: 16 \le 25.46$, $n=24: 48 \le 122.47$), regular simplex in $\mathbb{R}^8$ ($\cos\theta = -1/8$: $9 \le 21.16$).
3. **Asymptotic falsification check against Chabauty–Shannon–Wyner lower bound ($-\log_2\sin\theta$):** Across $\theta \in \{10^\circ, 20^\circ, 30^\circ, 45^\circ, 55^\circ, 60^\circ, 62^\circ, 62.9975^\circ, 63.01^\circ, 70^\circ, 80^\circ, 89^\circ\}$, $-\log_2(\sin\theta) < \text{Lemma C} \le \kappa(\theta)$ holds strictly everywhere, with the Lemma C crossover confirmed near $62.9975^\circ$ (no improvement for $\theta \ge \theta^*$).
4. **What these tests do NOT show:** Finite spherical-code checks only test specific small $(n, \theta)$ in floating point and cannot prove the $n \to \infty$ asymptotic bound, the recurrence monotonicity for all $n$, or the Erdős #307 reduction (S2 + size balance). Similarly, checking against $-\log_2\sin\theta$ only rules out gross sign/factor errors (e.g., $\theta$ vs $\theta/2$ confusion); it does not prove sharpness or establish anything about the existence of #307 solutions.

---

## 4. Minor Expositional Notes (Optional, None Affects Any Verdict)

1. **Referee 4, §3, "Asymptotics" paragraph (Prop K):** *"Keep only its last $L$ rows and columns."* Implicitly requires $2 \le L \le k + 1$, which holds for any fixed $L \ge 2$ once $n$ is sufficiently large since $k = \lceil \tau n \rceil \to \infty$. Smallest clarification: add "(for fixed $L \ge 2$ and $n$ large enough that $k + 1 \ge L$)".
2. **Referee 4, §4.1, end of the proof (Lemma C):** Applying Prop K to $A(n-1, \varphi)$ uses $n - 1 \ge 4$, i.e. $n \ge 5$, automatic in the $n \to \infty$ limit. No change required.
3. **Referee 4's `ADDENDUM.md`:** Both corrections (replacing the erroneous *Acta Arith.* 111 mention with Helfgott 2004 *Acta Arith.* 115, and listing `ADDENDUM.md` in §8) are clean and do not affect Prop K, Lemma C, or Theorem R4. [Editor: the second correction only concerned the list of files and is not in the public copy of the addendum.]

---

## 5. Provenance Summary

- **Re-derived by hand:** All of Prop K (finite bound, $a_j^2$, Jacobi submatrix index $k-L+2$, root asymptotics, binomial rate), all of Lemma C (projection geometry, integral lower bound, limit order), and all of Theorem R4 (existence of $\theta^*$, length slicing, limit order).
- **Computed & certified (`referee_verify.py` → `referee_verify.out`):** 60-digit outward-rounded Decimal interval certificates for $\kappa(60^\circ) < \log_2 1.321$, $\kappa^* \le g(\arccos 0.454) < 0.400945 < \log_2 1.3204$, and $\kappa^* \ge 0.400878 > \log_2 1.3203$; floating-point checks of $f(t)$ coefficients, 12 known spherical codes, and the CSW lower bound across $[10^\circ, 89^\circ]$.
- **Taken from earlier refereed work / standard textbooks:** Lemma S2 and R3's inner-product inequality (Referee 4's §2.1 and §2.3, previously refereed); textbook theorems listed in §1.2; known kissing numbers and 600-cell/cross-polytope/simplex sizes.
