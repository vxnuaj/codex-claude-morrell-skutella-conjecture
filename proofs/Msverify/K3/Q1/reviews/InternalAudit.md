# Adversarial review — Q1 closure candidates

Paper audit: 2026-07-23

Lean correspondence audit: 2026-07-25
Reviewed artifacts:

- `../CoverageAppendix.md`
- `../S2X.md`
- `../PC1D.md`
- `../verification/coverage_blocks.py`
- `../verification/ordered_twoledger.py`
- `../verification/pc1d_ordered.py`
- `../verification/pc1d_coverage.py`
- `../verification/pc1d_states.py`

Review rule: finite enumeration is not used to validate an
all-length implication.  The proof and the exact gates were reviewed
as separate channels.

## Verdict

No substantive error was found in either all-length proof after the
checks below.  One expository defect was found and fixed during
review: the list of distinct strict differences in `../PC1D.md`
omitted \(1-\alpha\); the transition itself used the correct strict
inequality.

Subject to the already reviewed PRE/REL substrate and the three
previously closed PC1 witness classes, the review supports:

- S2X-q1: **proved on paper (internally audited; pending external
  specialist review) and exactly Lean-verified**;
- REL-PC1D and the residual PC1 crossing case: **proved on paper
  (internally audited; pending external specialist review) and exactly
  Lean-verified**;
- Lemma OM / queue item Q1: **proved on paper (internally audited;
  pending external specialist review) and exactly Lean-verified**.

This does not prove \(m=1,q=1\), \(k=3\), or Conjecture 1.  Q2
(the multi-relief covering induction) remains open and is still a
necessary dependency.

## A. Exact-statement audit

### S2X

The theorem actually proved is the D16.1 ordered-model statement for
both values of \(\sigma=\mathbf1[s\in S]\), all eight terminal
placements, all finite words, and
\[
 T-U\ge1-3\sigma+I.
\]
This is exactly the count supplied by the corrected Theorem REL in
MANUSCRIPT §16.  No converse from the grouped model to D16.1 is used.

Target-3 branch B and targets at least four are excluded by the
previously proved pointwise range facts, not silently removed from the
alphabet.  Target-zero slots remain in every prefix and conservation
row.

### PC1D

The new theorem is not falsely stated as a D16.1 corollary.  It has a
separate model:

- source outside (the only previously open PC1 witness class);
- ordinary thin \((u=1,x<c)\);
- ordinary mid \((u=2,x<d_2)\);
- exactly one designated exit
  \((u=1,x<d_2,X^3=0)\);
- all terminal placements;
- count \(T-U\ge1+I\).

This exactly records the cap difference between CAP-M1 and the
one-arc-capped system.  A witness not having \(a^\ast\) as an exit
would also violate CAP-M1 and is therefore impossible.  The
\(X^3=0\) row follows from
\(\operatorname{head}(a^\ast)\in U_3\) and Z-REGION.

## B. Full-model to two-ledger direction

The direction needed by both proofs is
\[
\text{full ordered configuration}\Longrightarrow
\text{grouped two-ledger configuration}.
\]
It was checked row by row:

1. \(m_{12}=X^1+X^2\le d_1+d_2\), \(m_3=X^3\le c\).
2. Branch A retains
   \(m_{12}+m_3>tc+\rho_1\).
3. Branch B implies
   \[
   {c\over d_2}m_{12}+m_3
   \ge {c\over d_1}X^1+{c\over d_2}X^2+X^3>tc.
   \]
4. Group prefix and conservation rows are sums of the
   per-commodity rows.
5. Exit total-mass rows are retained; in PC1D the designated
   \(m_3\le0\) box is also retained.

Thus infeasibility of the relaxation is sufficient.  Neither proof
silently assumes the converse.

## C. S2X multiplier audit

The enhanced run frame was recomputed independently.

- A \(c\)-weighted branch-B row leaves group-12 slack
  \(c-c^2/d_2=c\rho_2/d_2\).
- Raising its weight to \(d_2\) consumes exactly that slack.
- A local target-2 upgrade needs a \(\rho_2 B_3\) row and gains
  \(c\rho_2\) in negative RHS.
