# Research Problem: Resolve Morell–Skutella Conjecture 1

## 1. Standards of rigor

Do not treat a public announcement, model transcript, computational output, or citation as correct merely because it is presented confidently. Distinguish clearly between established theorems, conjectures, computational evidence, unverified public claims, and speculative ideas. Any claimed proof or counterexample must be independently checkable.

---

## 2. Problem setting

Let $D = (V, A)$ be a finite **directed acyclic graph** with a common source $s \in V$, terminals $t_1, \dots, t_k \in V$, and positive demands $d_1, \dots, d_k \in \mathbb{R}_{>0}$. Define

$$d_{\max} := \max_{i \in [k]} d_i.$$

The acyclicity assumption is part of the original Morell–Skutella setting. It is important for the lower-bound statement: if directed cycles were allowed, arbitrary fractional circulations could increase $x_a$ on cycle arcs even though no demand-routing unsplittable flow needs to use those arcs.

A **fractional flow** is a vector $x \in \mathbb{R}_{\geq 0}^{A}$ satisfying

$$
x(\delta^{\mathrm{in}}(v)) - x(\delta^{\mathrm{out}}(v)) =
\begin{cases}
d_i & \text{if } v = t_i, \\[1mm]
-\sum_{i=1}^{k} d_i & \text{if } v = s, \\[1mm]
0 & \text{otherwise,}
\end{cases}
$$

where $\delta^{\mathrm{in}}(v)$ and $\delta^{\mathrm{out}}(v)$ denote the arcs entering and leaving $v$, and $x(B) := \sum_{a \in B} x_a$. Equivalently, there are commodity flows routing $d_i$ units from $s$ to $t_i$ whose aggregate arc loads equal $x$.

An **unsplittable flow** chooses one directed $s$–$t_i$ path $P_i$ for each commodity. Its aggregate arc loads are

$$y_a = \sum_{i \,:\, a \in P_i} d_i \qquad \text{for every } a \in A.$$

---

## 3. The conjecture

**Conjecture 1 (Morell & Skutella).** For every fractional flow $x$, there exists an unsplittable flow $y$ such that

$$x_a - d_{\max} \;\leq\; y_a \;\leq\; x_a + d_{\max} \qquad \text{for every } a \in A.$$

This is a purely load-based statement; it imposes no cost requirement. The weak inequalities are the formulation used in the published Morell–Skutella paper.

---

## 4. The task

**Resolve Conjecture 1: prove it or disprove it.**

Use any mathematical or computational approach. You may reformulate the conjecture, identify an equivalent statement, prove a stronger theorem, discover a new structural principle, or construct an explicit counterexample. Do not restrict the investigation to the techniques, formulations, or examples discussed below.

A **counterexample** must provide a finite DAG (necessarily nonplanar and non-series-parallel, by the results in §5), explicit positive demands, and an explicit feasible fractional flow $x$, such that every choice of one $s$–$t_i$ path per commodity violates at least one of the two-sided bounds. The certificate must account for all directed paths actually present in the graph; nonexistence of a valid routing may be verified by exhaustive enumeration, SAT, constraint programming, or mixed-integer programming.

A **proof** must handle every fractional flow on every finite single-source DAG. A constructive polynomial-time proof would be stronger than a purely existential one, but either resolves the conjecture.

Clearly distinguish rigorous results from computational evidence, conjectural ideas, and failed approaches. Do not claim a resolution unless it is independently checkable.

---

## 5. Known results

### 5.1 Upper bound alone

Dinitz, Garg & Goemans proved that every fractional flow $x$ admits an unsplittable flow $y$ with $y_a \leq x_a + d_{\max}$ for every arc. Their proof is algorithmic.

### 5.2 Lower bound alone

Morell & Skutella proved that every fractional flow $x$ admits an unsplittable flow $y$ with $y_a \geq x_a - d_{\max}$ for every arc. They also show this additive error is essentially tight for the one-sided lower-bound problem: for every $\varepsilon > 0$ there is an instance for which no unsplittable flow satisfies $y_a \geq x_a - d_{\max} + \varepsilon$ on every arc.

