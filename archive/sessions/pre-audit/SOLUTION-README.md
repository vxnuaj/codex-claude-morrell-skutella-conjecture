# Solution directory — Morell–Skutella Conjecture 1

**Outcome in one line:** the conjecture remains open in general; it is
**proved here for k = 2 commodities** (and for chain-tail demands), with
new additive bounds for arbitrary demands (Theorems A–F); for **k = 3**
a complete **candidate proof** exists (`PROOF-K3.md`) whose final links
failed review round 3 — **k = 3 is NOT proved**; frontier F1–F5 is
open. No counterexample found by ~5,000 exact certifications.

| file | contents |
|---|---|
| [HANDOFF.md](HANDOFF.md) | **START HERE** — §0 executive summary: state, supersession guide, code map, next actions |
| [PROOF-K3.md](../../failed-proof-attempts/PROOF-K3.md) | the k=3 candidate proof — the ROUND-3 section at the end OVERRIDES the closing appendices |
| [THEOREM.md](../../../proofs/Msverify/EstablishedBounds/Proof.md) | statements + proofs of the solid results (Theorems A, B, C, D′, E, F; k=2 proved) |
| [LIT.md](../../../docs/LITERATURE.md) | literature sweeps + internal review ledger (novelty status; verification discipline) |
| [NOTES-K3.md](../../failed-proof-attempts/NOTES-K3.md) | historical k=3 program log (superseded; refutation ledgers remain valid) |
| [REPORT.md](../../reports/REPORT.md) | main report: rigor vs evidence, methodology, counterexample constraints |
| [NOTES-H1.md](../../failed-proof-attempts/NOTES-H1.md) | the local-search program: proved reduction, refutation on long graphs |
| [NEXT.md](../../../docs/ROADMAP.md) | **the live k=3 roadmap** (post-audit critical path by regime; order of attack T1–T5) |
| [NEXT-OLD.md](../../old-roadmaps/NEXT-OLD.md) | superseded pre-execution plan (historical; fallback routes in its §4 remain valid) |
| [audit/](../../../audits/) | **AUDITOR.md deliverables A–H** — audited inventory, clean manuscript, gaps, dependency graph, Lean project, open theorem, targets (start at audit/README.md) |
| [code/](../../../experiments/legacy/code/) | all code (map below + HANDOFF §0 for the 2026-07-23 additions) |
| [results/](../../../experiments/legacy/results/) | campaign logs, summary + results-file inventory (`SUMMARY.md`) |

## Code map

| file | purpose |
|---|---|
| `code/usflow.py` | core library: instances, exact (Fraction) verification, MILP adversary (max over fractional flows of min over routings of worst violation) |
| `code/verify_appendix.py` | exact verification of the problem statement's Appendix (cost counterexample + Conjecture 1 holding there) |
| `code/test_k2_theorem.py` | exact end-to-end validation of the k=2 reduction |
| `code/gen.py` | instance generators (literature gadgets, structured zoo, random) |
| `code/campaign.py` | search-campaign driver (sequential) |
| `code/pcampaign.py` | parallel campaign driver (10 workers, LP screens, sign-stop, WL dedup) |
| `code/evolve.py` | evolutionary directed search for counterexamples |
| `code/retry_inconclusive.py` | re-run solver-limited cases |
| `code/tally.py` | regenerate `results/SUMMARY.md` |
| `code/descend.py`, `code/descend_long.py`, `code/descend_mm.py` | potential-descent falsifiers (quadratic / long-graph / minimax) |
| `code/h1lp.py`, `code/h1lp2.py` | LP attacks on the local-min hypothesis (path-based / duality-based, scalable) |
| `code/holes.py` | deep-hole microscope: extremal flows, local-minima census |
| `code/bigadv.py` | enumeration-free adversary (long graphs): feasibility-MIP oracle + sound cutting planes |

Quick start: `cd code && python3 verify_appendix.py && python3 test_k2_theorem.py`
(deps: numpy, scipy, highspy).

## Publication packaging (recommended split, after external review)

1. **Theorem note** (short): MS4 recap, residual Lemma, Theorems A/B/C/D′
   (+ Theorem E after a proper comparison with abstract-network
   switching). Send to specialists for priority/correctness check first.
2. **Computational companion**: adversary formulation, exact-vs-numerical
   epistemic status, positive controls, campaigns, certification gaps,
   enumeration-free long-graph adversary, reproducibility.
3. **Local-search note**: the H1 program (NOTES-H1.md) — now with the
   strict-vs-weak distinction resolved via margin certificates.
4. **Future work**: NEXT.md (kept separate from proved results).
