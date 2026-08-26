# Audit directory — 2026-07-23 deliverables

Adversarial audit, formalization, and manuscript reconstruction of the
$k=3$ proof attempt for Morell–Skutella Conjecture 1. The table retains
the original deliverable structure while pointing to each artifact's
new canonical location. Current global status is
[`../docs/STATUS.md`](../docs/STATUS.md).

The canonical live proof audit is now [`../REVIEW.md`](../REVIEW.md), with
the same 64-node target closure in [`../docs/deps.json`](../docs/deps.json).
The current Q2-09 research checkpoint is
[`../research/K3/Q2/HANDOFF.md`](../research/K3/Q2/HANDOFF.md).
The former comprehensive theorem inventory and graph are preserved
byte-for-byte in [`all-results/`](all-results/); completion of an archived
audit stage does not imply membership in the live \(k=3\) proof.

| deliverable | file(s) | contents |
|---|---|---|
| A — theorem inventory | `audits/global/INVENTORY.md`, `audits/global/INVENTORY-2.md` | every claim classified + audited (C1–C30, proofs/Msverify/EstablishedBounds/Proof.md items, refuted ledger) |
| B — clean manuscript | `proofs/Msverify/K3/Core/Proof.md` | precise definitions, audited theorems, atomic proofs, open obligations only — no historical/false material |
| C — gap report | `audits/global/GAPS.md` | 16 gaps: location, missing implication, counterexamples, downstream, local/conceptual |
| D — dependency graph | `docs/DEPENDENCIES.md`, `docs/deps.json`; comprehensive predecessor under `audits/all-results/` | selected \(k=3\) route is target-rooted; independent/history nodes are isolated |
| E — Lean project | `proofs/` | compiles clean, zero `sorry`, standard axioms only (`lake build`) |
| F — correspondence | `archive/formalization/LEAN-CORRESPONDENCE.md` | exactly what is and is not machine-checked |
| G — central open theorem | `research/K3/JointSelection.md` | Conjecture JS + negation + necessary/sufficient conditions + smallest open case |
| H — research targets | `archive/old-roadmaps/TARGETS.md` | five precise propositions/searches (T1–T5) |
| round-8 review | `audits/2026-07-23/reviews/REVIEW-S17-ROUND8.md` | adversarial audit and repairs for the core proof §§17.2–17.4 |
| falsifier | `audits/2026-07-23/verification/fc_check.py` | exact-arithmetic exhaustive-cut falsifier for FINAL-CAP + audit chain (1,110 flows, 0 violations, control validated) |

## Headline audit results

1. **FINAL-CAP is now proved in both regimes** (proofs/Msverify/K3/Core/Proof.md §9): the
   $m=1$ chains were re-verified line-by-line (correct as written), and
   the audit produced a complete proof for $m\ge2$ — formerly open
   frontier item F1 — with explicit terminal-membership case tables.
   Status: *Proved on paper (audit derivation; pending external review
   per process rule 2)*; falsify-first passed.
2. **Two pre-audit "proved" results needed repairs** (both repaired):
   L1/L1′ skipped the $s\in S$ Hoffman case (Lemma U); the lower-side
   theorem was false as stated for $q=1$ without hypothesis
   $n\le q+\mathbf 1_R$, which Theorem UN(3) now supplies from
   domination alone.
3. **One claimed equivalence demoted to a one-way implication**:
   "$k=3\iff$ native no-gap" is proved only as no-gap $\Rightarrow$
   $k=3$; the reformulation-invariance claims are withdrawn (G6).
4. **Confirmed false/open** (round 3 upheld): forced-full corollary
   (F4), $\pi$-escape count (F2), and T4 write-out (F5); historical
   excursion mechanism F3 is now classified more precisely as
   obsolete/unformulated K46. Also newly found were open gaps G3
   (thin-cap $m=1$, $s\notin S$,
   $\rho_2>c/2$) and G5. The historical blocking-cut assertion is now
   classified as obsolete/unformulated K31 rather than a proof sketch.