### 5.3 Simultaneous bounds with a factor-2 loss

For arbitrary demands, Morell & Skutella proved the weaker simultaneous guarantee

$$\frac{x_a}{2} - d_{\max} \;\leq\; y_a \;\leq\; 2x_a + d_{\max} \qquad \text{for every } a \in A.$$

Both sides can be controlled simultaneously, but the best known general theorem loses a multiplicative factor of 2. It is unknown whether this factor reflects a genuine obstruction or only the limits of existing techniques.

### 5.4 Divisibility-chain demands

If the demands can be ordered so that $d_k \mid d_{k-1} \mid \cdots \mid d_1$, Morell & Skutella proved that every fractional flow is a convex combination of unsplittable flows satisfying the two-sided $d_{\max}$ bounds. Consequently Conjecture 1 (and the stronger Conjecture 2 of §6) holds for this demand class.

### 5.5 Planar DAGs

Traub, Vargas Koch & Zenklusen proved Conjecture 1 for planar single-source DAGs. They also proved a cost-preserving planar result with additive error $2d_{\max}$ rather than $d_{\max}$. Consequently, **any counterexample to Conjecture 1 must be nonplanar.**

### 5.6 Series-parallel digraphs

Majthoub Almoghrabi, Skutella & Warode proved a stronger result for series-parallel digraphs, even for multiflow instances with different source–sink pairs: every fractional multiflow is a convex combination of unsplittable multiflows whose load on every arc differs from the original by **strictly less than** $d_{\max}$. Consequently, a counterexample to Conjecture 1 must also lie outside the series-parallel class.

### 5.7 Recovering cost control from Conjecture 1

Swamy, Traub, Vargas Koch & Zenklusen proved that Conjecture 1 would imply a cost-preserving result with additive error $2d_{\max}$: assuming Conjecture 1, for any nonnegative arc costs $c$ there exists an unsplittable flow $y$ with $c(y) \leq c(x)$ and

$$x_a - 2d_{\max} \;\leq\; y_a \;\leq\; x_a + 2d_{\max} \qquad \text{for every } a \in A.$$

Thus Conjecture 1 remains consequential even though the exact cost formulations with error $d_{\max}$ are false (§6).

---

## 6. The related cost conjectures — and their refutation

Two stronger, cost-aware statements surround Conjecture 1. Both are refuted by the instance in the Appendix.

**Goemans' cost conjecture.** Given nonnegative arc costs $c$ and a fractional flow $x$, there exists an unsplittable flow $y$ with $y_a \leq x_a + d_{\max}$ for every arc and $c(y) \leq c(x)$, where $c(z) := \sum_{a} c_a z_a$. This is a cost-preserving strengthening of the Dinitz–Garg–Goemans theorem of §5.1.

**Morell–Skutella Conjecture 2.** Given arbitrary arc costs $c$ and a fractional flow $x$, there exists an unsplittable flow $y$ with $c(y) \leq c(x)$ **and** the two-sided bounds $x_a - d_{\max} \leq y_a \leq x_a + d_{\max}$ for every arc. This is equivalent, by convex separation, to the statement that $x$ lies in the convex hull of the unsplittable flows satisfying the two-sided bounds.

The logical implications are

