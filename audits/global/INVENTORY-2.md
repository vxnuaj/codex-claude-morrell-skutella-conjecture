# Deliverable A (continued) — inventory C11–C30 and proofs/Msverify/EstablishedBounds/Proof.md items

**Current-status notice (2026-07-25).** This is the retained 2026-07-23
inventory, not the live checklist. Q2-01--Q2-04 and Q2-09a are now
Lean-verified; fixed-carrier Q2-09b is also Lean-verified; Q2-09 remains
open. Exact positive controls refute residual-first arbitrary selection
and forced-arc cardinality with arbitrary tie-breaking, but not Q2.
Continue from
[`../../research/K3/Q2/HANDOFF.md`](../../research/K3/Q2/HANDOFF.md)
and use [`../../REVIEW.md`](../../REVIEW.md) for live statuses.

## C11. Ultrathin identity

- **Statement.** For the undiscounted bounds ($\beta=x'$):
  (a) $n^0_{\mathrm{hi}}(a)=0\iff x'_a<w(a)\iff x_a<\rho_2$;
  (b) for $m\ge2$, $x_a<d_3\Rightarrow n^0_{\mathrm{lo}}(a)=0$;
  (c) for $m=1$, $x_a<d_3\Rightarrow \tilde n_{\mathrm{lo}}(a)\le1$, and
  $\tilde n_{\mathrm{lo}}(a)=1\Rightarrow n^0_{\mathrm{hi}}(a)\ge1$.
- **Audited status: Verified algebraically** (all three parts re-derived; (a)
  needs the auxiliary implication $x<\rho_2\Rightarrow w>0$, which follows from
  $\rho_1d_2<cd_1$ — included in proofs/Msverify/K3/Core/Proof.md; (b) $x'+\ell<2e_3\le c$;
  (c) $x'+\ell<c+\rho_2<2c$ and the $w+\ell\le\rho_2$ split).

## C12. Z-lemma, single-crossing case

- **Statement.** $Z^0=\{a\in P_3:x_a<d_3\}$. If $S$ certifies infeasibility of
  $\{n\ge n_{\mathrm{lo}},\,n\equiv0$ on $Z^0,\operatorname{div}=b\}$
  (so $\delta^+(S)\subseteq Z^0$, $b(S)+\sum_{\delta^-(S)}n_{\mathrm{lo}}\ge1$)
  and $P_3$ exits $S$ exactly once, then contradiction.
- **Audited status: Partially proved.** Holds for witnesses with $s\in S$
  (if all terminals inside: $b(S)=0$ and entering $n_{\mathrm{lo}}=0$ by the
  unreachability lemma — no violation; if some terminal outside: crossing mass
  $\ge d_3$ through the single thin exit — contradiction). **GAP:** witnesses
  with $s\notin S$ (needing $\sum_{\delta^-(S)}n_{\mathrm{lo}}\ge1+q\mathbf
  1[t_1\in S]+\mathbf 1[t_2\in S]$) are not addressed by the manuscript
  argument. See audits/global/GAPS.md #G5. Downstream impact: low (used only to motivate the
  empirical $Z$-vacuity; not on the surviving critical path).

## C13. Per-cut triple-capacity theorem

- **Audited status: Partially proved.** Each bullet elimination is individually
  **Verified algebraically** once the terminal placement it silently assumes is
  added (the audit wrote out the placements: 2-thin-exit elimination needs the
  pairwise sums $d_i+d_j>2d_3$, which hold in the open regime for every pair;
  the $\{$thin, $n{=}0\}$ elimination needs $s\in S$; etc.). But the theorem's
  quantified claim ("every cut has pattern-capacity $\ge$ number of outside
  terminals") is not established: the case $q\ge3$ with two fat $O'$ exits is
  explicitly left open by the manuscript's own last bullet, and no complete
  enumeration of exit-multisets exists. Also (Part VIII) "pattern-capacity" is
  a per-arc count, not a usable-exit count; the theorem is a necessary-condition
  statement only and is so recorded.

## C14. Blocking-cut structure theorem

**2026-07-24 supersession:** this historical heading is retained verbatim
for zero-loss traceability; the current classification is
**obsolete/unformulated K31**, not a theorem.

The derivation
  line mixes undefined quantities ($\mathrm{bwd}$; "used by $Q$ or $R$" prior
  to any selection; "reachability cut" unspecified) and the claimed inequality
  $\mathrm{bwd}>k(1-\rho_2/c)+e_3/c$ was never derived at the standard of
  Part III. Because the joint selection and conclusion are also not fixed,
  there is no proposition to retain as an open theorem; this is K31. Its
  undefined backward-mass component is separately retired as K46.
  Downstream: narrative localization only; nothing in the surviving chain
  cites it.

## C15. Chain lemma

- **Audited status:** core claim **Proved on paper**: in an integral flow that
  is a sum of 3 unit paths, arcs carrying 2 units are pairwise comparable
  (pigeonhole $2+2>3$; shared unit's path contains both), and pairwise
  comparability is a strict total order (antisymmetry and transitivity via
  DAG reachability composition — spelled out in proofs/Msverify/K3/Core/Proof.md, since
  "comparable" is not transitive for arbitrary arc pairs in a DAG).
  The final application clause ("$\pi$ can ride the whole chain, only the
  sink-side assignment remains") is **Proof sketch** — it asserts a rerouting
  whose compatibility with the other constraints is not established.

## C16. Unblockability of $x_3$-carrying arcs

- **Audited status: Verified algebraically** as a mass statement (a cut with
  $s\in U$, $t_3\notin U$ has $\sum_{\delta^+(U)}x_3\ge d_3$, so thin-only
  crossings require $\ge2$ arcs with $x_3>0$). The surrounding
  "blocking/occupied" framework is informal; no theorem-level claim survives
  beyond the mass statement.

## C17. Distinct-arc counting

- **Statement (with explicit placements).** For $S\ni s$ with all exits thin:
  if $t_1,t_2,t_3\notin S$ then $|\delta^+(S)|\ge4$; if exactly two terminals
  are outside then $|\delta^+(S)|\ge3$. Uses $d_1\ge d_2>d_3$ (open regime).
- **Audited status: Proved on paper** (pure conservation + thinness; all three
  two-terminal placements checked individually).

## C18. Fractional witness theorem

- **Audited status: Proved on paper.** Every constraint row re-verified for
  the point $(n,Q,R,\pi)=(qp_1+p_2,\ p_1,\ p_2,\ x_3/e_3)$, including the
  triple-row LP minimization ($\min\{x:\,p_1+p_2+\pi\ge2,\ 0\le\cdot\le1\}
  =d_2+d_3$, attained loading the two smallest demands). One presentational
  fix: the "(ii)-row" must be encoded as $n-Q-R\le q-1$ (this single linear
  row implies both the full-value rule and $n\le q+\mathbf 1_R$ for 0/1
  points — audit note in proofs/Msverify/K3/Core/Proof.md §7).

## C19. "Final reduction": $k=3\iff$ native no-gap

- **Audited status: Partially proved — the claimed equivalence is only a
  one-way implication as established.** Verified direction: (native no-gap)
  $\Rightarrow$ (IP feasible for every flow) $\Rightarrow$ (final-good routing
  exists) $\Rightarrow$ Conjecture 1 at $k=3$; this uses C18 (LP always
  feasible), the decomposition-extension argument (any $f_I\le n$ with the
  right divergence extends $\{Q,R\}$ to a decomposition of $n$ — written out
  in proofs/Msverify/K3/Core/Proof.md), units-of-$n$(3), C8 (amended), C9. **GAP (Part IV):** the
  converse "Conjecture 1 at $k=3$ $\Rightarrow$ the T3 IP is feasible for
  every flow" was never proved: a final-good routing need not satisfy the
  lower-window row (L) with any admissible $n$. Consequently the
  "reformulation-invariance" claims (HANDOFF §§17–18) are also only one-way.
  The correct statement: native no-gap is a SUFFICIENT condition for $k=3$,
  one possible route. See audits/global/GAPS.md #G6.

## C20. Acyclicity shield

- **Audited status: Proved on paper** (all-terminals-outside form ONLY:
  $S\ni s$, $\delta^+(S)=\{a\}$, $t_1,t_2,t_3\notin S$ $\Rightarrow$
  $x\equiv0$ and $n_{\mathrm{lo}}\equiv0$ on $\delta^-(S)$, and
  $x_a=d_1+d_2+d_3$). The audit found the argument is even simpler than the
  manuscript's cycle composition: a commodity path through an entering arc
  would have to traverse the single exit arc $a$ twice. Both versions valid.
  **Warning stands (round 3 / Part XVIII):** any variant with a terminal
  inside $S$ is FALSE (see C25).

## C21. Light-mass inequality

- **Audited status: Obsolete** (superseded by units-of-$n$; Appendix C's EDF
  framework it fed is vacated). Correctness for $m\ge2$ verified
  algebraically; for $m=1$ the stated inequality can fail
  ($x_3+\ell\le c$ needs $m\ge2$) — recorded so no future session revives it
  unaudited.

## C22. Units-of-$n$ theorem

- **Statement (audited form).** $n$ integral, $n\ge n_{\mathrm{lo}}\ge0$,
  $\operatorname{div}(n)=b$; $Q,R$ ANY paths to $t_1,t_2$ with
  $\mathbf 1_Q+\mathbf 1_R\le n$. Then: (1) at every tight successor-closed
  $S$ with $s\notin S$ ($\sum_{\delta^-(S)}n_{\mathrm{lo}}=R(S)$),
  $n=n_{\mathrm{lo}}$ arcwise on $\delta^-(S)$; (2) the class-A family holds;
  (3) $\{Q,R\}$ always extends to a path decomposition of $n$
  (audit addition: $n-\mathbf 1_Q-\mathbf 1_R\ge0$ has divergence
  $(q{-}1)$ $s\to t_1$ units and decomposes on a DAG), and along any such
  decomposition: $n_a\le q+\mathbf 1_R(a)$ arcwise, and
  $n_a-\mathbf 1_R(a)=q\Rightarrow a\in Q$.
- **Audited status: Proved on paper.** The audit strengthens the manuscript:
  because ANY $(Q,R)$ with $\mathbf 1_Q+\mathbf 1_R\le n$ extends to a
  decomposition, conclusions (3) hold unconditionally under (i) — which
  REPAIRS the lower-side theorem's missing hypothesis (see C8, G2): the
  hypotheses of the lower-side theorem reduce to (L) + (i).
- **Lean-suitable:** (1) is the Layer-4/5 target (equality-from-sum); (3)'s
  pigeonhole is Layer-5 material.

## C23. Squeeze lemmas (patch (a))

- Squeeze 1 (tight-entry co-location safe when $c\ge2\rho_2$):
  **Proved on paper** (audited; scope: tight-set entering arcs only).
- Squeezes 2–3: **Obsolete** (strictly subsumed by C24).

## C24. Subtraction theorem

- **Statement (audited form).** At an arc $a$ with $n_{\mathrm{lo}}(a)\ge k$
  (equivalently $x'_a+\ell_a>kc$): the co-location dangers are arithmetically
  impossible — (i) $\{Q,R\}$ with $x_a<d_2$ and $k\ge2$; (ii) $\{Q,\pi\}$
  with $x_a<d_3$ and $k\ge1$; (iii) $\{R,\pi\}$ with $x_a<d_2+d_3-d_1$ and
  $k\ge1$; (iv) triples with $x_a<d_2+d_3$ and $k\ge2$ ($m\ge2$) resp.
  $k\ge3$ ($m=1$, absorbed).
- **Audited status: Proved on paper.** All four cancellations re-derived
  (both $\ell>0$ and $\ell=0$ branches); the audit fixed the slot-count
  bookkeeping per case and regime (the manuscript's "$k\ge3$" for triples is
  needed only for $m=1$; $k\ge2$ suffices for $m\ge2$; case (ii) needs only
  $k\ge1$). Scope caveat recorded: this covers co-location at arcs carrying
  the stated $n_{\mathrm{lo}}$ slot counts (in particular tight-set entries
  where $n=n_{\mathrm{lo}}$ forces them); discretionary co-location on other
  arcs is NOT covered (that is exactly open items F4/F5).

## C25. Forced-full corollary — **False**

- Counterexample verified (round 3, re-checked): $s\to u\to t_2$ with
  $S=\{s,t_2\}$: the $t_2$-unit exits $S$ at $(s,u)$ and re-enters at
  $(u,t_2)$; no directed cycle arises because the re-entry uses forward arcs
  into a non-convex vertex set. The conclusion "$x_a\ge d_2$ at forced-full
  arcs" is **Open** (= F4). Every assembly step citing it (T1 closure at
  forced-full arcs, both $m$ regimes) is invalidated downstream.

## C26. FINAL-CAP

- **Statement (precise).** (m$\ge$2, undiscounted): the system
  $\{n\in\mathbb Z^A:\ n\ge n^0_{\mathrm{lo}},\ n_a\le1$ on thin arcs
  ($x_a<d_3$), $\operatorname{div}(n)=b\}$ is feasible. ($m=1$, absorbed):
  likewise with $\tilde n_{\mathrm{lo}},\tilde b$.
- **Manuscript status:** $m=1$ chains checkable-grade; $m\ge2$ sketch (F1).
- **Audited status:**
  - $m=1$, both cases ($s\in S$, $s\notin S$): **Proved on paper** — the
    audit re-derived both contradiction chains line-by-line and they are
    correct (proofs/Msverify/K3/Core/Proof.md §9 has the atomic rewrite with the full
    terminal-membership case table).
  - $m\ge2$: **the audit constructs a complete proof** (previously open as
    F1), with explicit terminal-placement case tables for $s\in S$ and
    $s\notin S$; the key pointwise inequality
    $n^0_{\mathrm{lo}}(a)<(x_a-\rho_1p_1(a))/c$ on the support plus
    per-commodity conservation close every case with margin
    ($k+1<k/m$ resp. $k+1<(k+2)/m$ — impossible for $m\ge2$, $k\ge0$).
    Per process rule 2 this NEW derivation is labelled
    **Proved on paper (audit derivation; pending external review)** and was
    falsify-first tested: `audits/2026-07-23/verification/fc_check.py`, 1110 flows including the
    killing-regime corpora (astress-s511/512), the S*-infeasible corpus
    (sstar-s211/212/213), and c4d-s1-33, exhaustive exact-arithmetic cut
    enumeration, positive control fired 8464 times, ZERO violations —
    **Computational evidence; not a proof** (the proof is the derivation).
- **Downstream if false:** the m-regime constructions of thin-capped $n$;
  T2/T3-vacuity steps. NOTE: FINAL-CAP alone does NOT close $k=3$ (F2–F5
  remain), and the audit did not change that.

## C27. $\pi$-escape lemma ($m\ge2$) — **False as argued / Open (F2)**

- Break re-verified: the count $k\ge(d_1+d_2+d_3)/e_3$ requires all three
  terminals outside $U^*$; in the operative placement
  ($t_1,t_2\in U^*$, $t_3\notin U^*$) conservation yields only
  $k\ge2$. The free-exit estimate does not follow. The correct per-placement
  crossing demands are tabulated in research/K3/JointSelection.md.

## C28. T4 discretionary avoidance — **Open (F5)** (no written statement exists; the audit supplies the precise required statement in research/K3/JointSelection.md).

**2026-07-24 supersession:** the exact joint-reselection closure statement
is now fixed as open K45 in
`proofs/Msverify/K3/Core/OpenFaces.md`; no proof or exact counterexample
is known. The historical heading is retained verbatim.

## C29. Excursion/backward-mass bound — **Open (F3)** (asserted only).

**2026-07-24 supersession:** this heading is retained verbatim for
traceability. The asserted display is preserved, but its carrier, cut
selection, `bwd`, quantifiers, and conclusion were never defined; K46 is
therefore classified **obsolete/unformulated**, not as a live theorem
node.

## C30. Patch (b) three-path thin-cap flow — **Proof sketch**; its min-cut
  count is C17 (proved) but capacity-vs-usable-exit and the coverage coupling
  (extension to $n\ge n_{\mathrm{lo}}$) are exactly the open joint-selection
  content (Part X). Recorded as a candidate route to Deliverable G's theorem.

---

## proofs/Msverify/EstablishedBounds/Proof.md items (support layer)

| id | result | audited status | notes |
|---|---|---|---|
| T-MS4 | Morell–Skutella Thm 4 (divisible chains, convex combination, $\pm e_{\max}$) | **Accepted external axiom** | statement verified verbatim from the published PDF (per project records); the ONLY external mathematical dependency of the whole edifice |
| T-L1 | floor-chain properties (Lemma 1) | **Proved on paper** | reverse induction audited |
| T-L2 | residual-riding bound $|y-x|\le e_1+\sum\rho_i$ (Lemma 2, general chains) | **Proved on paper** | both arcwise identities and the $[-\rho_i,\rho_i]$ box audited; depends on T-MS4 |
| T-A | Conjecture 1, $k=2$ | **Proved on paper** | $e_1+\rho_1=d_1$ |
| T-B | chain-tail demands, any $k$ | **Proved on paper** | includes the open-regime reduction used by the $k=3$ program |
| T-C | additive bound $d_{\max}+\sum_{i\ge3}d_{(i)}$ | **Proved on paper** | |
| T-D′ | $k=3$ within $d_{\min}/3$ | **Proved on paper** | real-divisibility chain base; calculus of $\min(R(q_0),R(q_0{+}1))$ audited incl. the crossing value $d_3/(q_0{+}2)$ |
| T-E | splice-closure equivalence | **Proved on paper** | both directions audited incl. the reverse-induction splice; note: extra sourceless vertices in the constructed DAG carry no flow (harmless) — recorded in proofs/Msverify/K3/Core/Proof.md |
| T-F | dichotomy lemma ($k=3$ tree) | **Proved on paper** (necessity + width claims; audited via the deviation identity, $h$-integrality, and grid-offset pigeonhole) | on the superseded architecture; not on the surviving critical path |
| T-PE | antichain bound (Prop E) | **Proved on paper** | |
| T-PF | overlap bound (Prop F) | **Proved on paper** | |

## Refuted ledger (verified refutations — never retry)

L-C4; A1$<$1; T2 hard steering; T3 margin box; S*; ($\alpha'$-a); SL-2R;
SL-2R″; forced-full corollary (C25); $\pi$-escape count as written (C27);
single-commodity local search; TDI/pure-matrix no-gap routes (above-native
gap witnesses `experiments/legacy/results/t3gap-s972.jsonl`). All carry exact certificates or
explicit counterexamples in the repository; statuses re-confirmed as
**False** without re-litigating the certificates (spot-audited: C25, C27).

---

## Session-6 supplement — Q1 ordered-model closure

These entries supersede the older “Coverage Open”, “PC1(d) open”, and
“Lemma OM partially proved” statuses in the session-3–5 supplements.

- **C31 (S2X-q1 placement-complete Coverage).**  Precise statement:
  every violating D16.1 ordered configuration at \(m=q=1\), for both
  source placements and all terminal placements, has an enhanced-run
  certificate with negative Farkas RHS.  **Status: Proved on paper
  (internally audited; pending external specialist review).**
  Dependencies: corrected REL, PRE, grouped conservation, ordered
  branch/box rows, and target range facts.  Proof: `proofs/Msverify/K3/Q1/S2X.md`.
- **C32 (REL-PC1D and PC1D Coverage).**  A residual PC1 witness maps
  to the separate designated-exit model; its ordinary/terminal-thread
  two-state recurrence covers every finite word and terminal
  placement.  **Status: Proved on paper (internally audited; pending
  external specialist review).**  Dependencies: CAP-M1, PRE,
  Z-REGION, the three previously closed PC1 witness classes, and the
  entry range/branch facts.  Proof: `proofs/Msverify/K3/Q1/PC1D.md`.
- **C33 (Lemma OM / Q1).**  C31 and C32 close all Q1 branches.
  **Status: Proved on paper (internally audited; pending external
  specialist review).**  Audit: `proofs/Msverify/K3/Q1/reviews/InternalAudit.md`.

No C31–C33 statement depends on Q2.  Conversely, the
\(m=1,q=1\) joint-selection assembly still depends on open Q2/PC2, so
none of JS, \(k=3\), or Conjecture 1 is promoted.