5. **The subtraction theorem collapsed to one line** (AL.5); its
   consequences and the whole scalar window algebra are Lean-verified.
6. **$k=3$ remains NOT proved.** All residual uncertainty is the joint
   selection theorem (research/K3/JointSelection.md), whose $m=1$, $q=1$ case is the
   designated smallest battlefield.

## Sessions 3–4 supplement (2026-07-23, post-audit)

Later same-day sessions extended this audit: FINAL-CAP proved in both
regimes (reviewed); T1 decided (NEG-V1 refutation certificates,
independently verified; V1Q2/CAP-M1 proved + externally reviewed);
S2X refuted at q≥2, open-and-hardened at q=1; the ordering framework
(MANUSCRIPT §§13–14: PRE/BUF/GAP/REL, MASTER/CORE++/C12+ chains,
family kills) built and validated through review rounds 3–6 (three
channels); PC2 reformulated with proved relief calculus (§15); the
formal k=2 document (`proofs/Msverify/K2/Proof.md`) and its Lean module
(`proofs/Msverify/K2/K2.lean`) added. Current plan + queue: `docs/ROADMAP.md`.

## Session-5 round-8 supplement (2026-07-23, night)

The adversarial review of MANUSCRIPT §§17.2–§17.4 is
`audits/2026-07-23/reviews/REVIEW-S17-ROUND8.md`.  It found and repaired three false local
forms (T1 missing C3; S4's wrong suffix modes; wrong split-cost iff),
made the master-span certificate explicit, proved the corrected
multi-thread column algebra, and corrected the length-7 gate
implementation.  The repaired exact run checked 1,582,030 violating
words at four parameter points with zero uncovered.  This was finite
computational evidence only; at the end of session 5 the all-length
Coverage Theorem was still Open.  The session-6 supplement below
records its later paper-level closure.
`proofs/Msverify/K3/Core/Proof.md` contains the corrected statements; `docs/ROADMAP.md` governs
the live queue.

## Session-6 Q1 closure supplement (2026-07-23)

The former all-length Coverage obligation and the separate PC1d
extension are closed at paper level:

- `proofs/Msverify/K3/Q1/S2X.md` proves placement-complete S2X-q1 by enhanced run
  certificates, conservation-closed boundary frames, and a four-level
  potential.
- `proofs/Msverify/K3/Q1/PC1D.md` states the exact designated-exit model and REL, then
  proves its coverage by ordinary and terminal-thread max-plus states.
- `proofs/Msverify/K3/Q1/reviews/InternalAudit.md` is the fresh adversarial audit.
- `proofs/Msverify/K3/Core/Proof.md` §§17.5–18 are the proof-status-clean incorporation.

Status: Q1/Lemma OM is **proved on paper, internally audited, and exactly
graph-level Lean-verified; pending external specialist review**.  Q2
remains open, so no m=1,q=1 or k=3 resolution is claimed.

## Stage 4 historical-program supplement (2026-07-24)

The sequential H01--H29 audit is closed in
[`proofs/Msverify/K3/Historical/`](../proofs/Msverify/K3/Historical/).
It separates eight valid local lemmas/implications, seven exact
counterexample groups, and fourteen retired or under-specified routes.
The audit newly replaces H04's numerical evidence by a rational
strict-local-minimum certificate and demotes H13/H14 from unsupported
“false” labels to obsolete/unformulated. Lean also proves H03's relative
generic-density step and full graph-flow versions of the H04, H06, H07,
H16, H18, and H21 certificates. No historical route is restored to the
live dependency graph, and no conclusion about JS or \(k=3\) changes.

## Reproduction

- Falsifier:
  `uv run python audits/2026-07-23/verification/fc_check.py`
  (exact arithmetic; ~2 min).
- Lean: `cd proofs && lake build` (Mathlib cache downloads on
  first run).
- Stage 4 exact certificates:
  `uv run python
  proofs/Msverify/K3/Historical/verification/stage4_exact.py`.
