# Project: Resolve Morell–Skutella Conjecture 1

The exact problem statement is [`docs/PROBLEM.md`](docs/PROBLEM.md).
Reference papers are in `references/`.

The only authoritative global research status is
[`docs/STATUS.md`](docs/STATUS.md), and the only live research queue is
[`docs/ROADMAP.md`](docs/ROADMAP.md). The exact selected proof closure is
[`REVIEW.md`](REVIEW.md) together with [`docs/deps.json`](docs/deps.json).
The comprehensive all-results audit under `audits/all-results/` and
historical status reports/roadmaps are records, not live proof
dependencies or instructions. `AGENTS.md` is a symlink to this file.

## Current continuation checkpoint (2026-07-25)

For active Q2-09 work, read
[`research/K3/Q2/HANDOFF.md`](research/K3/Q2/HANDOFF.md) first.
Q2-01--Q2-04 and Q2-09a are graph-level Lean-verified. Q2-09b, the
fixed-carrier fractional-to-integral path reduction, is adversarially
audited and graph-level Lean-verified. Q2-09 remains open:
one must prove or refute existence of an integral CAP-M1 carrier whose
fractional \(t_3\)-labeling fiber is nonempty. Q2-10, Q2-11,
\(m=q=1\), \(k=3\), and Conjecture 1 are not proved.
Exact positive controls already refute completing an arbitrary Q2-09a
residual and using minimum forced-arc cardinality with arbitrary
tie-breaking. A positive-support control also refutes the claim that
every minimum-doubled-mid carrier is labelable. Existence of some
labelable minimum carrier and the lexicographic red-box-overlap
tie-break remain open. A second positive-support control shows why the
order is essential: globally minimizing the full red-box distance has
bad tied minimizers. A third positive-support control has a unique
nonlabelable carrier nearest to \(p_1+p_2+p_3\), while all of its
minimum-doubled-mid carriers label. None of these controls refutes Q2.

## Mathematical Research Policy (mandatory; governs every session)

The goal is to discover mathematical truth, not to complete a proof.
These rules extend the epistemic ground rules below; where they
overlap, both apply.

1. **Never optimize for a completed proof.** Do not prefer a proof over
   identifying a flaw. A correct "this fails here" is strictly better
   than an incorrect proof.
2. **Every theorem is false until fully proved.** Treat every claimed
   theorem as a conjecture until every logical step has been verified.
   Do not mentally promote partially justified statements into
   established facts.
3. **Never silently strengthen statements.** Always distinguish: A ⇒ B;
   A ⇔ B; a sufficient condition; a necessary condition; a proof
   architecture; an equivalent formulation. Never substitute one for
   another.
4. **Never solve a different problem.** Before proving anything,
   restate the exact theorem; verify every later argument proves THAT
   statement, not a stronger, weaker, or modified one.
5. **Never reuse an old lemma after changing assumptions.** When
   hypotheses change: recheck every downstream theorem, verify every
   dependency, and invalidate outdated lemmas until re-proved. Recompute
   the dependency graph in `docs/deps.json`.
6. **Banned connectives.** "Same argument", "similarly", "routine",
   "obvious", "it follows", "margins scale" — unless the omitted
   derivation has actually been checked and cited. Otherwise write
   **GAP:** with the exact missing implication.
7. **Every global argument must be checked against all local
   configurations.** For every cut, reachability, or induction
   argument: explicitly enumerate terminal placements (`s ∈ S`,
   `s ∉ S`, and every subset of terminals inside/outside). Never assume
   the generic case is the only case.
8. **Counting proofs must count the required object.** Number of exits,
   reachable exits, usable exits, free exits, label-compatible exits,
   capacity, and support are all different quantities; every inference
   between two of them requires its own proof.
9. **Evidence is not proof.** MILP verification, random testing, and
   exhaustive finite search increase confidence but prove nothing about
   the general theorem. Label such results "Computational evidence; not
   a proof." Never cite computational success to justify a mathematical
   implication.
10. **When a proof becomes simpler, restart the audit.** Do not patch
    old proofs; re-derive from scratch in the new architecture and
    archive obsolete arguments rather than carrying them forward as
    live claims.
11. **Prefer identifying the remaining obstruction.** If ten pages
    reduce to one unresolved theorem, state that theorem precisely.
    Never claim the proof is nearly complete because only one theorem
    remains—the last theorem may contain essentially the whole
    difficulty.
12. **Adversarial mode is the default.** After every claimed proof:
    attempt a counterexample; hunt for a missing hypothesis; hunt for a
    hidden case split; try to invalidate each implication. Only after
    these fail may confidence increase.
13. **Confidence is earned incrementally.** Never say "proved",
    "complete", or "resolved" unless every logical dependency has been
    audited. Use explicit statuses only: conjectured / heuristic /
    computationally supported / proof sketch / partially proved /
    proved on paper (audited) / pending external review / formally
    (Lean-) verified / false / obsolete.
14. **The objective is mathematical truth.** Not elegance, not
    completion, not optimism. Truth has absolute priority over
    progress.

## Epistemic ground rules

1. **Falsify before proving.** Every candidate lemma gets a
   computational falsifier, with an exact-arithmetic gatekeeper and a
   positive control, before proof investment.
2. **Exact arithmetic decides certificates.** Floating-point results
   are evidence; only exact verification, normally with
   `fractions.Fraction`, justifies "certificate" or "refuted".
3. **Label every claim.** Never claim novelty without a live literature
   search.
4. **Test on the hard set first.** Preserve and exercise engineered
   hard instances and long layered graphs; path enumeration can hide
   the latter.
5. **Never claim the conjecture, or its `k=3` case, is resolved**
   without end-to-end exact validation, a fresh literature check, and
   explicit external-specialist review.

## Operational rules

- Use UV for Python dependencies and commands.
- Use `highspy` directly for MILPs, not SciPy's HiGHS wrapper at
  tolerance boundaries.
- HiGHS `objective_bound` acts as a cutoff: "infeasible" can mean that
  nothing beats the cutoff. Treat it as infeasibility only when the
  model is not independently always-feasible.
- RNG replay must reproduce every random-number-generator call,
  including `shuffle` consumption.
- TU box-flow feasibility needs only LP, not MILP.
- Before trusting changed verification code, run the four regression
  commands documented in `verification/README.md`.
- Long-running sweeps require explicit wall budgets and monitoring.

## Environment

Python dependencies and versions are governed by `pyproject.toml` and
`uv.lock`. Lean and Mathlib versions are governed by
`proofs/lean-toolchain` and `proofs/lake-manifest.json`.

Branch-and-bound is CPU work; MPS/GPU does not help.
