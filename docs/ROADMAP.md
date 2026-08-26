# ROADMAP — selected \(k=3\) proof route

Date: 2026-07-25.

This is the sole live work queue. It is generated conceptually from the
unchecked nodes in [`../REVIEW.md`](../REVIEW.md) and the target-rooted
graph [`deps.json`](deps.json). The previous repository-wide queue is
preserved unchanged at
[`../archive/old-roadmaps/ROADMAP-before-live-closure-2026-07-25.md`](../archive/old-roadmaps/ROADMAP-before-live-closure-2026-07-25.md).

## Target and selected route

The target is Conjecture 1 for \(k=3\), node Q2-14.

1. The divisible case \(d_3\mid d_2\) is closed by Theorem B.
2. In the nondivisible regime, universal joint selection (JS) is a proved
   sufficient condition for a final-good routing.
3. The selected route to general JS is the exhaustive split:
   - \(m=q=1\);
   - \(m=1,\ q\ge2\);
   - \(m\ge2,\ q=1\);
   - \(m\ge2,\ q\ge2\).

Only the first branch currently has a conditional assembly. The other
three are explicit open leaves with no complete assembly.

## Open mathematical leaves

### L1. Q2/PC2 at \(m=q=1\)

**Exact target:** Q2-09, one possibly weaving \(s\)-to-\(t_3\) path whose
lower-positive entries meet the exact relief inequality for **every**
finite-cap cut simultaneously, after charging the thin exits used by
that same path.

Known facts:

- Q2-01--Q2-04—the exact \((\nu,\pi)\) reformulation, all-cut relief
  calculus, complete terminal-placement theorem, and finite-cap deficit
  comparison—are fully graph-level Lean-verified;
- Q2-09a is graph-level Lean-verified: every finite-cap deficit is at
  most the number of lower-positive entries, and an integral
  path-independent residual exists with lower \((L-1)^+\) and cap one
  on every thin or mid arc;
- Q2-09b is adversarially audited and graph-level Lean-verified: for a
  fixed integral carrier, any fractional \(t_3\)-labeling in the exact
  integer box rounds to one \(s\)-to-\(t_3\) path;
- every positive-baseline finite-cap cut has a lower-positive entry, but
  this does not prove that one common path can use the required entries;
- the exact remaining issue is joint carrier selection: find an integral
  CAP-M1 carrier whose fractional \(t_3\)-labeling fiber is nonempty;
- the exact lower-window implications
  \(cL-x'<\rho _2p_2-\rho _1(1-p_1)
  \le\rho _1(p_1+p_2-1)\) on every lower-deficient arc are
  paper-proved and graph-level Lean-verified. Deficient arcs have blue
  mass greater than one, positive support in both blue commodities, and
  are pairwise comparable by directed precedence. The witnessing
  commodity/path may depend on the arc pair; no common path or carrier
  selection follows;
- a direct exact Farkas gate separates fractional labelled feasibility
  from integral projection. Relaxed SAT controls refute CAP combined
  only with the base lower/class rows, the first three progressive local
  rows, or the older discounted support row. The base lower/class rows
  plus the blue-excess row have bounded UNSAT support through seven
  vertices even without separately requiring CAP, but eight-vertex runs
  timed out and the all-DAG implication is open;
- the abstract integral projection has an exact cut form: its only
  genuine extra rows exclude a sole load-two mid exit across a cut with
  \(s,t_3\) inside and \(t_1,t_2\) outside. This identifies the
  doubled-mid bridge obstruction but does not prove boxed integrality;
- the combined projected cut function is not submodular even on an
  integral labelled carrier, so naive combined uncrossing is invalid;
- the joint constraint matrix has a determinant-\(2\) minor, so naive
  total unimodularity is not a valid proof;
- an exact six-vertex Q2-feasible control forces all three labelled
  marginals to move from an original \(9/10\)-branch allocation, so no
  construction may freeze even one normalized commodity;
- a positive-support exact instance refutes the stronger claim that
  every carrier minimizing the number of doubled mid arcs is labelable:
  seven carriers minimize, six label, and one does not;
- another positive-support exact instance refutes globally minimizing
  the full red-box distance as an every-minimizer selector: 20 carriers
  tie, 18 label, and two do not, while all \(\Phi\)-minimum carriers in
  that instance label;
- a third positive-support instance refutes nearest-normalized-aggregate
  selection even existentially: the unique carrier nearest to
  \(p_1+p_2+p_3\) is nonlabelable, while all 27 \(\Phi\)-minimum
  carriers label;
- the surviving carrier leads are existence of some labelable
  doubled-mid minimizer and, more sharply, maximizing red-box overlap
  among those minimizers; both remain unproved;
- bounded abstract fractional/integral-gap searches through all terminal
  placements on seven vertices found no gap, but are evidence only;