- A run thread gives \(+\rho_2\) in group 3 on exactly the upgraded
  entries.  A B entry contributes one unit relative to the local-B2
  baseline; an A3 contributes \(1-\beta\); the interface costs one.
  This gives
  \[
  \beta\bigl(F+(1-\beta)N_3-1\bigr)^+.
  \]
- Thin and S2X-mid exits cost \(1\) and \(2+\beta\).

The four boundary RHSs were recomputed from the actual placement
rows:

\[
\begin{array}{c|c}
\text{prefix}&C(1-\sigma)\\
\text{internal}&C\\
\text{suffix}&h\\
\text{global}&h-\sigma C.
\end{array}
\]

For a run block at position zero with \(\sigma=1\), the in-prefix RHS
is zero.  The added \(\rho_2B_3\) row has nonnegative column and RHS
\(c\rho_2\), so it validly restores the uniform score rather than
assuming a nonexistent interface charge.

## D. S2X all-length induction audit

The target-partition table was checked exhaustively on paper for
totals \(1,2,3,4\).  In particular every target-four partition has
score strictly above \(C\), so a no-certificate run has target at
most three.

For the four-level potential, the only cases with raw gap cost below
the previous potential are
\[
(v,U)=(2,1),(3,1),(3,2).
\]
For \(U=2\), the two placements of the cost are both retained:
two thin exits, adjusted cost \(2\), and one mid exit, adjusted cost
\(2+\beta\).  Recalculation gives exactly the bounds printed in
`../S2X.md`; every subcase either reaches the required next potential
or is strictly above \(C\).

The two boundary identities were checked separately:

- initialization:
  \(L_0=\sigma C\), \(V_0=3\sigma\), hence
  \(\Phi(L_0)=V_0\);
- termination:
  no suffix/global certificate gives \(L_{\rm end}\le h\), while
  \(\Phi(h)=I\) for each of the \(0,1,2,3\)-terminal cases.

The violation gives
\(V_{\rm end}=3\sigma+T-U\ge1+I\), contradicting
\(V_{\rm end}\le I\).  Leading exits, trailing exits, zero-only runs,
and the no-positive-run word are explicitly covered.

## E. PC1D terminal-thread multiplier audit

The ordinary PC1D exit costs are
\[
1\quad\text{(thin)},\qquad 1+\beta\quad\text{(mid or designated)}.
\]
The terminal thread is a genuine Farkas assignment:

- extra multiplier \(\rho_2\) on group-3 conservation;
- an extra \(\rho_2P_o^3\) when the thread begins after an exit;
- the same B/A3 upgrades as a local block;
- \(\rho_2B_3\) at every later exit.

At an ordinary exit the new box costs \(c\rho_2\); at the designated
exit its RHS is zero.  The terminal conservation RHS costs
\(c\rho_2\iota_3\).  This independently gives the open score
\[
r_R=b_R+\beta w_R,
\]
open-gap cost \(G=g+\beta n_{\rm nonstar}\), and terminal cost
\(h+\beta\iota_3\).  Exact column reconstruction agrees with these
formulas.

## F. PC1D induction audit

The proof uses two explicit max-plus states, not an unproved
optimal-dual assertion:
\[
L'=\max(q,L-g+q),\qquad
R'=\max(r,L-g+r,R-G+r).
\]
Each term corresponds to a written multiplier assignment.

The pre-star and post-star invariants were rederived.  Every gap with
raw cost below the current raw level is one of five rows:
thin, mid, two-thin, star, or star-plus-thin.  A gap containing both
the star and a mid exit has raw cost at least three and falls in the
reset case.  The only raw transition pairs are again
\((2,1),(3,1),(3,2)\).

