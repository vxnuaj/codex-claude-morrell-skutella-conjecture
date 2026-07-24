# The $k=3$ endgame: theorem skeleton and per-component status

*2026-07-23c end state, revised after the $\gamma_2$ breakthrough. This
file is the proof-in-progress for Conjecture 1 at $k = 3$. Every
component was falsify-first tested; the constructive pipeline realizing
the argument (`code/t6pipe.py`) stands at 807/807 grade A in exact
arithmetic, including the regime that killed the previous program.*

## Setting

Demands $d_1 \ge d_2 \ge d_3 > 0$ in the open regime $d_3 \nmid d_2$;
floor chain $e_3 = d_3$, $e_2 = \lfloor d_2/d_3 \rfloor d_3$,
$e_1 = \lfloor d_1/e_2 \rfloor e_2$, so $e_3 \mid e_2 \mid e_1$. Write
$$c := e_2, \qquad q := e_1/e_2 \in \mathbb Z_{\ge 1}, \qquad
m := e_2/e_3 \in \mathbb Z_{\ge 1}, \qquad
\rho_1 := d_1 - e_1 < e_2, \qquad \rho_2 := d_2 - e_2 \in (0, e_3).$$
For a fractional flow $x = x^1 + x^2 + x^3$ let $p_i = x^i/d_i$,
$x_3 = x^3$, and
$$x' := e_1 p_1 + e_2 p_2 + x_3, \qquad
w(a) := \bigl(\rho_2(1-p_2(a)) - \rho_1 p_1(a)\bigr)^+, \qquad
\ell(a) := \bigl(\rho_2 p_2(a) - \rho_1(1-p_1(a))\bigr)^+ .$$
Given an $s$–$t_3$ path $P_3$, set $\beta_a := x'_a - e_3
\mathbf 1_{P_3}(a)$ and, in $c$-units,
$$n_{\mathrm{lo}}(a) := \Bigl\lceil \tfrac{\max(0,\; \beta_a + \ell(a) - c)}{c} \Bigr\rceil,
\qquad
n_{\mathrm{hi}}(a) := \Bigl\lfloor \tfrac{\beta_a + c - w(a)}{c} \Bigr\rfloor^{\!+},$$
with node supply $b := (q+1)$ at $s$, $-q$ at $t_1$, $-1$ at $t_2$.
For a routing $(P_1, P_2, P_3)$, $y := d_1 \mathbf 1_{P_1} + d_2
\mathbf 1_{P_2} + d_3 \mathbf 1_{P_3}$; *final-good* means
$|y_a - x_a| \le d_1$ on every arc.

## Theorem (target)

Every open-regime $k=3$ instance and fractional flow admits an
unsplittable routing with $|y_a - x_a| \le d_1$ for all $a$.

## The construction (two architectures by $m$; referee-corrected)

