# Resolution attempt: Morell–Skutella Conjecture 1

**Bottom line.** Conjecture 1 is **not resolved** here: we neither found a
counterexample nor a full proof. What this investigation produced, with the
epistemic status of each item clearly labeled:

*(The work has two acts: Act I — literature-informed partial theorems and a
broad certification campaign (§1–§4); Act II — a first-principles program
that produced a graph-free characterization of the conjecture, a
proved-then-refuted local-search reduction with structural fallout, and an
enumeration-free adversary that opened the previously-unsearchable
long-graph regime (§5a, NOTES-H1.md, THEOREM.md Theorem E).)*

1. **New rigorous partial results** (proofs in
   [the established-results compendium](../../proofs/Msverify/EstablishedBounds/Proof.md),
   modulo the published Morell–Skutella Theorem 4, whose statement we
   verified verbatim against the paper):
   - **Theorem A.** Conjecture 1 is **true for $k = 2$ commodities** — for
     every DAG, every pair of demands, every fractional flow.
   - **Theorem B.** Conjecture 1 is true whenever the $k-1$ *smallest*
     demands form a divisibility chain (no condition on the largest demand).
     This strictly extends the known divisible-demands case.
   - **Theorem C.** For arbitrary demands, every fractional flow admits an
     unsplittable flow with $|y_a - x_a| \le d_{\max} + \sum_{i \ge 3} d_{(i)}
     = \sum_i d_i - d_{(2)}$ ($d_{(i)}$ = $i$-th largest demand) — a
     nontrivial graph-independent purely additive two-sided bound,
     improving the trivial total-demand bound by the second-largest demand
     (the best previous simultaneous bound lost a multiplicative factor 2;
     to our knowledge no nontrivial purely additive improvement appears in
     the directly relevant literature reviewed). For $k = 3$:
     $|y_a - x_a| \le d_{\max} + d_{\min}/3$ (Corollary D′, via optimizing
     the divisibility-chain base over the reals).
   - To our knowledge, none of these statements appears in the directly
     relevant literature reviewed (the five reference papers, plus a live
     search that surfaced Liu–Reis 2025); a short-argument result like
     Theorem A could exist under other terminology, so priority should be
     checked with specialists before public claims.
2. **Exact verification of the Appendix cost counterexample**
   (`code/verify_appendix.py`, pure rational arithmetic): all claims of §A
   hold — Goemans' cost conjecture and MS Conjecture 2 fail on it, while
   Conjecture 1 holds on it (4 of 8 routings admissible; best deviation 6).
3. **A large computational campaign** that certifies, instance by instance,
   that Conjecture 1 holds for **all fractional flows** on each tested
   instance (not merely sampled flows) — including every hard gadget known
   from the literature, and thousands of random and structured nonplanar
   candidates. **No counterexample was found**; the adversary value
   $t^\star = \max_x \min_{\text{routings}} \max_a \text{violation}$ hit its
   theoretical ceiling $0$ (tightness) on many instances but was never
   positive.

The searched region and the partial theorems considerably shrink where a
counterexample could live (see §4). Everything below distinguishes rigorous
results from computational evidence.

---

## 1. What was verified rigorously

### 1.1 The Appendix instance (§A of the problem statement)

`code/verify_appendix.py` re-derives, in exact `Fraction` arithmetic, with
exhaustive routing enumeration (8 routings):

- the stated fractional loads and $c(x) = 58$;
- each terminal has exactly two paths;
- every routing with $y \le x + d_{\max}$ costs $\ge 60 > 58$, and 60 is
  attained ⇒ **Goemans' cost conjecture and Conjecture 2 fail** on the
  instance;
- exactly 4 of the 8 routings satisfy the two-sided bounds; the §A.3 routing
  has max deviation $10 < 15$, and the best routing achieves $6$ ⇒
  **Conjecture 1 holds** on the instance.

One minor addendum to the problem statement: §A.3 exhibits the routing with
deviation 10; the actual optimum over routings is 6 (routing: commodity 1
paid, commodity 2 free, commodity 3 paid).

### 1.2 New partial theorems