- the deficit-one and deficit-two shortcuts are false;
- no constant deficit bound is assumed;
- `nu3-ferry` and the deficit-three two-track instance are mandatory
  positive controls.

Closing L1, after certifying its dependencies, closes only JS at
\(m=q=1\).

### L2. JS at \(m=1,\ q\ge2\)

**Exact target:** Q2-11b.

The old S2X simultaneous-cap statement is false. No replacement
conditional assembly is currently recorded. The first task is not to
reuse the \(q=1\) proof automatically; it is to state and falsify a
candidate bridge from certified carrier/path tools to the exact scoped JS
statement.

### L3. JS at \(m\ge2,\ q=1\)

**Exact target:** Q2-11c.

The NEG-V1 simultaneous-cap extension is false. K43--K45 are possible
research targets, not established prerequisites. Any chosen architecture
must first prove an exact conditional assembly.

### L4. JS at \(m\ge2,\ q\ge2\)

**Exact target:** Q2-11d.

V1Q2 is a certified carrier-cap theorem, but no audited implication from
V1Q2 to full scoped JS is present. The missing labelled joint-selection
content must be stated rather than inferred from capacity.

## Certification gaps on the selected route

These are not new mathematical conjectures, but the proof cannot be
declared fully certified while they remain:

1. **Q1:** obtain external specialist review. The full exact Lean
   formalization of Q1-01, Q1-02, and Q1-14--Q1-24 is complete; the
   unsent review packet is
   [`../proofs/Msverify/K3/Q1/reviews/ExternalReviewPacket.md`](../proofs/Msverify/K3/Q1/reviews/ExternalReviewPacket.md).
2. **Q2-10:** re-audit the conditional \(m=q=1\) assembly with its proof
   dependencies separated from its three antecedents; formalize it after
   Q1 and Q2 have exact interfaces.
3. **A01--A03:** add end-to-end graph-level Lean wrappers. The generic
   binary and four-regime logical splits already compile, but do not by
   themselves formalize JS or the conjecture.

## Sequential work order

1. **Resolve Q2-09 falsify-first.** First prove or refute fractional
   labelled feasibility from CAP-M1 and the literal lower window, using
   the certified lower-deficit blue-overlap row without promoting its
   bounded SMT support. Independently prove or refute integral
   projection of the abstract fractional labelled system. Proofs of both
   implications would suffice for Q2-09. A counterexample to either
   abstract implication refutes only that route unless it is reconstructed
   as a valid Q2 real-flow instance with the full literal window. The exact
   equivalent target is existence
   of an integral CAP-M1 carrier with a nonempty fractional
   \(t_3\)-labeling fiber. Do not infer projection integrality from fixed-fiber
   integrality or bounded UNSAT searches. The current tested lead is
   existence of some carrier minimizing doubled-mid count
   \(\Phi(N)=\sum_{a\ {\rm mid}}\max\{N(a)-1,0\}\), with the sharper
   tie-break maximizing normalized third-flow mass on carrier support
   and again on doubled mid arcs. The universal every-minimizer version
   is exactly false, as is universal labelability after globally
   minimizing the full red-box distance without the primary
   \(\Phi\)-objective. The surviving lexicographic versions have finite
   exact support but no all-DAG proof.
2. **Close and audit Q2-10/Q2-11.** This establishes the smallest scoped
   JS theorem only.
3. **Resolve Q2-11b.**
4. **Resolve Q2-11c.**
5. **Resolve Q2-11d.**
6. **Apply A03 to obtain general JS, then A02/B05 to obtain \(k=3\).**
7. **Run the final end-to-end paper, Lean, adversarial, exact-computation,
   literature, and external-specialist gates.**

The order between steps 3--5 may change only after a new proved dependency
or reduction justifies the change. Finishing one branch never promotes
another.

The current continuation packet is
[`../research/K3/Q2/HANDOFF.md`](../research/K3/Q2/HANDOFF.md).

## Archive boundary

Do not work through the comprehensive audit sequentially. Independent
results, alternative routes, exact refutations, and historical programs
are indexed at [`../audits/all-results/`](../audits/all-results/).

An archived statement returns to this queue only if:

1. a precise live theorem cites it;
2. its full dependency closure is reintroduced into `deps.json`; and
3. its statement, Markdown proof, Lean scope, and adversarial status are
   rechecked under the current hypotheses.

## Required verification discipline

- Mathematical proof, exact finite certificate, and computational evidence
  remain separate statuses.
- Every changed hypothesis invalidates downstream dependencies until
  rechecked.
- Every cut proof enumerates both source placements and every terminal
  placement.
- Every counting inference distinguishes exits, reachable exits, usable
  exits, label-compatible exits, and capacity.
- UV runs Python gates; Lean runs from `proofs/`.
- No claim of \(m=q=1\), \(k=3\), or general resolution is allowed until
  its complete root closure has all applicable checklist gates closed.
