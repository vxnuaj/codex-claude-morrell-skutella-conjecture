# The local-search program: potential minima vs. Conjecture 1

This note documents a first-principles attack line developed after the
partial theorems (THEOREM.md): can Conjecture 1 be proved by *descent* —
"start anywhere, locally improve a potential, terminate at a routing within
the bounds"? The outcome is a sharp positive/negative split with, we
believe, genuine structural information. Epistemic labels throughout.

## Setup (rigorous)

Fix an instance and a fractional flow $x$. For a routing $y$ define the
potential $\Phi(y) = \sum_a (y_a - x_a)^2$. The *moves* are
single-commodity path changes (which include all splice/crossover moves).
A routing is a **weak local minimum** if no move strictly decreases $\Phi$,
and a **strict local minimum** if every move strictly increases it.

**Fact 0 (equilibrium form; rigorous, elementary).** Moving commodity $i$
from $P$ to $P'$ changes $\Phi$ by
$\sum_{a \in P'\setminus P} d_i(d_i + 2\delta_a) - \sum_{a \in P\setminus P'} d_i(2\delta_a - d_i)$
with $\delta = y - x$. Hence $y$ is a weak local minimum iff for every
$i$, $P_i$ is a minimum-weight $s$–$t_i$ path for the arc weights
$$\tilde w^i_a \;=\; 2\delta_a + d_i - 2 d_i \mathbf 1_{P_i}(a).$$
Local minima of $\Phi$ are exactly the pure equilibria of a congestion
game; $\Phi$ is its exact potential.