See [the established-results compendium](../../proofs/Msverify/EstablishedBounds/Proof.md)
for full statements and proofs. The proof
technique: round the demands **bottom-up along the sorted order** into a
divisibility chain ($e_k = d_k$, $e_i = \lfloor d_i / e_{i+1}\rfloor e_{i+1}$),
apply Morell–Skutella's divisible-demands theorem to the rescaled flow
$x' = \sum_i (e_i/d_i) x^i$, and route the **original** demands on the same
paths. Each residual $\rho_i = d_i - e_i$ changes any arc load and any arc
target by at most $\rho_i$, so the deviation telescopes to
$e_1 + \sum_{i<k} \rho_i$. Since $e_1 + \rho_1 = d_1 = d_{\max}$ exactly, the
budget closes with zero slack whenever all *other* residuals vanish — which
is precisely the hypothesis of Theorem B, and automatic for $k = 2$.

The reduction's accounting is additionally machine-validated in exact
arithmetic on hundreds of random instances (`code/test_k2_theorem.py`):
every routing that is good for the rounded instance is good for the original.

---

## 2. Computational methodology (evidence, not proof)

### 2.1 The per-instance adversary

For a fixed instance (graph + demands), Conjecture 1 quantifies over all
fractional flows. `code/usflow.py` implements an exact-in-structure MILP
adversary for this inner problem:

$$t^\star \;=\; \max_{x \text{ fractional flow}} \; \min_{\text{routing } r} \; \max_{a}\; \max\big( y^r_a - x_a - d_{\max},\; x_a - y^r_a - d_{\max} \big).$$

- $x$ ranges over the **entire** flow polytope via per-commodity path
  variables; routings are enumerated exhaustively (vectorized) for the
  best-response step; the MILP grows a working set of routings by cutting
  planes (each iteration adds the exact best-response routing), so
  termination with $t^\star \le 0$ **certifies the conjecture on that
  instance for every fractional flow** — up to floating-point tolerance.
- In **variable-demand mode** the demands are decision variables too
  (normalized $d_{\max} = 1$, each $d_i \in [0.05, 1]$, each commodity taking
  a turn as the maximal one), so a single certificate covers *all demand
  vectors* for the graph/terminal assignment (down to the 5% floor).
- Any $t^\star > 0$ candidate is **rationalized and re-verified in exact
  arithmetic by exhaustive enumeration** before being called a
  counterexample. (No candidate ever survived — in fact none was ever
  produced even in floats.)
- Solver: HiGHS via `highspy` with explicit tolerances; big-$M$ indicator
  formulation with per-routing violation-option pruning (proved
  sign-preserving in the code comments).
- **Scaling** (`code/pcampaign.py`): after the initial sequential campaigns,
  the search was re-run and extended through a parallel driver (10 worker
  processes; ~8× throughput), with an LP-relaxation pre-screen (the LP
  optimum upper-bounds the MILP optimum, so LP $\le 0$ already certifies),
  dual-bound sign-stopping (the solver halts once the dual bound proves
  $t^\star \le 0$ — a valid certificate without full optimization),
  arc-specific big-$M$ constants, and Weisfeiler–Lehman-hash deduplication
  of isomorphic random instances (dedup can only skip work, never affect
  reported runs). A/B verification: 25/25 verdict agreement between old and
  new solver settings, plus all regressions and controls below.
- **Positive controls** (`code/test_controls.py`): with the allowed
  deviation artificially shrunk to $d_{\max}/2$, the adversary detects the
  violations that must then exist on the literature tightness families, with
  exactly the theoretically predicted magnitudes ($4/5 - 1/2 = 0.3$ on MS
  Fig. 3 with $k=4$; $3/4 - 1/2 = 0.25$ on DGG Fig. 5 with $q=4$), and
  certifies `holds` again at the true bound. The vectorized best-response
  enumeration is unit-tested against brute force. So a silent
  false-`holds` failure mode is excluded to the extent these controls cover.

**Exact upgrade (flagship instances):** for the appendix instance and the
literature gadget families, the adversary's worst-case flow $x^\star$ was
rationalized and a bound-respecting routing verified to exist by exhaustive
enumeration in pure rational arithmetic (`code/exact_upgrade.py`,
`results/exact-upgrade.md`) — all pass, with strictly negative exact
violations.

