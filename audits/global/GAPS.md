# Deliverable C — Referee-style gap report (k=3 program, audit 2026-07-23)

**Session-6 supersession notice.**  This report records gaps in the
pre-session-6 proof architecture.  For the \(m=1,q=1\) queue,
`proofs/Msverify/K3/Q1/S2X.md` and `proofs/Msverify/K3/Q1/PC1D.md` close the all-length coverage and
residual PC1(d) obligations at paper level; the fresh audit is
`proofs/Msverify/K3/Q1/reviews/InternalAudit.md`.  Q2/PC2 remains open and is now the only
unresolved dependency of that restricted assembly.  The broader gaps
listed here remain relevant outside that restricted Q1 scope unless
explicitly marked otherwise.

Each entry: exact location; exact missing implication; why current
assumptions do not imply it; smallest known counterexample (if any);
downstream consequences; local vs conceptual. "REPAIRED" means the audit
supplies a complete proof in proofs/Msverify/K3/Core/Proof.md (as a separate lemma, per
Part III); the gap is still recorded because the pre-audit text was
incomplete.

---

**#G1 — L1/L1′ Hoffman verification skips $s\in S$.** REPAIRED.
- *Location:* archive/failed-proof-attempts/PROOF-K3.md "L1 (m≥2) — PROVED", "L1′ — PROVED".
- *Missing implication:* the Hoffman condition at successor-closed $S$ with
  $s\in S$ (e.g. $S=V$): the text's crossing identities are derived only
  for $s\notin S$.
- *Why not implied:* for $s\in S$ the identity
  $\sum_{\delta^-(S)}p_i=\mathbf 1[t_i\in S]$ is false as written
  (net-in is $\mathbf 1[t_i\in S]-1$).
- *Counterexample to the argument (not the claim):* $S=V$:
  $R(S)$-form misstates $-b(S)$.
- *Repair:* proofs/Msverify/K3/Core/Proof.md Lemma U (unreachability): all quantities vanish
  on $\delta^-(S)$ and $b(S)=0$. Local.

**#G2 — Lower-side theorem lacks a hypothesis.** REPAIRED.
- *Location:* archive/failed-proof-attempts/PROOF-K3.md "Lower-side theorem (re-proved directly...)",
  case "$a\in Q$".
- *Missing implication:* $n_a\le q+\mathbf 1_R(a)$ from "arc value of a
  flow is at most its value" — that argument yields only $n_a\le q+1$.
- *Why not implied:* with $q=1$, $a\in Q\setminus R$, $n_a=2$, the target
  inequality $c\,n_a\le 2e_1+\rho_1-c$ reads $2c\le c+\rho_1$, false
  ($\rho_1<c$). Hypotheses (i)+(ii) as stated do not exclude
  $n_a=q{+}1$ on $Q\setminus R$.
- *Repair:* Theorem UN(3) (units-of-$n$) shows $\mathbf 1_Q+\mathbf 1_R\le
  n$ ALONE implies $n_a\le q+\mathbf 1_R(a)$ and the full-value rule (the
  audit strengthened UN(3) to arbitrary dominated pairs via the automatic
  decomposition extension). proofs/Msverify/K3/Core/Proof.md Theorem LS. Local.

**#G3 — Thin-cap lemma, $m=1$ absorbed, $s\notin S$ witnesses.** OPEN.
- *Location:* archive/failed-proof-attempts/PROOF-K3.md "Corrected thin-cap lemma", clause "in the
  $m=1$ absorbed system ... at most one unit".
- *Missing implication:* $\kappa_{\min}(a)\le1$ for thin $a$ when the
  infeasibility witness has $s\notin S$.
- *Why not implied:* $(\dagger)$ gives only
  $\kappa_{\min}c<c+\rho_2(p_2(a)+\mathbf 1[t_2\in S])\le c+2\rho_2$; for
  $\rho_2>c/2$ this permits $\kappa_{\min}=2$. This is the project's known
  killing regime ($m=1$, $\rho_2=e_3-1$), where prior counting lemmas
  died — heightened suspicion warranted.
- *Counterexample:* none known (no witness cut of this shape has been
  produced); the claim may be true with a new argument.
- *Downstream:* the clause "no thin arc is ever forced to carry a
  $\{P_1,P_2\}$ pairing" for $m=1$. Impact reduced by FC ($m=1$): the
  global thin-capped system is feasible, which supersedes the per-arc cap
  for the assembly. Local-looking, but in the hard regime.

**#G4 — $(\dagger)$ strictness.** REPAIRED (restated).
- *Location:* archive/failed-proof-attempts/PROOF-K3.md "Master inequality".
- *Missing implication:* strict inequality when
  $\sum_{\delta^-(S)}n_{\mathrm{lo}}=0$.