**Fact 1 (equilibrium inequality; rigorous).** Averaging the equilibrium
condition against the commodity decomposition $x^i$ ("compare $P_i$ to a
random fractional path") and summing over commodities:
$$2\,\lVert y - x \rVert_2^2 \;\le\; \sum_i d_i^2\,\big(L_i + \ell_i\big),$$
where $L_i = |P_i|$ and $\ell_i$ is the mean fractional path length of
commodity $i$. So at any weak local minimum the *total* squared deviation
is bounded — but the bound grows with path length, which correctly
foreshadows everything below.

**Fact 2 (reduction; rigorous modulo routine details).** If, for a class
of instances, every *strict* local minimum (for generic $x$, up to
load-equivalence of routings) satisfies the two-sided bounds, then
Conjecture 1 holds on that class. Sketch: perturb $x$ inside the flow
space so that distinct load vectors have distinct potentials (ties are a
measure-zero set of algebraic conditions); strict descent terminates at a
strict local minimum, which by hypothesis respects the bounds for the
perturbed $x'$; let the perturbation go to $0$ and pass to a constant
subsequence of routings — weak bounds survive the limit.

## Findings (computational, exactly labeled)

**F1. Random and adversarial descent never fails on short/medium graphs.**
40,000 descents on 10,000 random instances (`descend.py`), plus descents
at MILP-adversarial deep-hole flows and exhaustive enumeration of all
local minima at those flows on 43 tight instances (`holes.py`): every
terminating point satisfied the bounds.

**F2. Weak local minima CAN violate — but only on constraint boundaries.**
A direct LP search (`h1lp.py`; for fixed routing the weak-local-min
conditions are linear in $x$) produced 454 exactly-verified triples
(instance, routing, rational $x$) where a weak local minimum violates the
bounds. **All** examined cases have some move with $\Delta\Phi = 0$
exactly: they are plateau points, escapable by equal-potential moves; none
is a strict local minimum. (LP optima sit on faces, so this is exactly
where such certificates must live if strict minima are safe.)

**F3. Global minimizers always contain a satisfying routing** (on every
one of the 43 exhaustively-checkable refutation instances, for each of
$\sum \delta^2$, $\sum \delta^4$, $\sum |\delta|$).

**F4. On LONG graphs, violating local minima exist — established in two
stages, the second forced by external review.**
*Stage 1 (weak/algorithmic):* using shortest-path duality, the
weak-local-min conditions have a compact encoding (node potentials;
jointly linear in $x$ and the potentials — `h1lp2.py`), scaling the LP
attack to layered graphs of length 15–45 where path enumeration is
impossible. It produced 141 configurations from which strict-improvement
descent cannot escape (violations up to $1.22$ beyond $d_{\max}$). A
referee correctly noted this refutes *weak-descent algorithms* but not
the strict-local-minimum hypothesis itself: a post-hoc slack audit
(`check_strictness.py`) confirmed that none of those 141 termini is a
strict minimum — every reproducible one has zero-slack escape moves.
*Stage 2 (strict, decisive):* a second LP with a built-in strictness
margin (`h1lp3.py`: forward and backward potential systems certify that
every alternative path costs at least $w(P_i) + \sigma_0$) constructs
violating local minima that are **strict with quantitative margin**
$\sigma_0 = 0.01\,d_{\max}$ on long graphs (28 certificates; violations up
to $1.88$ beyond $d_{\max}$; each independently re-verified by a separate
slack computation, 11/11 on the verification batch). **Hypothesis
H1-strict — and with it the pure quadratic-descent proof route — is
therefore genuinely false on long graphs.** This matches Fact 1
quantitatively: descent escape strength decays with the length of escape
cycles. (Caveat: certificates are floating-point LP solutions with sizable
margins, cross-checked by an independent float computation; they have not
been rationalized to exact arithmetic.)

**F5. The instances of F4 are NOT counterexamples to Conjecture 1** —
satisfying routings exist on all 141 weak-stage and all 28 strict-stage
certificates (verified by the enumeration-free feasibility MIP of
`bigadv.py`); descent simply cannot find them. Local search and truth
part ways at length.

**F6. The natural successor — minimax descent — also fails on long
graphs.** The bottleneck-path best response gives length-free escape
strength for the potential $\Psi = \max_a |\delta_a|$ (with a one-level
lexicographic tie-break); on short/medium graphs its local minima
respected the bounds in all 160 trials, but on long graphs 24 of 100
descents stuck at violating configurations (`descend_mm.py`; partly the
classic minimax-plateau pathology, but the practical conclusion is the
same). Together with F4: **the tested natural single-commodity descent
schemes — quadratic (strictly, with certified margin) and minimax
(empirically) — become trapped at violating configurations on long
graphs.** This does not mathematically rule out every conceivable
single-commodity potential, tie-breaking rule, or augmented state space;
it does mean any successful local-search proof requires substantially
different machinery, plausibly nonseparable or coordinated across
commodities — structurally consistent with the planar and series-parallel
proofs, both of which are global/coordinated arguments rather than local
search.

## What this buys, honestly stated

1. A *proved* reduction (Fact 2) of Conjecture 1 to a local statement,
   together with a margin-certified *disproof* of that local statement for
   the quadratic potential in the long-graph regime — i.e., this attack
   line is now *closed*, with the failure mechanism identified
   (length-decaying escape strength) rather than abandoned. (The
   strict-vs-weak distinction was initially blurred here; external review
   caught it, and the strict version is now separately certified — see F4.)
2. A precise target for the next potential: it must make escape strength
   length-free. Candidates (untested beyond notes): lexicographic
   max-deviation descent, whose single-commodity best response is a
   bottleneck-shortest-path; or potentials of the form
   $\sum_a f(\delta_a)$ with $f$ growing fast enough that a single
   violating arc dominates any cycle-length cost — no convex $f$ with
   polynomial growth can do this uniformly (Fact-1-style averaging scales
   the same way), pointing toward $\ell_\infty$-aware, non-separable
   potentials.
3. The long-graph regime — invisible to all path-enumeration methods,
   including our own first campaign — is where local obstructions
   actually live. The enumeration-free adversary (`bigadv.py`: compact
   routing-feasibility MIP as best-response oracle inside a cutting-plane
   loop, validated against the enumeration adversary) now searches for
   genuine counterexamples exactly there.

## Instruments (all in code/)

| file | role |
|---|---|
| `descend.py` | shortest-path best-response descent; H1/H2 falsifier |
| `descend_long.py` | long layered instances; enumeration-free descent |
| `h1lp.py` | LP attack on H1 via path-enumerated local-min constraints |
| `h1lp2.py` | scalable LP attack via shortest-path duality (long graphs) |
| `check_strictness.py` | slack audit separating weak from strict local minima |
| `h1lp3.py` | margin-strict LP attack (settles the strict hypothesis) |
| `holes.py` | deep-hole microscope; exhaustive local-minima census |
| `bigadv.py` | enumeration-free adversary + routing-feasibility oracle |