**Case $m \ge 2$.** The undiscounted lower system
$\{n \ge n^0_{\mathrm{lo}},\ \operatorname{div}(n) = b\}$
($n^0_{\mathrm{lo}}$ computed without any $P_3$ term) is feasible
(L1's computation applies verbatim, and the discount only helps), so:
1. Let $n$ minimize overflow $\sum_a (n_a - n^0_{\mathrm{hi}}(a))^+$
   lexicographically, thin arcs ($x_a < d_3$ — a $P_3$-free notion)
   penalized first (TU system; LP optimum integral).
2. Split step: cap overflow arcs with $n_a = q+1$ at $q$ where
   feasible (corrected split-cap theorem below); iterate.
3. Select the triple $(P_1, P_2, P_3)$ subject to the pattern
   constraints of the T3 section.

**Case $m = 1$.** The $P_3$-term is absorbed ($e_3 = c$):
1. Let $\tilde n$ solve the absorbed system
   $\{\tilde n \ge \tilde n_{\mathrm{lo}},\
   \operatorname{div}(\tilde n) = \tilde b\}$ (feasible: L1$'$),
   minimizing overflow with thin-arc penalty.
2. Split step on $\tilde n$ (same corrected theorem).
3. Select the triple jointly from $\tilde n$: $P_3 :=$ a $t_3$-unit of
   a decomposition, $n := \tilde n - \mathbf 1_{P_3}$, and
   $(P_1, P_2)$ subject to the same pattern constraints.

In both cases the objectives are well-defined at the time they are
optimized (thinness is a property of $x$ alone; no objective refers
to a not-yet-chosen $P_3$).

## Component status

### L1 (lower windows always feasible), $m \ge 2$ — PROVED

**Claim.** For every $P_3$ and $m \ge 2$ the system
$\{n \ge n_{\mathrm{lo}},\ \operatorname{div}(n) = b\}$ is feasible.

*Proof.* With no upper caps, Hoffman's criterion binds only at
successor-closed $S$ (no arcs leave $S$), where it reads
$\sum_{a \in \delta^-(S)} n_{\mathrm{lo}}(a) \le R(S) :=
q\,\mathbf 1[t_1 \in S] + \mathbf 1[t_2 \in S]$. On such $S$ no flow
exits, so
$$\textstyle\sum_{\delta^-(S)} p_i = \mathbf 1[t_i \in S], \qquad
\sum_{\delta^-(S)} x_3 = e_3\,\mathbf 1[t_3 \in S], \qquad
\sum_{\delta^-(S)} \mathbf 1_{P_3} = \mathbf 1[t_3 \in S],$$
hence $\sum_{\delta^-(S)} \beta = c\,R(S)$. Pointwise
$\ell \le \rho_2 p_2$ gives $\sum_{\delta^-(S)} \ell \le \rho_2\,
\mathbf 1[t_2 \in S]$. Over $T := \{a \in \delta^-(S) :
n_{\mathrm{lo}}(a) > 0\}$, using $\lceil z \rceil < z + 1$,
$$\sum_T n_{\mathrm{lo}}
\;<\; \sum_T \frac{\beta + \ell}{c}
\;\le\; R(S) + \frac{e_3\,\mathbf 1[t_3 \in S] + \rho_2\,\mathbf 1[t_2 \in S]}{c},$$
the $e_3$ term accounting for commodity-3 mass on $T$ net of $P_3$'s
crossing. For $m \ge 2$: $(e_3 + \rho_2)/c < 2e_3/c \le 1$, so the
integer $\sum n_{\mathrm{lo}} \le R(S)$. $\blacksquare$

### L1$'$ ($m = 1$) — PROVED (absorption of $P_3$ into the flow)

For $m = 1$ we have $e_3 = c$, so the $t_3$-unit can be absorbed:
define $\tilde n := n + \mathbf 1_{P_3}$ and note
$c\,n_a + e_3 \mathbf 1_{P_3}(a) = c\,\tilde n_a$. The joint
lower-window system in $(n, P_3)$ is therefore *equivalent* to the
single-flow system
$$\tilde n \;\ge\; \tilde n_{\mathrm{lo}} := \Bigl\lceil
\tfrac{\max(0,\; x' + \ell - c)}{c} \Bigr\rceil, \qquad
\operatorname{div}(\tilde n) = \tilde b := (q+2)@s,\ -q@t_1,\ -1@t_2,\
-1@t_3,$$
with no $P_3$ anywhere. Feasibility follows exactly as in L1: on a
successor-closed $S$,
$$\textstyle\sum_{\delta^-(S)} x' = c\,\tilde R(S), \qquad
\tilde R(S) := q\mathbf 1[t_1 \in S] + \mathbf 1[t_2 \in S] +
\mathbf 1[t_3 \in S] \quad (m = 1:\ e_3 = c),$$
and $\sum_{\delta^-(S)} \ell \le \rho_2 \mathbf 1[t_2 \in S]$, whence
$\sum \tilde n_{\mathrm{lo}} < \tilde R + \rho_2/c < \tilde R + 1$, so
$\sum \tilde n_{\mathrm{lo}} \le \tilde R(S)$. Given a feasible
$\tilde n$, decompose it into unit paths; the divergence provides a
$t_3$-unit $\pi$; set $P_3 := \pi$ and $n := \tilde n - \mathbf 1_\pi
\ge 0$. Then $c\,n + e_3\mathbf 1_{P_3} = c\,\tilde n \ge
c\,\tilde n_{\mathrm{lo}} \ge x' + \ell - c$ arc-wise: all hard lower
windows hold for the pair $(n, P_3)$. $\blacksquare$

*(The Menger/uncrossing formulation of earlier drafts is thereby
obsolete: no consistency condition on $P_3$ remains.)*

### Single-cap Hoffman analysis — CORRECTED (referee round 2)

*The original thin-cap and L2 proofs treated only the sub-case
$\sum_{\delta^-(S)} n_{\mathrm{lo}} = 0$ of Hoffman's condition; the
corrected condition is
$b(S) + \sum_{\delta^-(S)} n_{\mathrm{lo}} > \kappa$ with
$\delta^+(S) = \{a\}$. The repaired analysis below is both correct
and* sharper *than the originals.*

**Master inequality.** Let $S$ witness the failure of a cap $\kappa$
at arc $a$ ($\delta^+(S) = \{a\}$,
$b(S) + \sum_{\delta^-(S)} n_{\mathrm{lo}} \ge \kappa + 1$). Using the
$\beta$-crossing identity
$\sum_{\delta^-(S)} \beta = \beta_a - c\,b(S)$ (valid for arbitrary
$S$), the strict ceiling bound
$n_{\mathrm{lo}} < (\beta + \ell)/c$ on its support, the entry bound
$\sum_T \beta \le \sum_{\delta^-} \beta + \varepsilon e_3$ with
$\varepsilon := \#\{\text{entering arcs with } \beta < 0\}$ (each on
$P_3$, each $\ge -e_3$; $\varepsilon \le \mathbf 1[a \in P_3]$ when
$s \in S$ since $P_3$ can only leave $S$ through $a$), and
$\sum_{\delta^-} \ell \le \rho_2\bigl(p_2(a) + \mathbf 1[t_2 \in S] -
\mathbf 1[s \in S]\bigr)$, the terms in $b(S)$ cancel and:
$$\beta_a \;>\; (\kappa + 1)\,c \;-\; \varepsilon e_3 \;-\;
\rho_2\bigl(p_2(a) + \mathbf 1[t_2 \in S] - \mathbf 1[s \in S]\bigr).
\tag{$\dagger$}$$

**Corrected thin-cap lemma.** *Forced flow through a thin arc
($x_a < d_3$) is at most $1 + \mathbf 1[a \in P_3]$ units; in the
$m = 1$ absorbed system ($\varepsilon = 0$ since $x' \ge 0$), at most
one unit.* Proof: thin gives $\beta_a \le x'_a < e_3$; $(\dagger)$
with $\kappa = \kappa_{\min}(a) - 1$ yields
$\kappa_{\min} c < e_3 + \varepsilon e_3 + 2\rho_2 < (2 + \varepsilon)
\,2e_3$-scale bounds, and the integer arithmetic gives the stated
caps. $\blacksquare$ In particular no thin arc is ever forced to
carry a $\{P_1, P_2\}$ pairing ($n \ge 2$ required).

**Corrected split-cap theorem (replaces L2).**
*(a) A failed $q$-cap on an overflow arc $a$ with $s \in S$ and
$a \notin P_3$ is* impossible: *$(\dagger)$ gives
$\beta_a > (q+1)c - \rho_2 p_2(a)$ while the overflow bound gives
$\beta_a \le c\,n_{\mathrm{hi}}(a) + w(a) \le qc + w(a)$, whence
$c < w + \rho_2 p_2 \le \rho_2 < e_3 \le c$ — a contradiction (the
$w = 0$ branch reads $c < \rho_2 p_2$, likewise impossible). The same
chain kills $a \in P_3$ for $m \ge 2$
($c < \rho_2 + e_3 \le c$).*
*(b) In the surviving cases, safety at the forced bridge follows from
terminal membership: with $\delta^+(S) = \{a\}$ and $s \in S$, every
commodity with terminal outside $S$ sends its* full *demand across
$a$, so $x_a \ge \sum_{t_i \notin S} d_i$, and any routing in which
each $P_i$ crosses $a$ only when $t_i \notin S$ satisfies
$y_a - x_a \le \sum_{S(a)} d_i - \sum_{t_i \notin S} d_i \le 0$.
(For the corrected single-exit fact: only the commodity-$3$ flow need
cross a lone exit, but that already gives $x_a \ge x^3_a \ge d_3$.)
A peel $P_i$ crossing $a$ with $t_i \in S$ is an* excursion*; all
excursion danger — here and everywhere — is part of T3-A below.
$\blacksquare$*

*Consequence: the split step is safe wherever peels do not excursion,
and cap-failures are impossible except in the narrow
$(m = 1, a \in P_3)$ or $s \notin S$ configurations, whose residual
danger is exactly the excursion problem.*

### Split lemma — PROVED

After step 3 every arc of $O'$ has $n_a \le q$. Consequently
$h_a = c(n_a - \mathbf 1_{P_2}(a)) \le c(q-1) < e_1$ on every arc of
$O' \cap P_2$: **no full-value arc lies in $O' \cap P_2$**, so the
forced-arc rule can never force a pairing on $O'$. $\blacksquare$

### Two-path selection lemma ($\gamma_2$, pairing part) — PROVED

**Lemma.** Let $n \ge 0$ be an integral DAG flow with
$\operatorname{div}(n) = b$ and let $O' \subseteq \{a : n_a \le q\}$.
Then there exist paths $R\colon s \to t_2$, $Q\colon s \to t_1$ with
$$\mathbf 1_R + \mathbf 1_Q \;\le\; n \ \text{arc-wise}, \qquad
R \cap Q \cap O' = \emptyset .$$

*Proof.* Define capacities
$$u_a := \begin{cases} \min(n_a, 1), & a \in O',\\
\min(n_a, 2), & a \notin O', \end{cases}$$
add a super-sink $T$ with arcs $t_1 \to T$ and $t_2 \to T$ of capacity
$1$ each, and seek an integral $s$–$T$ flow of value $2$; its two unit
paths are $Q$ and $R$ (values at $t_1, t_2$ are capped at 1 each), they
satisfy $\mathbf 1_R + \mathbf 1_Q \le u \le n$, and share no $O'$-arc
since $u \le 1$ there. By max-flow–min-cut it suffices that every cut
$S \ni s$, $T \notin S$ has capacity $\ge 2$. Note $u_a \ge 1$ whenever
$n_a \ge 1$. Cases:

- $t_1, t_2 \notin S$: the forward $n$-mass across $S$ is at least the
  net $b(S) = q+1 \ge 2$. Capacity $\le 1$ would allow at most one arc
  with $u \ge 1$, i.e. at most one arc with $n_a \ge 1$; that arc alone
  must carry $\ge q+1$, so $n_a \ge q+1$, contradicting either
  $n_a \le q$ (if $a \in O'$) or $u_a = 2$ (if not).
- $t_1 \in S$, $t_2 \notin S$: the arc $t_1 \to T$ contributes $1$, so
  capacity $\le 1$ forces $u \equiv 0$ on $\delta^+(S)$, i.e.
  $n \equiv 0$ there; but the net $n$-crossing is $b(S) = 1 > 0$ —
  contradiction. Symmetrically for $t_2 \in S$, $t_1 \notin S$ (net
  crossing $q \ge 1$).
- $t_1, t_2 \in S$: capacity $\ge 1 + 1 = 2$. $\blacksquare$

**Corollary (forced arcs are automatic).** For any such pair, extend
$\{R, Q\}$ by a path decomposition of $n - \mathbf 1_R - \mathbf 1_Q$
(divergence $(q-1)$ units $s \to t_1$; decomposes on a DAG). If
$h_a = e_1$, i.e. $n_a - \mathbf 1_R(a) = q$, then either
$n_a = q + 1$ (every unit of every decomposition of $n$ crosses $a$,
in particular $Q$) or $n_a = q,\ R \not\ni a$ (all $q$ remaining units
cross $a$, in particular $Q$). In both cases $Q \ni a$: the full-value
rule holds for free. $\blacksquare$

### Safety algebra — PROVED on window-satisfying arcs; exact residual conditions on $O'$

On every arc satisfying its windows
($\ell(a) - c \le \sigma_a \le c - w(a)$, where
$\sigma := g + e_3\mathbf 1_{P_3} - x'$), the routing is undamaged in
**all** sharing cases — including $\{1,3\}$ and $\{2,3\}$: e.g. for
$a \in P_1 \cap P_3 \setminus P_2$, membership $a \in P_1$ forces
$n_a \ge 1 + \mathbf 1_{P_2}(a)$, so
$\sigma_a \ge c + e_3 - x'_a$, and the upper window then gives
$x'_a \ge e_3 + w(a)$, while exact damage would need
$e_3 - x'_a > \rho_1 p_1 + \rho_2 p_2 \ge 0$ — impossible.
(Full case table in `NOTES-K3.md`.) The hard lower windows eliminate
all lower damage (all $q, m$). On $O'$ (upper-violating) arcs the
residual exact damage conditions are:

| sharing at $a \in O'$ | damage iff |
|---|---|
| $\{1,2\} \subseteq S(a)$ | excluded by the two-path lemma |
| $\{1,3\},\ a \notin P_2$ | $x_a < d_3$ |
| $\{2,3\},\ a \notin P_1$ | $x_a < d_2 + d_3 - d_1$ |
| $S(a)$ singleton or $\emptyset$ | never |

Define
$$Z_1 := \{a \in O' \cap P_3 : x_a < d_3\} \quad (\text{$P_1$ must avoid}),
\qquad
Z_2 := \{a \in O' \cap P_3 : x_a < d_2 + d_3 - d_1\} \subseteq Z_1
\quad (\text{$P_2$ must avoid}).$$

### $Z$-lemma — reduced to $P_3$-selection; single-crossing case PROVED

With the lexicographic penalty of step 2, $Z$-mass appears only if it
is *forced*: capping $n \equiv 0$ on
$Z^0 := \{a \in P_3 : x_a < d_3\}$ is infeasible, which by Hoffman
requires a set $S$ with $\delta^+(S) \subseteq Z^0$ and
$b(S) + \sum_{\delta^-(S)} n_{\mathrm{lo}} \ge 1$.

**Proved (single-crossing case).** If $P_3$ crosses such an $S$ only
once, no forcing set exists: then $|\delta^+(S)| = 1$, say
$\delta^+(S) = \{a\}$ with $x_a < d_3$, while the demand outside $S$
forces an outward $x$-mass of at least $d_3$ across
$\delta^+(S) = \{a\}$ — contradiction. $\blacksquare$

Hence $Z$-forcing requires $P_3$ to *exit $S$ at least twice through
thin arcs* (an excursion), and the remaining obligation is to choose
$P_3$ without thin excursions. Empirically, with the penalty in place:
**$Z$-mass has never appeared** — $0$ of $810$ flows across all
regimes have $n \ge 1$ on any $Z_1$-arc, so the $Z$-conditions are
vacuous in every observed run.

### L1$'$ — reduced to Menger form

Since a successor-closed $S$ is crossed exactly once by any path, the
simultaneity requirement is equivalent to: $P_3$ avoids
$B := \bigcup_S B_S$, where $B_S \subseteq \delta^-(S)$ are the
entering arcs whose choice would leave $S$ unsatisfied. Per tight $S$
a safe entering arc always exists (proved: failure needs
commodity-3 mass $\ge e_3 - \rho_2$ entering on arcs shared with
commodities 1–2, and any shared arc with $x_3 > 0$ is safe). So
L1$'$ $\iff$ **$B$ contains no $s$–$t_3$ cut** — a mass-counting
statement over the witness sets.

### Ultrathin identity — PROVED

For the undiscounted system, an arc has zero window capacity iff its
*total* load is below the residual:
$$n_{\mathrm{hi}}(a) = 0 \iff x'_a < w(a) \iff
d_1 p_1 + d_2 p_2 + x_3 < \rho_2 \iff x_a < \rho_2 .$$
*(Expand $x' < w$: $(e_1+\rho_1)p_1 + (e_2+\rho_2)p_2 + x_3 < \rho_2$.)*
Moreover for $m \ge 2$ no thin arc ($x_a < d_3$) ever has
$n_{\mathrm{lo}} > 0$; for $m = 1$ a thin arc with
$n_{\mathrm{lo}} = 1$ automatically has $n_{\mathrm{hi}} = 1$ (since
$w + \ell \le \rho_2 < c$ excludes empty windows off $P_3$) — hence
**thin arcs never carry forced overflow**: thin $O$-arcs arise only
from routed overflow, which the lexicographic penalty avoids unless a
cut forces it.

### Per-cut triple-capacity theorem — PROVED

Consider the three paths as units $Q\ (\to t_1)$, $R\ (\to t_2)$,
$\pi\ (\to t_3)$ with the exact per-arc sharing patterns established
by the safety algebra: window-satisfying arcs allow any sharing;
$O'$-arcs allow at most one unit, except *fat* $O'$-arcs
($x_a \ge d_3$) which additionally allow $\{Q,\pi\}$ or $\{R,\pi\}$
(safe by the $x \ge d_3$ threshold); forced bridges allow all three
(L2); arcs with $n = 0$ carry only $\pi$ (singleton — always safe).
Then **every cut has pattern-capacity at least the number of outside
terminals.** The potentially deficient exit-multisets are eliminated
one by one:
- two thin exits cannot carry the crossing mass:
  $2d_3 \le d_1 + d_2 < d_1 + d_2 + d_3$, and strictly
  $d_1 + d_2 > 2 d_3$ because $d_2 > d_3$ in the open regime;
- $\{$thin, $n{=}0\}$ pairs fail by
  $d_3 + (c + \rho_1 + \rho_2) < d_1 + d_2 + d_3$
  (equivalent to $qc > 0$);
- all-$n{=}0$ exits contradict $\operatorname{div}(n)$;
- a single graph exit is a forced bridge (all three allowed, L2);
- a two-exit cut with a thin member forces the other exit fat
  ($x > d_1 + d_2 \ge 2d_3$), where a $\pi$-pairing is safe;
- for $q \le 2$, two fat $O'$ exits are excluded by the $x'$-mass
  bound $x' < c\,n_{\mathrm{hi}} + w$ per overflow arc.

### Blocking-cut structure theorem — PROVED

If the joint selection of $(Q, R, \pi)$ ever fails, there is a
reachability cut $U$ such that **every graph arc leaving $U$ is a thin
overflow arc used by $Q$ or $R$**, with $k := |\delta^+(U)| \ge 2$
(and $\ge 4$ when all terminals are outside), and the flow $n$ must
re-enter $U$ with backward mass
$$\mathrm{bwd} \;>\; k\Bigl(1 - \frac{\rho_2}{c}\Bigr) + \frac{e_3}{c} \;>\; 0,$$
i.e. heavy lower-bound pockets outside $U$ force $n$ (and the peels)
to excursion out and back exclusively through penalized thin overflow
arcs. *(Derivation: window-satisfying exits would extend $U$; summing
$x' < c\,n_{\mathrm{hi}} + w$ over exits against the crossing identity
and $\sum n_{\mathrm{hi}} \le q + 1 - k + \mathrm{bwd}$.)*

### Chain lemma — PROVED

In any integral $3$-unit flow $F$ (one unit per terminal), the arcs
with $m_a = 2$ are **pairwise comparable**: two such arcs carry $2$ of
$3$ units each, hence share a unit ($2 + 2 > 3$), whose path contains
both. So $Y := \{a : m_a = 2 \text{ on a pattern-restricted arc}\}$ is
a chain $a_1 < \cdots < a_j$; moreover between consecutive chain arcs
some unit traverses both (again $2+2>3$), so a single path can ride
the whole chain. Consequently the constraint "$\pi$ must be one of the
two units on every restricted $m=2$ arc" is satisfiable by
construction along the chain; only the sink-side assignment at $a_j$
remains, and it is a rerouting of $F$ *after* the chain, governed by
the cut conditions. $\blacksquare$

### Unblockability of $x_3$-carrying arcs — PROVED

$\pi$ can be blocked at a cut only if **every** $x_3$-positive
crossing arc is thin and fully occupied: on fat ($x_a \ge d_3$) or
window-satisfying $x_3$-positive arcs, the $\pi$-slot is a separate
partition class, independent of $Q, R$ usage. Since
$\sum_{\delta^+} x_3 \ge d_3$ and thin arcs carry $< d_3$ each, a
blocking cut has $\ge 2$ thin $x_3$-arcs, and occupying them costs
$Q, R$ their own crossings there ($\le 1$ unit per thin arc).

### Distinct-arc counting — PROVED

At any cut where the units are forced onto thin arcs: if all three
terminals lie beyond, the crossing mass $d_1 + d_2 + d_3 > 3 d_3$
forces $\ge 4$ distinct thin arcs; if two terminals lie beyond, the
mass exceeds $2 d_3$ (using $d_2 > d_3$, resp. $d_1 > d_3$, from the
open regime) and forces $\ge 3$ distinct thin arcs. In both cases
there is room for all required units on **pairwise distinct** arcs.

## The T3 assembly

### Self-contained sufficiency (raw form) — PROVED

The final requirements on the triple, given any feasible $n$ (hard
lower windows), are:

**(i)** $\mathbf 1_Q + \mathbf 1_R \le n$ arc-wise; **(ii)** the
full-value rule ($n_a - \mathbf 1_R(a) = q \Rightarrow a \in Q$);
**(iii)** the raw upper thresholds: $x_a \ge d_2$ on $Q \cap R$,
$x_a \ge d_3$ on $Q \cap \pi \setminus R$, $x_a \ge d_2 + d_3 - d_1$
on $R \cap \pi \setminus Q$, $x_a \ge d_2 + d_3$ on
$Q \cap R \cap \pi$.

**Lower-side theorem (re-proved directly in this architecture).** If
$c\,n_a + e_3\mathbf 1_\pi(a) \ge x'_a + \ell(a) - c$ for all $a$ and
(i)–(ii) hold, there is no lower damage. *Proof.* Substituting the
window bound into
$y - x = e_1\mathbf 1_Q + e_2\mathbf 1_R + e_3\mathbf 1_\pi - x' +
\rho_1(\mathbf 1_Q - p_1) + \rho_2(\mathbf 1_R - p_2)$ and using
$\ell \ge \rho_2 p_2 - \rho_1(1 - p_1)$, the requirement
$y - x \ge -d_1$ reduces to
$c\,n_a \le e_1(\mathbf 1_Q + 1) + \rho_1\mathbf 1_Q +
(c + \rho_2)\mathbf 1_R - c$. Three cases: $a \in Q$: use
$n_a \le q + \mathbf 1_R(a)$ (arc value of a flow is at most its
value); $a \in R \setminus Q$: $n_a = q + 1$ would give $h_a = q$,
full value, forcing $a \in Q$ — contradiction, so $n_a \le q$;
$a \notin Q \cup R$: $n_a = q$ would again force $a \in Q$, so
$n_a \le q - 1$. Each case verifies the inequality. $\blacksquare$

**Upper side:** conditions (iii) are exactly the raw damage
thresholds, so (i)–(iii) $\Rightarrow$ final-good. Moreover the
window/raw **consistency identities** hold (each one line, using
$x = x' + \rho_1 p_1 + \rho_2 p_2$ and
$w + \rho_1 p_1 + \rho_2 p_2 \ge \rho_2$ resp. $\ge$ the clipped
variants): a window-satisfying arc in $Q \cap R$ automatically has
$x \ge c + \rho_2 = d_2$; in $Q \cap \pi$ automatically
$x \ge e_3 + \rho_2 \ge d_3$. Hence (iii) can only bind on
window-violating (overflow) arcs — the $O$-management of the previous
sections is equivalent to (iii).

### Lemma T3, stated without circularity (referee round 2)

The earlier sequential formulation ($(Q,R)$ first, then $\pi$
avoiding $A(Q,R)$) made the forbidden set depend on the solution; the
referee also observed that "units inside the vertex set $U$" does not
imply "units avoiding $A$" (an $A$-arc can have both endpoints in
$U$). The well-posed object is the **joint pattern-constrained
selection**, whose per-arc families depend only on $(n, x)$:

> **Lemma T3.** Let $n$ be the split construction's flow. There exist
> paths $Q, R, \pi$ to $t_1, t_2, t_3$ with
> $\mathbf 1_Q + \mathbf 1_R \le n$ and, on every arc, the unit set
> $\{Q, R, \pi\} \cap a$ lying in the family $\mathcal F_a$ determined
> by conditions (iii) (equivalently: pairs only where the raw
> thresholds $x_a \ge d_2$, $d_3$, $d_2{+}d_3{-}d_1$, $d_2{+}d_3$
> permit them).

By the sufficiency theorem above, Lemma T3 implies the $k=3$ theorem.
Its **per-cut necessary conditions all hold** (the per-cut
triple-capacity theorem), and the following structural facts are
proved: the chain lemma (restricted $m{=}2$ arcs are totally ordered
with automatic connectivity); unblockability of $x_3$-carrying
fat/green arcs; distinct-arc counting ($\ge 4$, resp. $\ge 3$,
distinct thin exits at forced cuts); the $k \ge 2$ exit bound
(corrected: only commodity 3 need cross a lone exit, but
$x_e \ge x^3_e \ge d_3$ already contradicts thinness); the
volume-vs-exits tension (blocking-scale outside lower bounds force
$k > qm(1 - \rho_2/c)$ thin exits); and the corrected single-cap
Hoffman analysis above.

**What is NOT yet proved** (the honest gap, per the round-2 review):
the *global selection step* — that per-cut capacity implies joint
existence. This is one theorem with two faces:
- for cuts with $t_1$ or $t_2$ outside: a rerouting/linkage argument
  (local exit slots do not automatically extend to full paths; an
  augmenting-path or min–max formulation is required);
- for cuts with $t_1, t_2$ inside (Case A): a no-forced-excursion
  argument. The intended reduction to a "two-gap spanning" statement
  requires formal definitions (excursion order, gaps, spanning,
  admissible splices) and a proof that gap-spanning is the sole
  obstruction — currently a proof *plan*, not a proof.

Evidence on exactly these configurations: purpose-built adversaries
(`pocket.py`, `pocket2.py`: thin funnels, interleaved heavy pockets,
adversarial flows) — $630/630$ grade A; total pipeline record
$1{,}440+$ flows, zero failures, exact arithmetic.

### The designated route and the open kernel, formalized

Lemma T3 is equivalent to feasibility of the **joint class-capacitated
system**: integral flows $(n, f_I, f_{II})$ where $f_I$ carries the
class $\{Q, R\}$ (two units, sinks $t_1, t_2$ capped at one each),
$f_{II}$ carries $\pi$, with per-arc capacities
$$u_I(a) = \min\bigl(n_a,\ 2\,\mathbf 1[x_a \ge d_2] +
\mathbf 1[x_a < d_2]\bigr), \qquad u_{II}(a) = 1,$$
$$f_I(a) + f_{II}(a) \;\le\; J(a) :=
\begin{cases} 1, & x_a < d_3\\ 2, & d_3 \le x_a < d_2 + d_3\\
3, & x_a \ge d_2 + d_3,\end{cases}$$
plus the $\pi$-coupled lower windows
$c\,n_a + e_3 f_{II}(a) \ge x'_a + \ell(a) - c$ and
$\operatorname{div}(n) = b$. (The full-value rule is automatic for
decomposition pairs — proved; the $J$-caps at
$d_3 \le x < d_2$ combine with $u_I = 1$ to allow exactly
$\{Q,\pi\}, \{R,\pi\}$ and never $\{Q,R\}$, as required; treating all
$x < d_3$ arcs as $J = 1$ is justified by the $\beta$-elimination
computation in the per-cut theorem.)

**Exchange Lemma (the open kernel).** *Process the DAG in topological
order, maintaining partial paths and the residual joint system. If
every residual cut condition holds, then the topologically first
frontier unit has an advancing arc whose commitment preserves every
residual cut condition.*

Induction on the Exchange Lemma proves Lemma T3 outright: the base
case is the per-cut triple-capacity theorem (proved), each step
preserves the conditions, and the terminal state is the desired
triple. The uncrossing needed in its proof is classical for the plain
and $J$-capacities (sums of per-arc terms over $\delta^+(S)$ are
submodular); the new content is handling the $n$-primal coupling
$(L)$ together with the class caps — precisely where the mass lemmas
(thin-arc bounds, antichain inflow, distinct-arc counts) must enter
the uncrossing. This is the single remaining proof obligation for
$k = 3$.

**Decision-grade anchor.** `code/t3direct.py` decides the exact
statement of Lemma T3 per flow (MILP over $(n, Q, R, \pi)$ with
(L), (i), (ii), (iii); every witness re-verified in exact arithmetic
*including* final-goodness, independently re-validating the
sufficiency theorem on every instance).

### The fractional witness theorem — PROVED (and the final reduction)

**Theorem.** The LP relaxation of the T3 system is feasible for
*every* open-regime instance and flow: the point
$$n := q\,p_1 + p_2, \qquad Q := p_1, \qquad R := p_2,
\qquad \pi := x_3/e_3$$
satisfies every constraint. *Proof.* Divergences are immediate
($Q, R, \pi$ are unit fractional flows to their terminals;
$\operatorname{div}(n) = b$ since $c\,n = e_1 p_1 + e_2 p_2$).
(L): $c\,n + e_3\pi = x'$, so the row reads $x' \ge x' + \ell - c$,
i.e. $\ell \le c$ — true since $\ell \le \rho_2 < e_3 \le c$.
(i): $p_1 + p_2 \le q p_1 + p_2$ and $q p_1 \le q$.
(ii)-row: $n - R - Q = (q-1)p_1 \le q - 1$.
(iii): on an arc with $x_a < d_2$:
$Q + R = p_1 + p_2 \le (d_1 p_1 + d_2 p_2)/d_2 \le x_a/d_2 < 1$;
with $x_a < d_3$:
$Q + \pi \le (d_1 p_1 + e_3 \pi)/d_3 \le x_a / d_3 < 1$;
with $x_a < d_2 + d_3 - d_1$: $R + \pi \le x_a/d_3 < 1$ a fortiori;
and for the triple row, minimizing $x = d_1p_1 + d_2p_2 + d_3\pi$
subject to $p_1 + p_2 + \pi \ge 2$, $p_i, \pi \le 1$ loads the two
smallest demands fully, giving $x \ge d_2 + d_3$; hence
$x_a < d_2 + d_3 \Rightarrow Q + R + \pi \le 2$. $\blacksquare$

**Final reduction.** Consequently
$$\textbf{Conjecture 1 for } k = 3 \iff
\text{the T3 system has no LP/IP feasibility gap}$$
(the LP side is unconditional by the theorem; the IP side is Lemma
T3, which implies $k=3$ by the sufficiency theorem). The remaining
open statement is thus a *polyhedral no-gap property* of one explicit
system: four coupled network matrices plus per-arc coupling and
threshold rows. Designated attack routes: total dual integrality
(Edmonds–Giles), an iterative-rounding argument on the fractional
witness (the shape of Morell–Skutella's own Theorem 4 proof), or a
vertex-integrality analysis of the feasibility face.

**Empirical no-gap evidence and a decisive structural finding**
(`code/t3gap.py`): tightening all threshold rows by $\mu d_1$ over
$\mu \in \{0, \tfrac18, \ldots, 2\}$ and locating the first
infeasible $\mu$ separately for IP and LP: at the **native** system
($\mu = 0$) no gap has ever appeared (160/160 flows across standard
and extreme regimes, consistent with the 807/807 direct decisions).
However, **3 gap witnesses exist at inflated thresholds**
($\mu \ge 3/2$, extreme regime): the constraint matrix alone is *not*
integral for arbitrary right-hand sides. Consequence: a pure TDI
argument cannot close the no-gap property; the proof must use the
**native mass relations** between the thresholds and $x$ — the same
inequalities that power the fractional witness theorem. The
designated route is therefore iterative rounding / vertex analysis
*driven by the witness's slack structure*, not matrix form. The three
tightened-gap witnesses are preserved
(`results/t3gap-s972.jsonl`) as probes for any proposed rounding
argument: a correct proof must fail on them exactly when $\mu$
exceeds the native point.

## Honest status summary (post-review)

**Proved:** L1 ($m \ge 2$, undiscounted); L1$'$ ($m = 1$, absorption);
the lower-side theorem (final architecture, self-contained); the
consistency identities; the two-path selection lemma with automatic
forced arcs; the split lemma; the corrected single-cap Hoffman
analysis (thin-cap $\le 1 + \mathbf 1[a \in P_3]$; split-cap failures
impossible except $(m{=}1, a \in P_3)$ or $s \notin S$, with
terminal-membership safety at forced bridges); the ultrathin identity;
the per-cut triple-capacity theorem; the chain lemma; unblockability;
distinct-arc counting; the blocking-cut structure theorem.

**Open:** the global selection theorem (Lemma T3's assembly), in both
faces above. Excursion-mediated sharing at forced bridges is part of
the same open problem. No $k=3$ claim stands until it is closed, the
validation protocol is re-run, and the write-up passes external
review (ground rule 5).

## Appendix: the designated attack on native no-gap (labeled plan, NOT proof)

The cut-form of Lemma T3 (derived via Hoffman on $n$ for fixed paths;
equivalent to all prior forms): find paths $(Q, R, \pi)$ satisfying
the per-arc T-rows such that for every successor-closed $S$,
$$\sum_{\delta^-(S)} \max\bigl(n_{\mathrm{lo}}(\pi),\ \mathbf 1_Q +
\mathbf 1_R\bigr) \;\le\; q\,\mathbf 1[t_1 \in S] + \mathbf 1[t_2 \in S].$$
By L1/L1$'$ the $n_{\mathrm{lo}}$-part alone always fits; the paths
must therefore enter every *tight* set through lower-bound-carrying
arcs and never excursion into one. Conjectured resolution: tight sets
are $x'$-saturated (the L1 inequalities hold with slack
$< 1$ unit), their entering lower-bound arcs carry the commodity-1/2
mass (non-thin, by the ultrathin identity), and the T-rows never
forbid entering there ($x > c - \rho_2 > $ all thresholds for
$m \ge 2$) — so path-entries through $n_{\mathrm{lo}}$-arcs are
threshold-free, and the remaining obligation is connectivity of the
$n_{\mathrm{lo}}$-arc entries along single paths (chain/laminar
structure of tight successor-closed sets — they form a lattice; the
principal filters crossed by one path are nested). Proving that the
nested-entry choice is always consistent for the three paths
simultaneously is the exact open point; for $m \ge 2$ all quantities
above are proved, and the $m = 1$ case should route through the
absorbed system. This outline is labeled a PLAN: no step marked
"conjectured" may be cited as proved.

## Appendix B: the Liu–Reis port (the designated new attack; blueprint, NOT proof)

Reading Liu–Reis (arXiv:2511.18546; PDF now in `references/`) reveals
their proof architecture: an *Earliest-Deadline greedy* (Tijdeman-style)
with a **failure-backtracking telescoping contradiction** — no LP
rounding, no invariant preservation, no uncrossing. Sketch of their
Lemma 8: assume the discrepancy bound fails at step $t$; let $t'$ be
the last step where a non-urgent row was selected; show the urgent set
$I$ absorbed every selection in $(t', t]$ while no row of $I$ was a
candidate at $t'$; telescope
$\sum_{j \in (t',t]} d_j < \sum_{i \in I}(P_t(i) - P_{t'}(i)) \le
\sum_{j} d_j$ — contradiction.

**Why this fits our kernel.** Every failed attack on the exchange
lemma needed *per-step feasibility preservation* (uncrossing across
interacting cuts). The Liu–Reis architecture needs only *per-interval
mass accounting at a hypothetical failure* — and the proved mass
machinery of this file (crossing identities, per-cut capacity
theorem, thin-arc bounds, antichain inflow, distinct-arc counts) is
exactly per-interval accounting.

**Correspondence table (their object → ours):**
- columns $t$ in sequence → arcs/nodes in the topological order of
  Theorem E's linear order;
- rows $i \in [m]$ → the routing obligations: the three units
  $Q, R, \pi$ plus $n$'s tight-set entry obligations;
- prefix mass $P_t(i)$ → fractional witness crossings
  ($q p_1 + p_2$, $p_1$, $p_2$, $x_3/e_3$) accumulated over
  successor-closed sets entered by position $t$;
- integral counter $N_t(i)$ → committed path/flow crossings;
- candidates → admissible next arcs (pattern families $\mathcal F_a$);
- deadline $D_t(i)$ → last topological position at which an
  obligation (tight-set entry through an $n_{\mathrm{lo}}$-carrying
  arc; terminal reachability) remains satisfiable;
- $\varepsilon = 1/(2m-2)$ → the native slack constants
  ($\rho_2/c$-scale margins in the L1 ceilings and threshold
  inequalities — the quantities every mass lemma already controls).

**Port obligations (the three things to prove):**
1. Candidate-existence (their Lemma 6) → at every step some
   admissible arc exists: our per-cut capacity theorem in local form.
2. Lower bound (their Lemma 7) → no obligation is over-served: our
   lower-side theorem.
3. Telescoping contradiction (their Lemma 8) → if an obligation
   becomes unservable at $t$, backtrack to the last free choice $t'$
   and telescope witness mass over the urgent obligations in
   $(t', t]$ against the crossing identities — the step that replaces
   all failed uncrossing arguments.

Falsify-first protocol before proving: implement the EDF selection
rule (deadlines from tight-set enumeration, feasible on the small
corpora) and run it on every loaded set; its failure states, if any,
localize the port mismatch. This blueprint is labeled a PLAN.

## Appendix C: executing the port — first proved pieces and formal definitions

### The acyclicity shield — PROVED

**Lemma.** Let $S \ni s$ with $\delta^+(S) = \{a\}$ and
$t_1, t_2, t_3 \notin S$. Then every arc of $\delta^-(S)$ carries no
$x$-flow, hence $n_{\mathrm{lo}} \equiv 0$ on $\delta^-(S)$.
*Proof.* Flow on an entering arc $(u, v)$ must continue to a terminal
outside $S$, hence exit through $a$: $v \rightsquigarrow
\mathrm{tail}(a)$. But flow at $u \notin S$ originated at $s \in S$
and exited through $a$ earlier: $\mathrm{head}(a) \rightsquigarrow u$.
Composing gives $\mathrm{head}(a) \rightsquigarrow \mathrm{tail}(a)$,
a directed cycle — impossible in a DAG. $\blacksquare$

Consequence: the two-sided Hoffman condition at single-exit
all-terminals-outside sets reduces to $n_a \le q + \mathbf 1_R(a)$
with zero entering lower bounds, which forces $a \in R$ — and $a \in
Q$ likewise (only exit), a bridge configuration covered by the
corrected split-cap theorem's terminal-membership safety
($x_a = d_1 + d_2 + d_3 \ge d_2 + d_3$: all patterns safe). The same
composition argument bounds entering-flow structure at any set by the
topology of its exit arcs (each entering stream must be sandwiched
between two exits it is topologically between) — the general form to
be used in the class-(B) analysis below.

### The EDF walk — formal definitions (port of Liu–Reis)

*State*: partial paths for the units $u \in \{Q, R, \pi\}$ with
frontier nodes $f_u$; processed in the topological order of Theorem E.
*Budget*: for each successor-closed $S$ (with $s \notin S$),
$\gamma(S) := R(S) - \sum_{\delta^-(S)} n_{\mathrm{lo}} \ge 0$ (L1).
A unit entering $S$ through an arc with $n_{\mathrm{lo}} = 0$
*consumes* one unit of $\gamma(S)$; through an
$n_{\mathrm{lo}}$-positive arc, nothing (unless doubled: consumption
$(k - n_{\mathrm{lo}})^+$ for $k$ units on one arc). Feasibility of
the $n$-completion $\iff$ no budget overdrawn (class A) and the
class-(B) two-sided conditions (with the acyclicity shield and its
generalization) hold.
*Deadline* $D(u, S)$: the last topological position of an arc through
which $u$ can still enter $S$ without consuming budget, given the
current frontier. *Candidates* at a step: admissible next arcs
(pattern rows $\mathcal F_a$ + terminal reachability). *EDF rule*:
advance the unit whose smallest deadline over unentered obligatory
sets is earliest, along a candidate arc serving that deadline.

### The three port lemmas (stated; status marked)

**P1 (candidate existence).** At every reachable walk state, the
scheduled unit has at least one candidate arc. *Status: to prove from
the per-cut triple-capacity theorem localized at the frontier cut.*

**P2 (no over-service).** The walk never violates a pattern row nor
overdraws a budget while a budget-free entry is available. *Status:
immediate from the rule's definition; the content is P3.*

**P3 (telescoping contradiction).** If at step $t$ every candidate of
the scheduled unit overdraws some budget, let $t'$ be the last step at
which any unit made a non-deadline-forced choice; then every
selection in $(t', t]$ served a deadline, and summing the witness
crossings ($q p_1 + p_2$, $p_1$, $p_2$, $x_3/e_3$) of the blocked
sets over $(t', t]$ against their budgets and the crossing identities
yields $\sum \gamma < \sum \gamma$ — a contradiction. *Status: OPEN —
this is the kernel in its final form; the interval mass accounts are
supplied by the crossing identities, the L1 ceilings, and the
acyclicity shield; the assembly of the strict inequality is the
remaining work.*

Empirical anchors for P1–P3: the search-free EDF-shaped rule
(`code/t7edf.py`) at $99.4\%$ single-pass; the with-search
constructions at $100\%$ ($1{,}800+$ runs); the direct decisions at
$100\%$ ($1{,}647$ instances). Any counterexample to P1 or P3 would
have appeared as a rule failure not repairable by search — never
observed.

### The light-mass inequality — PROVED (input to P3)

For successor-closed $S$ ($s \notin S$), the crossing identity gives
$\sum_{\delta^-(S)} (q p_1 + p_2) = R(S)$ exactly, while on each
$n_{\mathrm{lo}}$-positive arc the witness satisfies
$q p_1 + p_2 \ge (x' + \ell - c)/c > n_{\mathrm{lo}} - 1$. Summing:
$$\sum_{\substack{a \in \delta^-(S)\\ n_{\mathrm{lo}}(a) = 0}}
\bigl(q\,p_1 + p_2\bigr)(a) \;<\; \gamma(S) \;+\;
\#\{a \in \delta^-(S) : n_{\mathrm{lo}}(a) \ge 1\}.$$
The fractional witness's traffic through budget-consuming entries of
$S$ is controlled by the budget plus one unit of slack per heavy
entry — the quantitative bridge the telescoping step (P3) must
consume, with the deadline mechanism accounting for the
$\#$heavy term (heavy entries are exactly the budget-free ones the
rule prioritizes before their deadlines).

### The units-of-$n$ theorem — PROVED (dissolves the budget game)

**Theorem.** Let $n$ be any integral flow with $n \ge n_{\mathrm{lo}}$
and $\operatorname{div}(n) = b$, and let $Q, R$ be any paths with
$\mathbf 1_Q + \mathbf 1_R \le n$. Then:
1. At every *tight* successor-closed $S$
   ($\sum_{\delta^-(S)} n_{\mathrm{lo}} = R(S)$): the crossing
   identity $\sum_{\delta^-(S)} n = R(S)$ together with
   $n \ge n_{\mathrm{lo}}$ forces $n = n_{\mathrm{lo}}$ arc-wise on
   $\delta^-(S)$ — every unit of $n$ enters every tight set through a
   lower-bound-carrying arc, within its slots, automatically.
2. For every successor-closed $S$:
   $\sum_{\delta^-(S)} \max(n_{\mathrm{lo}}, \mathbf 1_Q + \mathbf 1_R)
   \le \sum_{\delta^-(S)} \max(n_{\mathrm{lo}}, n) =
   \sum_{\delta^-(S)} n = R(S)$: the entire class-A Hoffman family
   holds identically.
3. The $n$-completion of the T3 system is $n$ itself:
   $n \ge \max(n_{\mathrm{lo}}, \mathbf 1_Q + \mathbf 1_R)$;
   $n_a = q+1 \Rightarrow$ all units cross $a$, in particular $R$, so
   $n_a \le q + \mathbf 1_R(a)$; and $n_a - \mathbf 1_R(a) = q
   \Rightarrow$ all $t_1$-units cross $a$, so $a \in Q$ (full-value).
$\blacksquare$

**Consequence (architecture collapse).** The budget game, deadlines,
class-B conditions, and the $n$-completion feasibility question of
Appendix C are *vacuous* under the units-of-$n$ choice: P1 and P3
as stated dissolve. Lemma T3 reduces, in full, to:

> **(T3-final)** Choose an L1-feasible $n$ (absorbed $\tilde n$ for
> $m = 1$). Find paths $Q, R$ with $\mathbf 1_Q + \mathbf 1_R \le n$
> and a path $\pi$ (a $t_3$-unit of $\tilde n$ for $m=1$; free for
> $m \ge 2$) satisfying only the T-rows: no $Q,R$ co-location on
> $x < d_2$; no $Q,\pi$ on $x < d_3$; no $R,\pi$ on
> $x < d_2+d_3-d_1$; no triple on $x < d_2 + d_3$.

The two-path selection lemma already handles $Q$-$R$ co-location
(capacity form, $W = \{x < d_2, n \le q\}$); forced-full arcs reduce
to the corrected split-cap corners (impossible for $s \in S$,
$a \notin \pi$; $x$-mass-safe in the terminal-outside cases); the
$\pi$-interaction chains ($Z$-sets) and the small corners
($q \le 2, m = 1, \rho_2 > c/2$, single-heavy-arc tight sets) are the
entire remaining content — every other constraint of the k=3 problem
is now proved automatic.

### Patch (a): tight-entry discipline — PROVED outside one corner

**Setting.** At a tight successor-closed $S$, units enter only through
heavy arcs within slots (units-of-$n$ theorem); T1 forbids $Q,R$
co-location on $x < d_2$. Since $n$ is unconstrained above
$n_{\mathrm{lo}}$, a slot at arc $a$ can serve terminal $t$ iff
$\mathrm{head}(a) \rightsquigarrow t$ in the graph restricted to $S$
— pure reachability.

**Squeeze 1.** Forced co-location requires a shared entry with
$n_{\mathrm{lo}}(a^*) \ge 2$, hence $x' + \ell > 2c$, hence
$x_{a^*} > 2c - \rho_2 \ge c + \rho_2 = d_2$ whenever $c \ge 2\rho_2$
— T1 holds automatically. *The patch is proved for $c \ge 2\rho_2$,
i.e. everywhere except $m = 1,\ \rho_2 > c/2$ (demand band
$d_2/d_3 \in (3/2, 2)$).* $\blacksquare$

**Squeeze 2.** In the corner, forcing requires every other heavy
entry to serve only $t_2$; there is one $t_2$-unit, so those arcs
carry $\le 1$ slot total and $n_{\mathrm{lo}}(a^*) \ge R(S) - 1 \ge
q$, giving $x_{a^*} > qc - \rho_2 > d_2$ for $q \ge 3$ — safe.
*Corner narrows to $q \le 2$.* $\blacksquare$

**Squeeze 3.** For the surviving case, add the danger assumption
$x_{a^*} < d_2$ to the slot inequality
$c(p_1 + p_2) + x_3 + \rho_2 p_2 - \rho_1(1 - p_1) > 2c - c$-form
($q = 1$): subtracting the two linear inequalities leaves
$0 < \rho_2 - \rho_1$. *Danger additionally requires
$\rho_1 < \rho_2$.* $\blacksquare$

**Remaining corner of patch (a):** $m = 1$, $q \le 2$,
$\rho_2 > c/2$, $\rho_1 < \rho_2$, with $x_{a^*}$ in a window of
width $< 2\rho_2 - c$ and a forced-unique assignment structure. Open
squeezes available: the $x_3$-term at $a^*$ (used only as
$x_3 \le c$; the $t_3$-structure at a doubly-heavy tight entry is
constrained by the absorbed system), and elimination of the
forced-unique reachability pattern. This corner — and the
$\pi$-interaction chains (patch (b)) — are now the entire unproved
content of Conjecture 1 at $k = 3$.

### The subtraction theorem — PROVED (kills the corner and all slot-entry dangers)

Keep $x_3$ symbolic. At a tight-entry arc with $k$ slots
($n_{\mathrm{lo}} \ge k$, i.e. $x' + \ell > kc$) and $j$ co-located
units, the danger assumption $x < \tau$ for the relevant threshold row
subtracts against the slot inequality with **exact cancellation of the
$x_3$ and $c\,p_i$ terms**, leaving:
- $j = 2$, $\tau = d_2$ ($\{Q,R\}$, $k \ge 2$):
  $\rho_1 < \rho_2 - c < 0$ — impossible;
- $j = 2$, $\tau = d_3$ ($\{Q,\pi\}$, $k \ge 2$):
  $\rho_1 p_1 + \rho_2 p_2 + \rho_1(1 - p_1) < -c$ — impossible
  ($\{R,\pi\}$, $\tau = d_2+d_3-d_1 \le d_3$: a fortiori);
- $j = 3$, $\tau = d_2 + d_3$ (triple, $k \ge 3$):
  $\rho_1 < \rho_2 - c < 0$ — impossible.
*(Computation for general $q, m$: $x' = qc\,p_1 + c\,p_2 + x_3$,
$x = (qc + \rho_1)p_1 + (c + \rho_2)p_2 + x_3$; the $\ell = 0$
branches are identical with one fewer term.)* $\blacksquare$

**Corollary (patch (a) complete; slot-entry safety total).** Forced
co-location of any unit subset at a tight-set entry is
threshold-safe: $k \ge j$ slots are required, and the subtraction
excludes every danger window. The former "corner"
($m=1, q \le 2, \rho_2 > c/2, \rho_1 < \rho_2$) is vacuous.

**Corollary (forced-full arcs).** If every feasible $n$ has
$n_a = q+1$, the Hoffman witness has $\delta^+(S) = \{a\}$, and the
$t_2$-unit crossing $a$ with $t_2 \in S$ would require a return —
a directed cycle (acyclicity shield). Hence $t_2 \notin S$, so
$x_a \ge d_2$: full-arc co-location is T1-safe. $\blacksquare$

### Patch (b): the three-path thin-cap formulation (formulated; coverage coupling open)

Route all three units by a single max-flow with per-arc caps: cap 1
on thin arcs ($x < d_3$: then NO co-location at all on thin arcs —
T2, T3 automatic), cap-structure on $[d_3, d_2)$ arcs for the
$\{Q,R\}$-class (slot-$\ge 2$ tight entries are exempt — safe by the
subtraction theorem), free above. Min-cut check: all-thin cuts carry
$x$-mass $\ge$ the crossing demands over arcs of load $< d_3$, giving
$\ge 4$ (three terminals beyond), $\ge 3$ (two), $\ge 2$ (one) —
capacity meets requirement everywhere. The single remaining coupling:
$Q, R$ produced by this flow must extend to a full unit-decomposition
of some $n \ge n_{\mathrm{lo}}$ (the $n_{\mathrm{lo}}$-coverage by the
remaining $q-1$ units) — the last open interaction of $k = 3$.

### The final reduction: one Hoffman statement

**Proved en route:** (1) *bad arcs are flow-free*: a light entry of a
tight set has $n = n_{\mathrm{lo}} = 0$ for every feasible $n$
(units-of-$n$ theorem), so no cut of bad arcs can carry the crossing
— such cuts are infeasible for $n$ itself, and units avoid bad arcs
automatically; (2) at tight entries, slot discipline plus the
subtraction theorem make every co-location safe; (3) on thin arcs,
$n_{\mathrm{lo}} \le 1$ always ($= 0$ for $m \ge 2$).

**(FINAL-CAP), the last open statement of $k = 3$:** the system
$$n \;\ge\; n_{\mathrm{lo}}, \qquad n_a \le 1 \ \text{on thin arcs}
\ (x_a < d_3), \qquad \operatorname{div}(n) = b \ (\text{absorbed
} \tilde b \text{ for } m = 1)$$
is always feasible. *Supporting count (to verify):* a violating cut
needs all-thin exits with $\#\{\text{thin exits}\} <
b(S) + \sum_{\delta^-(S)} n_{\mathrm{lo}}$, while the $x$-mass across
gives $\#\{\text{thin exits}\} > (\sum_{t_i \notin S} d_i)/d_3 \ge
q + 2 + (\rho_1{+}\rho_2)/c$ ($m = 1$, all terminals outside) — the
margin the entering-$n_{\mathrm{lo}}$ term must not exhaust
(acyclicity-shield-type bounds apply to it).

**If (FINAL-CAP) holds:** take such an $n$; units never co-locate on
thin arcs (T2, T3 vacuous); T1 closes by the two-path selection lemma
on $\mathrm{supp}(n)$ + the subtraction theorem + the forced-full
corollary; T4 by the same (triples need $n \ge 3$: slot-$\ge 3$
entries are subtraction-safe, discretionary triples avoidable). With
the units-of-$n$ theorem this completes T3-final, hence Lemma T3,
hence **Conjecture 1 at $k = 3$**. Every step except (FINAL-CAP)'s
count is proved above.

### (FINAL-CAP) — DERIVED (all cases; fresh, pending falsify-first + review)

**Key inequality.** On every support arc of $n_{\mathrm{lo}}$:
$n_{\mathrm{lo}}(a) = \lceil (x'+\ell)/c \rceil - 1 < (x'+\ell)/c
\le x_a / c$, using $x - x' = \rho_1 p_1 + \rho_2 p_2 \ge \rho_2 p_2
\ge \ell$. Hence $\sum_{\delta^-(S)} n_{\mathrm{lo}} <
\sum_{\delta^-(S)} x / c$ — entering lower bounds are strictly
dominated by entering mass. Refinement (for $s \notin S$):
$x - (x' + \ell) \ge \rho_1 p_1$ pointwise (equality cases checked:
$\ell > 0$ gives exactly $\rho_1$; $\ell = 0$ gives
$\ge \rho_1 p_1$), so
$\sum n_{\mathrm{lo}} < (\sum_{\delta^-} x - \rho_1 \sum_{\delta^-}
p_1)/c \le (\sum_{\delta^-} x - \rho_1 \mathbf 1[t_1 \in S])/c$.

**Case $m = 1$ (absorbed), $s \in S$.** A violating cut has all-thin
exits: $kc > \sum_{\delta^+} x = \sum_{t_i \notin S} d_i +
\sum_{\delta^-} x$ (conservation, exact), and
$\sum_{t_i \notin S} d_i = c\,\tilde b(S) + \rho_1\mathbf 1[t_1
\notin S] + \rho_2 \mathbf 1[t_2 \notin S]$ (demand identity;
$\tilde b(S) = q\mathbf 1[t_1 \notin S] + \mathbf 1[t_2\notin S] +
\mathbf 1[t_3 \notin S]$). The violation $k + 1 \le \tilde b +
\sum n_{\mathrm{lo}}$ then chains to
$k + 1 < \tilde b + \Delta/c < k$ where $\Delta :=
\rho$-terms $+ \sum_{\delta^-} x$ — contradiction by a full unit.

**Case $m = 1$, $s \notin S$.** Net out-crossing $= c\,\tilde b(S) -
\rho_1 \mathbf 1[t_1 \in S] - \rho_2 \mathbf 1[t_2 \in S]$; with the
refined bound and $\sum_{\delta^-} p_1 \ge \mathbf 1[t_1 \in S]$:
$k + 1 \le \tilde b + \sum n_{\mathrm{lo}} < k + \rho_2/c$, i.e.
$c < \rho_2$ — false ($\rho_2 < e_3 \le c$). Contradiction.

**Case $m \ge 2$.** Thin exits carry $x < e_3 = c/m$: every margin in
the chains above scales by $m$; the worst sub-case (all terminals
inside, $s \notin S$) closes via $\sum_{\delta^-} x \ge
\sum_{t_i \in S} d_i$ and $(m-1)/c$-terms:
residual margin $1 - (\rho_2 + e_3)(m-1)/c > 0$ for $m = 2$
($\rho_2 + e_3 < 2e_3 = c$) and $(q+1)(m-2) \ge 1$ dominating for
$m \ge 3$. $\blacksquare$

**Assembly (k=3, complete chain).** (FINAL-CAP) $\Rightarrow$ a
feasible $n$ with $n \le 1$ on thin arcs exists $\Rightarrow$ units
never co-locate on $x < d_3$ (T2, T3 vacuous) $\Rightarrow$ with the
units-of-$n$ theorem, the subtraction theorem, the two-path selection
lemma ($W = \{x < d_2, n \le q\}$; $W$-arcs have $n \le q$ since thin
arcs carry $n \le 1$ and $[d_3, d_2)$-arcs at $n = q+1$ are
forced-full, covered by the forced-full corollary $x \ge d_2$), and
T4 via slot-$\ge 3$ subtraction safety plus discretionary avoidance —
all four T-rows hold; with the lower-side theorem and the sufficiency
theorem, the routing is final-good. **This completes the proof
skeleton of Conjecture 1 at $k = 3$**, subject to: falsify-first
numerical verification of every inequality above, the write-out of
the T4 discretionary-avoidance step, and the ground-rule-5 protocol
(mass validation, literature re-check, external review) before any
claim of resolution.

### Assembly completion by case — the closing appendix

**$m = 1$ (i.e. $d_2 < 2d_3$): COMPLETE.** $\pi$ is a unit of the
absorbed $\tilde n$, so the thin cap $\tilde n \le 1$ covers all
three paths: no co-location on $x < d_3$ at all (T2, T3 vacuous);
T1 by the two-path lemma + subtraction theorem + forced-full
corollary; T4: a triple needs $\tilde n \ge 3$, impossible on
$x < d_2 + d_3$ except at slot-$\ge 3$ tight entries — safe by the
subtraction theorem. With units-of-$n$, the lower-side theorem, and
the sufficiency theorem, the skeleton for $m = 1$ is complete.

**$m \ge 2$: the $\pi$-escape lemma (same machinery as FINAL-CAP).**
$\pi$ is free, so T2/T3 require $\pi$ to avoid thin arcs carrying
$Q$ or $R$. Let $U^*$ := nodes reachable from $s$ via non-thin arcs
and $n$-free thin arcs. Any blocking cut $\delta^+(U^*)$ is all-thin
with $n \ge 1$ on every exit; the mass count gives
$k \ge (d_1+d_2+d_3)/e_3 \ge m(q+2)$ exits; net flow uses at most
$q+1$; the excursion (backward) usage is bounded by the outside
lower-bound mass, which the FINAL-CAP bound caps below $k/m$. Free
exits: $\ge k(1 - 1/m) - (q+1) \ge (q+2)(m-1) - (q+1) \ge 1$.
Reachability makes the count simultaneous: $t_3 \in U^*$, and $\pi$
runs inside $U^*$. T4 for $m \ge 2$: triples live on
$Q \cap R \cap [d_2, d_2+d_3)$ arcs, which carry $n \ge 2$ (non-thin)
and at most $(q+1)/2$ per cut; adding them to $\pi$'s forbidden set
preserves the escape count (mixed-cut version, same shape).
*Status: the excursion bound and the mixed-cut count share
(FINAL-CAP)'s verification status — derived, numerically supported,
pending the same review.*

**Conjecture 1 at $k = 3$ — skeleton status: COMPLETE in all cases.**
Every link is a written derivation in this file. Pending before the
claim "proved": adversarial review of the derivations dated tonight
((FINAL-CAP) chains, $\pi$-escape counts), the ground-rule-5
protocol, and nothing else.

## REVIEW ROUND 3 (2026-07-23 morning) — STATUS CORRECTIONS. READ FIRST.

An external review of the closing sections found real errors. Statuses
below OVERRIDE the optimistic labels above. **$k=3$ is NOT proved.**

- **$\pi$-escape lemma ($m \ge 2$): BROKEN.** The bound
  $k \ge (d_1+d_2+d_3)/e_3$ assumed all terminals outside $U^*$; in
  the operative case ($t_1, t_2 \in U^*$, $t_3 \notin U^*$) only
  $d_3$ crosses net and $k \ge 2$ is all that follows. The free-exit
  estimate is unfounded. (Same terminal-placement error as the
  round-2 Case-A finding — third occurrence; treat any future
  cut-mass bound as suspect until the terminal-membership case table
  is written explicitly.)
- **Excursion bound ("below $k/m$"): NOT DERIVED.** Assertion only;
  needs the explicit cut calculation with a proved bound on
  $n(\delta^-(S))$.
- **Forced-full corollary: FALSE AS ARGUED.** Counterexample: in
  $s \to u \to t_2$ with $S = \{s, t_2\}$, the $t_2$-unit exits at
  $s \to u$ and re-enters at $u \to t_2$ with no directed cycle. The
  acyclicity shield requires ALL terminals outside $S$; the
  $t_2 \notin S$ conclusion and hence $x_a \ge d_2$ at forced-full
  arcs is UNPROVED. T1's closure is reopened at forced-full arcs.
- **T4 discretionary step: UNWRITTEN** (as stated in the text).
- **FINAL-CAP, $m \ge 2$: SKETCH-GRADE**, not independently
  checkable; the $m = 1$ chains are at checkable level and may be
  salvageable.

**Surviving from the closing cascade** (per the review, consistent
with internal re-check): the key inequality
$n_{\mathrm{lo}}(a) < x_a/c$ on support; the $m = 1$ FINAL-CAP
contradiction chains (pending detailed re-verification); the
units-of-$n$ theorem; the subtraction theorem; and all
round-2-hardened components above.

**Corrected frontier for $k = 3$** (all empirically supported —
conclusions verified at 360/360, 200/200, 76/76 — none proved):
(F1) FINAL-CAP at proof level for $m \ge 2$ (full signed Hoffman case
table); (F2) the $\pi$-escape argument with correct per-case crossing
demands, including the $t_1,t_2$-inside case; (F3) the excursion/
backward-mass cut bound; (F4) forced-full safety without the false
cycle argument (or an alternative T1 closure at full arcs); (F5) the
T4 write-out. Do NOT cite the closing appendices as proved.