The disjunctions
\[
\begin{aligned}
\text{pre-star: }&
L\ge3+\mu\ \lor\ R\ge3+\mu+\beta,\\
\text{post-star: }&
L\ge3+\mu-\beta\ \lor\ R\ge3+\mu+\beta
\end{aligned}
\]
were checked in both directions of every transition.  They are
needed exactly for a two-exit gap followed by a target-one run; no
branch of the disjunction was dropped.  The inequalities use only
\[
\beta\le\mu\le2\beta,\qquad \mu\le\alpha<1.
\]
The table implies raw balance at a run endpoint is at most three.

The terminal analysis enumerates \(I=0,1,2,3\), and for a nonempty
tail enumerates every possible unit total compatible with the
run-end bound.  A trailing designated exit correctly uses the
stronger pre-star \(L\)-bound, since the star has not yet occurred.
The \(I=2\), no-tail case is the only one needing the open state;
all three placements have terminal-thread cost strictly below
\(3+\beta\).

## G. Independent falsification record

These checks are evidence and regressions, not steps in the proofs.

- S2X hardest placement, exact columns through length 6:
  179,729 violating words at five parameter points; zero uncovered,
  zero RHS/column failures.
- S2X all placements, exact columns through length 5:
  1,893,888 cases; zero failures.
- S2X all placements, formula through length 6:
  15,774,060 cases; zero uncovered.
- PC1D weak grouped model through length 4:
  28,760 cases; zero feasible.
- PC1D exact certificates through length 5:
  455,350 cases; zero uncovered/RHS/column failures.
- PC1D formula through length 6:
  5,100,250 cases; zero uncovered/RHS/column failures.
- The state recurrence was recomputed independently in
  `pc1d_states.py`: 2,594,685 word/parameter cases through length 6
  on the recorded parameter grid; zero invariant failures.
- The engineered former obstruction
  `E3A X2 E1B X2 E3A X2 E1B E1B X2 E3A` is certified exactly by the
  enhanced S2X frame.
- The minimal PC1D frame gap `E3A X* E1B` with
  \(t_1,t_2\) inside and \(t_3\) outside is not covered by the
  ordinary state, but is certified by
  \(EA+B_{12}+C_3+B_3(X^\ast)\).  This is a positive control for the
  terminal thread.

The prescribed legacy regressions (`verify_appendix.py`,
`test_controls.py`, `test_k2_theorem.py 3 40`,
`test_k3_bound.py 2 40`) all pass under UV.

## Scope after review

Q1 no longer contains an open mathematical statement at paper level.
The dependency chain is now
\[
\text{m=1,q=1 assembly}\ \Longleftarrow\
\boxed{\text{Q1 proved on paper}}\ \land\
\boxed{\text{Q2 still open}}.
\]
No status above is upgraded to externally reviewed. The separate Lean
gate is now closed by the exact graph-level formalization described in
[`../Formalization.md`](../Formalization.md).

## H. Lean correspondence re-audit (2026-07-25)

The formal re-audit followed the proof in both directions: first from
each graph witness to its ordered mass model, then from ordered-model
infeasibility back through Hoffman sufficiency to an integral carrier.
The following were checked as independent obligations rather than
treated as notation:

1. retained raw target minus exit capacity equals the literal strict
   Hoffman cut expression;
2. every omitted zero-target incoming arc has zero raw contribution and
   nonnegative omitted mass;
3. compression expands to the retained word and never creates an
   uncharged noninitial entry run;
4. S2X prefix, internal, global, and suffix inequalities use the correct
   source and terminal indicators;
5. PC1's designated letter is the original graph arc, occurs at most
   once by `Nodup`, and carries zero group-3 mass by unreachability;
6. the PC1 group-3 terminal thread begins at `openFirst`, not at the
   beginning of the preceding ordinary segment;
7. the CAP-M1 comparison forces the designated arc to leave every
   hypothetically failed PC1 cut;
8. lower/upper compatibility and optional infinite capacities are
   discharged before Gale--Hoffman is invoked; and
9. the public conjunction has exactly the S2X-q1 and PC1(d) carrier
   conclusions and no Q2 or \(k=3\) conclusion.

All nine obligations are theorem-checked for arbitrary finite lists and
finite DAG instances. No gap was discovered. The finite Python
campaigns remain computational evidence and were not used to close any
implication.