$$\text{Conjecture 2} \implies \text{Goemans' cost conjecture} \qquad \text{and} \qquad \text{Conjecture 2} \implies \text{Conjecture 1},$$

and neither reverse implication follows automatically.

**Status:** the Appendix exhibits a small explicit instance on which Goemans' cost conjecture fails; consequently Conjecture 2 and its convex-combination formulation fail as well. Conjecture 1 **holds on that instance** and remains open in general. The refuted statements should not be re-targeted; they are included because the separation they exhibit — cost control and load control coming apart — is structural information about the problem.

---

## Appendix: a self-contained cost counterexample

An instance refuting Goemans' cost conjecture was publicly circulated on July 22, 2026 (reference [6]). The instance below is reproduced in self-contained form and **stands on its own merits regardless of whether it exactly matches the circulated construction**: §A.2 exhaustively checks all unsplittable routings relevant to the claimed separation, so its mathematical validity does not depend on the public announcement.

### A.1 Graph, demands, costs, and fractional routing

$$V = \{s, u, v, w, t_1, t_2, t_3\},$$

$$A = \{(s,t_1),\, (s,t_2),\, (s,u),\, (u,v),\, (u,t_3),\, (v,t_1),\, (v,w),\, (w,t_2),\, (w,t_3)\}.$$

Demands: $d_1 = 15$, $d_2 = 10$, $d_3 = 15$, so $d_{\max} = 15$. Nonzero arc costs: $c_{s t_1} = 2$, $c_{s t_2} = 3$, $c_{u t_3} = 2$; all other arcs cost zero.

Fractional routing:

- Commodity 1 (demand 15): $10$ units on $s \to t_1$, and $5$ units on $s \to u \to v \to t_1$.
- Commodity 2 (demand 10): $6$ units on $s \to t_2$, and $4$ units on $s \to u \to v \to w \to t_2$.
- Commodity 3 (demand 15): $10$ units on $s \to u \to t_3$, and $5$ units on $s \to u \to v \to w \to t_3$.

Aggregate fractional arc loads:

| arc | $st_1$ | $st_2$ | $su$ | $uv$ | $ut_3$ | $vt_1$ | $vw$ | $wt_2$ | $wt_3$ |
|-----|--------|--------|------|------|--------|--------|------|--------|--------|
| $x_a$ | 10 | 6 | 24 | 14 | 10 | 5 | 9 | 4 | 5 |

Fractional cost: $c(x) = 2 \cdot 10 + 3 \cdot 6 + 2 \cdot 10 = 58$.

Each terminal has exactly two directed paths from $s$:

- $t_1$: $\;s \to t_1$ (cost $2 \cdot 15 = 30$) or $s \to u \to v \to t_1$ (cost 0);
- $t_2$: $\;s \to t_2$ (cost $3 \cdot 10 = 30$) or $s \to u \to v \to w \to t_2$ (cost 0);
- $t_3$: $\;s \to u \to t_3$ (cost $2 \cdot 15 = 30$) or $s \to u \to v \to w \to t_3$ (cost 0).

Call the cost-30 options the **paid paths** and the alternatives the **free paths**. There are exactly $2^3 = 8$ unsplittable routings, and every routing's cost is $30 \times (\text{number of paid paths used})$.

### A.2 Verification of the cost counterexample

Any unsplittable routing of cost strictly less than 60 uses at most one paid path. There are four such routings:

1. **No paid paths.** All three commodities route through $s \to u$: $\;y_{su} = 15 + 10 + 15 = 40$, while $x_{su} = 24$. Violation: $y_{su} - x_{su} = 16 > 15 = d_{\max}$.
2. **Only commodity 1 paid.** Commodities 2 and 3 both cross $v \to w$: $\;y_{vw} = 10 + 15 = 25$, while $x_{vw} = 9$. Violation: $16 > d_{\max}$.
3. **Only commodity 2 paid.** Commodities 1 and 3 both cross $u \to v$: $\;y_{uv} = 15 + 15 = 30$, while $x_{uv} = 14$. Violation: $16 > d_{\max}$.
4. **Only commodity 3 paid.** All three commodities again cross $s \to u$: $\;y_{su} = 40$, $x_{su} = 24$. Violation: $16 > d_{\max}$.

Therefore every unsplittable flow satisfying $y_a \leq x_a + 15$ for all arcs uses at least two paid paths and has cost at least 60. This bound is attained (commodities 1 and 2 paid, commodity 3 free — verified admissible in §A.3). Hence

$$\min\bigl\{\, c(y) \;:\; y \text{ unsplittable},\;\; y_a \leq x_a + d_{\max} \;\forall a \,\bigr\} \;=\; 60 \;>\; 58 \;=\; c(x).$$

**The instance is a counterexample to Goemans' cost conjecture**, and therefore also to Conjecture 2 and its convex-combination formulation.

Robustness and consistency remarks:

- Every violation above equals exactly $16 = d_{\max} + 1$, so the refutation holds for both the weak ($\leq d_{\max}$) and strict ($< d_{\max}$) formulations of the congestion bound.
- The instance is **planar** — consistent with §5.5 only because the planar cost result carries $2d_{\max}$ slack.
- The instance is **not series-parallel**: suppressing the degree-2 terminals $t_1, t_2, t_3$ in the underlying undirected graph yields all six edges on $\{s, u, v, w\}$, so it is a subdivision of $K_4$ — the forbidden structure for series-parallel graphs. This is consistent with §5.6.

### A.3 Why the instance does not refute Conjecture 1

Choose the paid paths for commodities 1 and 2 and the free path for commodity 3. The resulting loads and deviations:

| arc | $st_1$ | $st_2$ | $su$ | $uv$ | $ut_3$ | $vt_1$ | $vw$ | $wt_2$ | $wt_3$ |
|-----|--------|--------|------|------|--------|--------|------|--------|--------|
| $y_a$ | 15 | 10 | 15 | 15 | 0 | 0 | 15 | 0 | 15 |
| $\lvert y_a - x_a \rvert$ | 5 | 4 | 9 | 1 | 10 | 5 | 6 | 4 | 10 |

Every deviation is at most $10 < d_{\max} = 15$, so this routing satisfies the two-sided Conjecture 1 bounds. (Exhaustive check: four of the eight routings satisfy them.) The instance therefore **separates** the cost and load formulations: Goemans' cost conjecture and Conjecture 2 fail on it, while Conjecture 1 holds on it.

Note the asymmetry this creates: any counterexample to Conjecture 1 must be nonplanar, yet this cost counterexample is planar. The instance may contain useful structural information, but it should not be assumed that modifying it is the best route to resolving Conjecture 1.

---

## Final directive

Resolve Conjecture 1. Prove it or disprove it. Do not assume that the cost counterexample or any existing technique is the correct route. **Solve it.**

---

## Primary references

1. Sarah Morell and Martin Skutella, *Single source unsplittable flows with arc-wise lower and upper bounds*, Mathematical Programming 192, 477–496 (2022); preliminary version at IPCO 2020. [local PDF](../references/morell-skutella-2022-arcwise-bounds.pdf)
2. Yefim Dinitz, Naveen Garg, and Michel X. Goemans, *On the Single-Source Unsplittable Flow Problem*, Combinatorica 19, 17–41 (1999); preliminary version at FOCS 1998. [local PDF](../references/dgg-1999-unsplittable.pdf)
3. Vera Traub, Laura Vargas Koch, and Rico Zenklusen, *Single-Source Unsplittable Flows in Planar Graphs*, SODA 2024, 639–668; arXiv:2308.02651. [local PDF](../references/traub-vargaskoch-zenklusen-planar.pdf)
4. Mohammed Majthoub Almoghrabi, Martin Skutella, and Philipp Warode, *Integer and unsplittable multiflows in series-parallel digraphs*, Mathematical Programming (2026), DOI 10.1007/s10107-026-02392-8; preliminary version at IPCO 2025, 427–441; arXiv:2412.05182. [local PDF](../references/almoghrabi-skutella-warode-series-parallel.pdf)
5. Chaitanya Swamy, Vera Traub, Laura Vargas Koch, and Rico Zenklusen, *Unsplittable Cost Flows from Unweighted Error-Bounded Variants*, SOSA 2026, 512–523; arXiv:2510.21287. [local PDF](../references/swamy-traub-vargaskoch-zenklusen-cost-flows.pdf)
6. Dmitry Rybin, public announcement of a counterexample to Goemans' cost conjecture, July 22, 2026: https://x.com/DmitryRybin1/status/2079904005652893709 (public post with linked model transcript). Cited for historical attribution only; the instance is verified directly and self-containedly in §A.2.