**Epistemic status:** a `holds` verdict is floating-point numerical evidence
(solver tolerances ~$10^{-6}$; violations in genuine counterexamples with
small integer demands would be bounded away from 0, cf. the $+1$ margins in
the Appendix instance). A hypothetical counterexample verdict would have been
exact. So the campaign can *find* counterexamples rigorously but *excludes*
them only numerically.

### 2.2 What was searched

Families (generators in `code/gen.py`, driver `code/campaign.py`, directed
search `code/evolve.py`):

- **Literature gadgets** (with variable demands): MS Fig. 3 lower-bound-tight
  family; DGG Fig. 5 upper-bound-tight family; **MS Fig. 4** "shortcut vs.
  shared highway" (nonplanar for $m \ge 3$, breaks the DGG technique — the
  natural first place to look); TVZ-Fig.-1-style switch-chain networks with
  2–3 rows (maximal interleaving — the structure whose absence makes planar
  provable); variants with extra arcs, staggered terminals, double highways.
- **Structured zoo**: complete DAGs on 5–7 nodes (dense, nonplanar,
  non-series-parallel), $K_{3,3}$-based layered crossbars, appendix graph +
  nonplanarizing arcs, subset-design gadgets (a shared arc per pair/triple of
  commodities).
- **Random DAGs**: 6–13 nodes, various densities, $k \in \{2,\dots,5\}$,
  non-divisibility-chain demand patterns.
- **Path-built instances**: unions of few random paths per commodity — the
  restricted-path, high-sharing regime where a counterexample must live.
- **Focused frontier ($k=3$)**: demands with $d_3 \nmid d_2$ — by Theorem B
  the *only* open $k=3$ demand regime.
- **Evolutionary search**: population of tight ($t^\star = 0$) instances,
  mutated (arc add/remove incl. parallel arcs, terminal rewiring, demand
  changes, arc subdivision), selecting for high $t^\star$ — probing the
  boundary for any mutation pushing $t^\star$ positive.

Results table: see §3 (final counts) and `results/log-*.jsonl` (one JSON line
per adversary run: instance, status, $t^\star$, iterations, time).

---

## 3. Campaign results

**Final tally (2026-07-23; regenerate with `python3 code/tally.py`):**
4,694 adversary runs produced **3,837 solver-certified `holds` verdicts**
across **3,109 distinct instances**. Each completed fixed-instance verdict
covers the entire fractional-flow polytope of that instance, modulo
floating-point solver tolerances. Of these instances, 223 were
additionally certified over all normalized demand vectors in the tested
domain ($d_i \in [0.05, 1]$ after scaling $d_{\max}$ to 1). Another 857
runs reached solver or time budgets; 496 instances remained unresolved,
with the certification gaps concentrated in MILP-hard families (complete
DAGs, path-built instances, long layered graphs) — on none of them was
any candidate ever produced. **No counterexample candidate was produced,
even in floating point.** The maximum reported adversary value among
completed runs was numerically 0, attained on tight instances.

The enumeration-free adversary additionally produced 120 long-graph
instance-level `holds` verdicts in a regime inaccessible to path
enumeration. Separately, 141 adversarially constructed long-graph flows
arising from the local-search investigation (plus 28 margin-strict ones)
were verified to admit satisfying routings.

**No counterexample candidate was ever produced.** Every completed adversary
run ended `holds` ($t^\star \le 0$) or hit a solver/time limit
(`inconclusive` — retried where feasible; early inconclusives were a solver
bug, fixed by moving to direct HiGHS with explicit tolerances). Many
instances sit exactly at $t^\star = 0$: the weak inequalities are tight
there, exactly as the known tightness results predict (MS Fig. 3 etc.), and
consistent with the conjecture being *sharp but true* on the searched space.

See `results/SUMMARY.md` for the final tally.

---

## 4. Where a counterexample must live (rigorous constraints)

Combining the literature with the new theorems, any counterexample instance
$(D, s, t_i, d_i, x)$ must satisfy **all** of:

| constraint | source |
|---|---|
| $D$ nonplanar | Traub–Vargas Koch–Zenklusen 2024 |
| $D$ not series-parallel | Almoghrabi–Skutella–Warode 2025 |
| $k \ge 3$ commodities | **Theorem A (this work)** |
| the $k-1$ smallest demands do **not** form a divisibility chain — equivalently, some adjacent pair $(d_{i+1}, d_i)$, $i \ge 2$, in the sorted tail fails divisibility (for $k=3$: simply $d_3 \nmid d_2$) | **Theorem B (this work)** |
| the violation is $\le \sum_{i=2}^{k-1} (d_i \bmod e_{i+1})$; for $k=3$ it is at most $\min\big(d_2 \bmod d_3,\; d_3 - \tfrac{d_2}{\lceil d_2/d_3\rceil}\big) \le d_{\min}/3$ | **Theorem C / Corollaries D, D′ (this work)** |
| the graph restricted to each commodity's paths must interleave heavily: pairwise arc-sharing patterns realizing high linear discrepancy | TVZ Fig. 1 analysis; §5 below |

The violation cap is notable: for three commodities a counterexample can
violate the bound by less than $d_2 \bmod d_3$ — e.g. with demands
$(4,3,2)$, by less than 1 while $d_{\max}=4$. The conjectured inequality can
fail, if at all, only by a sliver.

## 5a. The first-principles program (Act II)

After the campaign, the investigation was rebuilt from first principles
(no reliance on literature techniques), producing four items:

1. **Theorem E (rigorous; THEOREM.md).** A graph-free characterization:
   Conjecture 1 is *equivalent* to a statement about ordered,
   splice-closed abstract path systems — a finite ground set with a
   linear order, path sets closed under prefix∘suffix splicing at common
   elements. All graph theory is scaffolding; *order + splice closure* is
   the entire content. Constructive in both directions (counterexamples
   translate). Any future proof needs only these two axioms.

2. **A proved reduction, then a margin-certified refutation (NOTES-H1.md).**
   Local minima of the potential $\Phi = \sum_a (y_a - x_a)^2$ under
   single-commodity moves are exactly the equilibria of a congestion game;
   a perturbation argument *proves* that if strict local minima always
   respected the bounds, Conjecture 1 would follow. This hypothesis
   survived 40,000+ random descents, exhaustive local-minima censuses at
   MILP-adversarial flows, and a direct LP attack on short graphs (454
   violating *weak* minima found — every one a plateau artifact, never
   strict) — and was then **refuted on long layered graphs**, in two
   stages: first as an algorithmic statement (141 configurations trapping
   strict-improvement descent; external review correctly noted these were
   weak minima only, confirmed by a slack audit), then decisively via a
   margin-strict LP (28 certificates of violating local minima with
   quantitative strictness margin, independently re-verified). Every one
   of these flows still admits a satisfying routing — Conjecture 1
   intact, local search defeated. Minimax descent fails there too.
   Conclusion, with the mechanism identified (escape strength decays with
   cycle length): **the tested single-commodity descent schemes cannot
   prove Conjecture 1; a successful local-search proof would need
   substantially different (plausibly nonseparable or coordinated)
   machinery** — consistent with the planar and series-parallel proofs
   both being global.

