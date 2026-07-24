# Audit directory — AUDITOR.md deliverables (2026-07-23)

Adversarial audit, formalization, and manuscript reconstruction of the
$k=3$ proof attempt for Morell–Skutella Conjecture 1. Every pre-existing
status label was independently re-checked; assume nothing outside this
directory reflects post-audit status.

| deliverable | file(s) | contents |
|---|---|---|
| A — theorem inventory | `INVENTORY.md`, `INVENTORY-2.md` | every claim classified + audited (C1–C30, THEOREM.md items, refuted ledger) |
| B — clean manuscript | `MANUSCRIPT.md` | precise definitions, audited theorems, atomic proofs, open obligations only — no historical/false material |
| C — gap report | `GAPS.md` | 16 gaps: location, missing implication, counterexamples, downstream, local/conceptual |
| D — dependency graph | `DEPENDENCIES.md`, `deps.json` | recomputed from scratch; no proved node depends on an open one |
| E — Lean project | `msverify/` | compiles clean, zero `sorry`, standard axioms only (`lake build`) |
| F — correspondence | `LEAN-CORRESPONDENCE.md` | exactly what is and is not machine-checked |
| G — central open theorem | `OPEN-THEOREM.md` | Conjecture JS + negation + necessary/sufficient conditions + smallest open case |
| H — research targets | `TARGETS.md` | five precise propositions/searches (T1–T5) |
| round-8 review | `REVIEW-S17-ROUND8.md` | adversarial audit and repairs for MANUSCRIPT §§17.2–17.4 |
| falsifier | `code/fc_check.py` | exact-arithmetic exhaustive-cut falsifier for FINAL-CAP + audit chain (1,110 flows, 0 violations, control validated) |

## Headline audit results

1. **FINAL-CAP is now proved in both regimes** (MANUSCRIPT.md §9): the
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
   (F4), $\pi$-escape count (F2), excursion bound (F3), T4 write-out
   (F5); plus newly found open gaps G3 (thin-cap $m=1$, $s\notin S$,
   $\rho_2>c/2$) and G5, and a downgrade of the blocking-cut structure
   theorem to sketch.
5. **The subtraction theorem collapsed to one line** (AL.5); its
   consequences and the whole scalar window algebra are Lean-verified.
6. **$k=3$ remains NOT proved.** All residual uncertainty is the joint
   selection theorem (OPEN-THEOREM.md), whose $m=1$, $q=1$ case is the
   designated smallest battlefield.

## Sessions 3–4 supplement (2026-07-23, post-audit)

Later same-day sessions extended this audit: FINAL-CAP proved in both
regimes (reviewed); T1 decided (NEG-V1 refutation certificates,
independently verified; V1Q2/CAP-M1 proved + externally reviewed);
S2X refuted at q≥2, open-and-hardened at q=1; the ordering framework
(MANUSCRIPT §§13–14: PRE/BUF/GAP/REL, MASTER/CORE++/C12+ chains,
family kills) built and validated through review rounds 3–6 (three
channels); PC2 reformulated with proved relief calculus (§15); the
formal k=2 document (`solution/k2/K2-PROOF.md`) and its Lean module
(`Msverify/K2.lean`) added. Current plan + queue: `solution/NEXT.md`.

## Session-5 round-8 supplement (2026-07-23, night)

The adversarial review of MANUSCRIPT §§17.2–§17.4 is
`REVIEW-S17-ROUND8.md`.  It found and repaired three false local
forms (T1 missing C3; S4's wrong suffix modes; wrong split-cost iff),
made the master-span certificate explicit, proved the corrected
multi-thread column algebra, and corrected the length-7 gate
implementation.  The repaired exact run checked 1,582,030 violating
words at four parameter points with zero uncovered.  This was finite
computational evidence only; at the end of session 5 the all-length
Coverage Theorem was still Open.  The session-6 supplement below
records its later paper-level closure.
`MANUSCRIPT.md` contains the corrected statements; `NEXT.md` governs
the live queue.

## Session-6 Q1 closure supplement (2026-07-23)

The former all-length Coverage obligation and the separate PC1d
extension are closed at paper level:

- `Q1-S2X.md` proves placement-complete S2X-q1 by enhanced run
  certificates, conservation-closed boundary frames, and a four-level
  potential.
- `Q1-PC1D.md` states the exact designated-exit model and REL, then
  proves its coverage by ordinary and terminal-thread max-plus states.
- `REVIEW-Q1-SESSION6.md` is the fresh adversarial audit.
- `MANUSCRIPT.md` §§17.5–18 are the proof-status-clean incorporation.

Status: Q1/Lemma OM is **proved on paper (internally audited; pending
external specialist review)**.  Q2 remains open, so no m=1,q=1 or
k=3 resolution is claimed.

## Reproduction

- Falsifier: `cd audit/code && python3 fc_check.py` (needs the repo's
  `solution/code` on path; exact arithmetic; ~2 min).
- Lean: `cd audit/msverify && lake build` (Mathlib cache downloads on
  first run).