- *Repair:* weak form stated for that case (proofs/Msverify/K3/Core/Proof.md Lemma M);
  all downstream uses audited to survive. Cosmetic/local.

**#G5 — Z-lemma single-crossing, $s\notin S$ witnesses.** OPEN.
- *Location:* archive/failed-proof-attempts/PROOF-K3.md "Z-lemma — reduced to $P_3$-selection;
  single-crossing case PROVED".
- *Missing implication:* the contradiction for violating sets with
  $s\notin S$ (where $b(S)\le0$ but entering lower bounds can be large).
- *Why not implied:* the proof's mass argument ("demand outside forces
  $\ge d_3$ across the single exit") presupposes $s\in S$ and a terminal
  outside.
- *Downstream:* only the $Z$-vacuity narrative; nothing in the audited
  chain cites it. Local; low priority.

**#G6 — "$k=3\iff$ native no-gap" is only proved one way.** OPEN
(converse); the forward claim is withdrawn as an equivalence.
- *Location:* archive/failed-proof-attempts/PROOF-K3.md "Final reduction"; HANDOFF §§16–18
  ("reformulation-invariance", "equivalences established in all
  directions").
- *Missing implication:* Conjecture 1 at $k=3$ $\Rightarrow$ T3 IP
  feasible for every flow. A final-good routing need not satisfy the
  lower-window row (L) with any admissible $n$; no construction bridging
  this is given anywhere.
- *Consequence:* native no-gap is a SUFFICIENT route, not "the" remaining
  statement; a disproof of no-gap would NOT disprove $k=3$. The
  "reformulation-invariant kernel" claims lose their foundation.
  Conceptual (it changes what the open problem is).

**#G7 — Per-cut triple-capacity theorem: incomplete enumeration.** OPEN
(as a universally quantified theorem).
- *Location:* archive/failed-proof-attempts/PROOF-K3.md "Per-cut triple-capacity theorem — PROVED".
- *Missing implication:* the case $q\ge3$ with two fat $O'$ exits (the
  text's own last bullet covers only $q\le2$), and a complete
  exit-multiset enumeration generally.
- *Downstream:* the statement is used only as necessary-condition
  support; the open joint-selection theorem does not cite it. Local to
  its own claim.

**#G8 — Blocking-cut structure theorem: underived bound.** OPEN.
- *Location:* archive/failed-proof-attempts/PROOF-K3.md "Blocking-cut structure theorem — PROVED".
- *Missing implication:* $\mathrm{bwd}>k(1-\rho_2/c)+e_3/c$ and the
  precise definitions of $\mathrm{bwd}$, "used by $Q$ or $R$",
  "reachability cut". Downgraded to Proof sketch. Related to F3.

**#G9 — $\pi$-escape count (F2).** FALSE AS ARGUED; open.
- *Location:* archive/failed-proof-attempts/PROOF-K3.md closing appendix "$m\ge2$: the $\pi$-escape
  lemma"; round-3 confirmed.
- *Missing implication:* $k\ge(d_1+d_2+d_3)/e_3$ requires
  $t_1,t_2,t_3\notin U^*$; in the operative placement
  ($t_1,t_2\in U^*$) only $d_3$ need cross: $k\ge2$.
- *Downstream:* the whole $m\ge2$ assembly. Conceptual (the correct
  per-placement counting is unknown).

**#G10 — Forced-full corollary (F4).** FALSE AS ARGUED; conclusion open.
- *Location:* archive/failed-proof-attempts/PROOF-K3.md "Corollary (forced-full arcs)".
- *Missing implication:* "exit and re-entry creates a directed cycle" —
  false for non-convex vertex sets in a DAG. Counterexample:
  $s\to u\to t_2$, $S=\{s,t_2\}$.
- *Downstream:* T1 closure at forced-full arcs, BOTH regimes (the $m=1$
  "COMPLETE" assembly claim collapses here). Conceptual until a
  replacement structural property is found; note the audit's Lemma ASH
  gives the conclusion when all terminals are outside $S$.

**#G11 — T4 discretionary avoidance (F5).** OPEN (never written).
- *Location:* referenced in archive/failed-proof-attempts/PROOF-K3.md assembly chains as "T4 via ...
  discretionary avoidance".
- *Missing implication:* the entire selection statement (see
  research/K3/JointSelection.md for the required form). Conceptual.

**#G12 — Excursion/backward-mass bound (F3).** OPEN (asserted only).
- *Location:* archive/failed-proof-attempts/PROOF-K3.md closing appendix ("bounded by the outside
  lower-bound mass, which the FINAL-CAP bound caps below $k/m$").
- *Missing implication:* any derivation; the quantities are undefined at
  proof level. Conceptual; feeds every known route to F2.

**#G13 — FINAL-CAP $m\ge2$ (F1).** CLOSED BY AUDIT (pending external
review).
- *Location:* archive/failed-proof-attempts/PROOF-K3.md "(FINAL-CAP) — DERIVED", case $m\ge2$
  ("every margin scales by $m$" — not a derivation; round-3 downgraded
  to sketch).
- *Repair:* proofs/Msverify/K3/Core/Proof.md §9 Theorem FC: complete case-table proof for
  $s\in S$/$s\notin S$ with symbolic terminal placements; key pointwise
  inequality AL.6 (Lean-verified at the scalar level:
  `Safety.ceil_lt_key`); closing arithmetic Lean-verified
  (`Safety.fc_arith_sin/sout`). Falsify-first: 1,110 flows, exhaustive
  exact cut enumeration, zero violations (`audits/2026-07-23/verification/fc_check.py`).
  Process rule 2: external review required before the label
  "Proved on paper" is upgraded to unconditional.

**#G14 — Chain lemma application clause.** OPEN (sketch); core proved.
- *Location:* archive/failed-proof-attempts/PROOF-K3.md "Chain lemma", final sentences.
- *Missing implication:* that the chain-riding path can be chosen
  compatibly with all other selection constraints. Local to its claim;
  unused downstream.

**#G15 — Light-mass inequality at $m=1$.** OBSOLETE (superseded); the
stated inequality needs $x_3+\ell\le c$, which can fail at $m=1$.
Recorded to prevent unaudited revival.

**#G16 — Patch (b) coverage coupling.** OPEN — this is a fragment of the
central joint-selection theorem (Deliverable G), listed there.

---

## Summary counts

REPAIRED by audit: G1, G2, G4 (+ G13 closed pending review).
OPEN after audit: G3, G5, G6 (converse), G7, G8, G9 (F2), G10 (F4),
G11 (F5), G12 (F3), G14, G16 — of which the k=3-critical set is
**{G9/F2, G10/F4, G11/F5, G12/F3, G16}**, all faces of the single
joint-selection theorem in research/K3/JointSelection.md.
FALSE claims removed from the record: forced-full corollary, π-escape
count, the "equivalence" phrasing of the final reduction.

---

## Session update (2026-07-23, post-audit): outcomes affecting the gap list

- **G13 (FINAL-CAP m≥2): review gate passed.** Two independent
  adversarial reviews (fresh context; one with an independent 1.3M-cut
  exact falsifier) returned SOUND; the k=0 delegation is discharged by
  Theorem L1 + Lemma U. Status upgraded to Proved on paper (audited +
  two internal reviews); external-channel review optional
  before publication claims.
- **NEW — refutation NEG-V1 (T1-strong dead at q=1, m≥2).** The
  simultaneous system {n ≥ n⁰lo, thin ≤ 1, mid ≤ q, div b} is
  infeasible on explicit zigzag instances for (5,5,2), (7,7,3),
  (11,11,4), (13,13,5) — exact certificates
  (experiments/legacy/results/t1zig-cert.jsonl; audits/2026-07-23/verification/t1zig.py). The obstruction is
  DISTRIBUTED (no per-arc forcing: 0/588 per-arc failures). Do not
  retry T1-strong for q=1. The Q∩R face's correct open statement is
  the joint V3 (carrier + selection together).
- **NEW theorems closing parts of the T1 face:** V1Q2 (q ≥ 2, m ≥ 2:
  simultaneous caps feasible) and CAP-M1 (m=1: caps 1/thin, q+1/mid
  feasible) — proofs/Msverify/K3/Core/Proof.md §12; both falsify-first tested; pending
  external review.
- **G3 grows in stature:** the ρ2 > c/2, s∉S, t2∈S corner is now known
  to be the SAME obstruction blocking (i) the m=1 thin-cap unit bound,
  (ii) per-arc forced-pairing exclusion at m=1 mids, (iii) the
  fat-capped triple count. For ρ2 ≤ c/2 all three close (Verified
  algebraically). G3 is hereby promoted from "local-looking" to the
  designated hard core of m=1; the smallest open band is
  d2 ∈ (3/2·d3, 2d3).

- **G3 RESOLVED AS FALSE (as a cap bound), session 3 late:** the
  downstream adversary realized forced ñ=2 mid arcs via s∉S witnesses
  in the killing regime ((12,11,6); certs experiments/legacy/results/t1dzig-cert.jsonl).
  The per-arc unit-cap claim is not provable — it is false. The safety
  burden moves entirely to π-coverage/reachability (docs/ROADMAP.md O2.3).
  Also: S2X refuted for m=1 q≥2 (same certificates file); S2X's
  viable scope is q=1 only.