3. **The long-graph blind spot, opened (bigadv.py).** All
   path-enumeration methods (including Act I's adversary) are blind to
   long graphs, exactly where local obstructions live. An
   enumeration-free adversary — compact routing-feasibility MIP as the
   best-response oracle inside a sound disjunctive cutting-plane loop,
   validated 12/12 + appendix against the enumeration adversary — now
   certifies/hunts there directly. Long-graph campaign results in
   `results/bigadv-long-*.jsonl` (no counterexample found as of the final
   tally; see SUMMARY.md).

4. **Deep-hole structure (holes.py).** At adversarially-extremal flows on
   tight instances, the census of all local minima and tight-arc patterns
   is catalogued in `results/holes.jsonl` — raw material for the
   coordinated-move invariant that item 2 shows is required.

## 5. Structural analysis (conjectural / interpretive)

**Discrepancy reformulation.** On a single-source DAG every fractional flow
lies in the Minkowski sum $P = \sum_i d_i \cdot \mathrm{conv}(\mathcal P_i)$
of the scaled path polytopes, and unsplittable flows are the points
$\sum_i d_i \chi^{P_i}$. Conjecture 1 says: *this "vertex mesh" is a
$d_{\max}$-net of $P$ in $\ell_\infty$*. This is a linear-discrepancy
statement for the arc–path incidence system.

**The two-path case, precisely.** If commodity $i$ has exactly two paths
$A_i, B_i$ and we restrict routings to designated paths, then with
$\sigma_{a,i} := \mathbf 1[a \in B_i] - \mathbf 1[a \in A_i] \in \{-1,0,1\}$
and fractional splits $\lambda_i \in [0,1]$, Conjecture 1 on such an
instance is exactly the statement that the matrix
$M = (\sigma_{a,i} d_i)_{a,i}$ has **linear discrepancy $\le d_{\max}$ in
$\ell_\infty$**: for every $\lambda$ there is $z \in \{0,1\}^k$ with
$\|M(z - \lambda)\|_\infty \le d_{\max}$. For arbitrary sign matrices this
is false (discrepancy grows like the number of commodities); Conjecture 1
asserts it for the sign matrices realizable as DAG arc–path incidences,
*with the caveat that non-designated (crossover) paths only help the
router*. The realizability constraint is therefore the heart of the matter:

**Why naive counterexamples fail — crossover closure.** For a general 0/1
matrix, linear discrepancy grows with the number of columns (the all-subsets
matrix has discrepancy $\Theta(k)$), and TVZ's Fig. 1 is precisely an attempt
to realize the all-subsets system as a DAG (one arc per demand-pattern
combination). It fails to refute the conjecture because realizing shared arcs
in a DAG *creates new paths*: if $P$ (commodity $i$) and $Q$ (commodity $j$)
share arc $a$, then prefix$(P,a)\,\cdot\,$suffix$(Q,a)$ is again a valid
path for commodity $j$. Arc-sharing — the resource that drives discrepancy
up — automatically enlarges the routing sets — which drives discrepancy
down. Every gadget we tried (and every gadget in the literature) is defeated
by exactly this mechanism; our adversary exploits the mixed paths
automatically, which is why even the maximally-interleaved switch chains
certify `holds`. A proof of Conjecture 1 would need to make this trade-off
quantitative in general; the planar and series-parallel proofs can be read as
doing exactly that in geometrically ordered situations (non-crossing path
decompositions / 2-commodity swaps).

**Why the cost counterexample does not extend.** The Appendix instance beats
*cost* by making all cheap routings congested; but Conjecture 1 imposes no
cost, and the adversary is free to use expensive-but-balanced routings. The
separation of the two conjectures on the same 9-arc instance (§1.1) is, in
our reading, evidence that load-balancing on DAGs is more robust than
cost-plus-load balancing — consistent with, but of course not proof of,
Conjecture 1.

## 6. Honest limitations

- The general conjecture ($k \ge 3$, non-chain demand tails, nonplanar
  graphs) remains **open**. Our additive bound leaves a gap of
  $\sum_{i\ge 3}$ (residuals) that our technique provably cannot close
  (THEOREM.md, Remark 3).
- `holds` certificates are floating-point; instance coverage is finite;
  variable-demand certificates have a 5% demand floor. None of this affects
  the rigorous items (§1).
- The evolutionary search optimizes a nonconvex landscape by local moves and
  can miss islands.

## 7. Reproduction

```
cd solution/code
python3 verify_appendix.py          # exact §A verification (seconds)
python3 test_k2_theorem.py 5 150    # exact k=2 reduction validation (~1 min)
python3 campaign.py --mode litzoo --vard   # literature gadgets (minutes-hours)
python3 campaign.py --mode k3focus --count 400 --seed 31
python3 evolve.py 1 2000 ../results/evolve-s1.jsonl
```

Dependencies: Python ≥ 3.10, numpy, scipy, highspy (`pip install highspy`).
All exact checks use only the standard library (`fractions`).

## References

As in the problem statement §Primary references; all five PDFs were read and
the statements relied upon (MS Theorem 4/Corollary 4/Proposition 2) were
extracted verbatim (see the verification notes quoted in THEOREM.md).

Additionally found by live search (July 2026), outside the provided corpus:

6. Siyue Liu and Victor Reis, *Weighted Chairman Assignment and Flow-Time
   Scheduling*, arXiv:2511.18546 (Nov 2025) — proves the weighted chairman
   assignment bound $(1-\frac{1}{2m-2})d_{\max}$, confirming Conjecture 1 on
   the graph family encoding chairman instances (graph-class special case,
   orthogonal to the demand-restricted results of THEOREM.md). Conjecture 1
   remains open in general per all sources found.
