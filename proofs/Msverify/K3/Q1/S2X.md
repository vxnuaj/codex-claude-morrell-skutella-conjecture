# Q1 — placement-complete S2X ordered-model theorem

Date: 2026-07-23  
Scope: D16.1, the S2X profile, \(m=q=1\), both source placements
and all eight terminal placements.  
Current status: **proved on paper, internally audited, and exactly
Lean-verified; pending external specialist review**. It is incorporated into
[`../Core/Proof.md`](../Core/Proof.md) §17.5.

The proof has two components:

1. the exact enhanced run-frame certificate of
   [`CoverageAppendix.md`](CoverageAppendix.md);
2. grouped conservation, which closes a frame at the terminal side.

The second component is what makes the proof placement-complete.
Computational checks in `verification/ordered_twoledger.py` are
falsification evidence only and are not used in the proof.

## 1. Exact theorem

Put
\[
 \alpha={\rho _1\over c},\qquad
 \beta={\rho _2\over c},\qquad
 0<\beta\le\alpha<1,
 \qquad C=3+\alpha+\beta .
\]
Let \(\sigma=\mathbf1[s\in S]\), let
\(\iota_r=\mathbf1[t_r\in S]\), and put
\[
 I=\iota_1+\iota_2+\iota_3,\qquad
 h=\iota_1(1+\alpha)+\iota_2(1+\beta)+\iota_3.
\tag{1}
\]

**Theorem S2X-OM.** Every word/configuration of D16.1 satisfying the
S2X rows and the violation count
\[
 T-U\ge 1-3\sigma+I
\tag{2}
\]
is infeasible.  Here \(T\) is the sum of positive entry targets and
\(U\) is the sum of exit units (thin \(=1\), mid \(=2\)).

Consequently, by Theorem REL of
[`../Core/Proof.md`](../Core/Proof.md) §16, the S2X cap system is
feasible in the \(m=q=1\) regime.

This theorem is proved for the grouped two-ledger relaxation.  A full
D16.1 configuration maps to that relaxation by
\[
 m_{12}=X^1+X^2,\qquad m_3=X^3.
\]
The box, exit, prefix, and conservation rows may be summed within the
two groups.  For a branch-B entry,
\[
 {c\over d_2}m_{12}+m_3
 \ge {c\over d_1}X^1+{c\over d_2}X^2+X^3>tc
\]
because \(d_1\ge d_2\).  Branch-A entries retain their total-mass
row.  Thus infeasibility of the relaxation implies infeasibility of
D16.1; no converse is asserted.

## 2. Run score

Decompose the word into maximal intervals containing no exit and
discard those having no positive-target entry.  For a remaining run
\(R\), let

- \(T_R\) be its target total;
- \(A_R\) be its number of positive branch-A entries;
- \(B_{2,R}\) be its number of target-2 branch-B entries;
- \(F_R\) be its number of positive branch-B entries;
- \(N_{3,R}\) be its number of target-3 branch-A entries.

Define
\[
 H_R=\bigl(F_R+(1-\beta)N_{3,R}-1\bigr)^+,
\qquad
 q_R=T_R+\alpha A_R+\beta B_{2,R}+\beta H_R.
\tag{3}
\]
Give a thin exit adjusted cost \(1\), and a mid exit adjusted cost
\(2+\beta\).  For any aligned segment \(J\), let
\[
 Q(J)=\sum_{R\subseteq J}q_R-
 \sum_{e\subseteq J}\bigl(u_e+\beta\mathbf1[u_e=2]\bigr).
\tag{4}
\]
The precise frame endpoints below ensure that every included run is
included through its last positive entry.

The local multiplier assignment producing (3) is the assignment in
[`CoverageAppendix.md`](CoverageAppendix.md) §2. In brief: use the
\(c\)-frame; upgrade every
target-2 branch-B entry locally; and, in a profitable run, use a
\(\rho _2\) group-3 prefix block to upgrade every branch-B entry and
every target-3 branch-A entry.  The exact run gain is
\(\beta H_R\).  Every column is nonnegative.  The assignment is
rederived, rather than imported without checking, in §3 below.

## 3. Four exact boundary frames

Write the grouped conservation equalities as
\[
 \mathrm{In}_{12}-\mathrm{Out}_{12}
  =d_1(\iota_1-\sigma)+d_2(\iota_2-\sigma),
\qquad
 \mathrm{In}_{3}-\mathrm{Out}_{3}=c(\iota_3-\sigma).
\tag{5}
\]
Use multiplier \(c\) on both equalities when a frame is closed by
conservation.  Equality multipliers are free; here the chosen
multiplier is positive.

There are four frame types.

| frame | slots included | boundary rows | normalized fixed cost |
|---|---|---|---:|
| prefix | word start through an entry | \(cP_i^{12},cP_i^3\) | \(C(1-\sigma)\) |
| internal | after an exit through an entry | \(cP_o^{12},cP_o^3,cP_i^{12},cP_i^3\) | \(C\) |
| suffix | after an exit through word end | \(cP_o^{12},cP_o^3\) and (5) | \(h\) |
| global | whole word | (5) | \(h-\sigma C\) |

The costs follow directly from the placement-dependent prefix RHSs.
For example, in a suffix frame the out-prefix RHS is
\(\sigma(d_1+d_2+c)\), while the sum of the conservation RHSs is
\[
 c\bigl(h-\sigma C\bigr).
\]
Their sum is \(ch\); multiplying the boundary equations by \(c\)
gives the normalized cost \(h\).  The other three rows of the table
are the same direct calculation.

### Column check

For either group, an internal prefix pair has coefficient \(+c\) on
the included entry columns, \(-c\) on the included exit columns, and
zero elsewhere.  A prefix \(P_i\) has this pattern from the word
start.  For a suffix,
\[
 cP_o+c(\mathrm{In}-\mathrm{Out})
\]
has this pattern after the out-prefix position.  Conservation alone
has it on the whole word.

Against this boundary pattern:

- a branch-A row at weight \(c\) cancels both entry columns;
- a branch-B \(d_2\)-envelope row at weight \(c\) cancels its
  group-3 column and leaves
  \(c-c^2/d_2=c\rho_2/d_2\ge0\) in group 12;
- an exit-cap row at weight \(c\) cancels both exit columns.

A local target-2 branch-B upgrade changes its row weight from \(c\)
to \(d_2\), consumes the group-12 slack, and is repaired in group 3
by a \(\rho_2 B_3\) box row.

For a profitable run block, the paired
\(\rho_2 P_o^3,\rho_2 P_i^3\) rows give \(+\rho_2\) on precisely the
run entries through the last upgraded entry.  There is no exit in
that interval.  A branch-B upgrade consumes this group-3
contribution and its pre-existing group-12 slack.  A target-3
branch-A upgrade is repaired by the group-3 contribution and a
\(\rho_2 B_{12}\) row.  All other columns remain nonnegative.

If the block starts at word position zero, \(P_o^3\) is absent.
For \(\sigma=0\), \(P_i^3\) has RHS \(c\), so the usual interface
cost is unchanged.  For \(\sigma=1\), \(P_i^3\) has RHS zero; one may
add a harmless \(\rho_2 B_3\) row at the last upgraded entry.  It
adds a nonnegative column and restores exactly the uniform interface
cost \(c\rho_2\) used in (3).  Hence the same score is valid in every
placement.

Adding the baseline frame contributions in (3) to the local
target-2 upgrades and profitable-run block contributions above gives,
entry by entry, total credit \(c^2Q(J)\); the exit and interface rows
give exactly \(c^2\operatorname{cost}(J)\).  Therefore a frame \(J\)
of any of the four types has exact weighted RHS
\[
 -c^2\bigl(Q(J)-\operatorname{cost}(J)\bigr).
\tag{6}
\]
Thus \(Q(J)>\operatorname{cost}(J)\) is an exact Farkas certificate.

## 4. Local run bounds

If a one-run internal frame has \(q_R>C\), (6) already certifies
infeasibility.  Assume no such certificate.  Then \(q_R\le C\), and
the exhaustive integer-partition calculation of
[`CoverageAppendix.md`](CoverageAppendix.md) §3 gives
\[
\begin{array}{c|c}
T_R&\text{lower bound on }q_R\\ \hline
1&1\\
2&2+\beta\\
3&3+\mu,\qquad \mu=\min(\alpha,2\beta).
\end{array}
\tag{7}
\]
It also proves \(T_R\le3\).  For completeness, the only nontrivial
excluded total is \(4\); its five partition types have minimum
scores
\[
\begin{array}{c|c}
3+1&4+\alpha+\beta-\beta^2\\
2+2&\min(4+3\beta,4+\alpha+\beta,4+2\alpha)\\
2+1+1&\min(4+3\beta,4+\alpha+\beta)\\
1+1+1+1&
\min_{0\le k\le4}\{4+k\alpha+\beta(3-k)^+\}.
\end{array}
\]
Every displayed candidate is strictly larger than
\(C=3+\alpha+\beta\); totals at least five are larger because
\(C<5\).

## 5. The potential lemma

Define
\[
\Phi(L)=
\begin{cases}
0,&L<1,\\
1,&1\le L<2,\\
2,&2\le L<3+\beta,\\
3,&3+\beta\le L.
\end{cases}
\tag{8}
\]

The following transition is the entire combinatorial argument.

**Potential transition.** Suppose a state at a run endpoint satisfies
\[
 V\le\Phi(L),\qquad L\le C.
\tag{9}
\]
Let the next nonempty run have target \(t\), score \(q\), and let
the intervening exits have \(k_t\) thin and \(k_m\) mid members.
Put
\[
 U=k_t+2k_m,\qquad E=k_t+(2+\beta)k_m,
\]
and update
\[
 V'=V-U+t,\qquad L'=\max\{q,L-E+q\}.
\tag{10}
\]
If \(L'\le C\), then \(V'\le\Phi(L')\).

*Proof.* Let \(v=\Phi(L)\).  By (7), \(q\le L'\le C\) implies
\(t\in\{1,2,3\}\) and \(\Phi(q)\ge t\).  If \(U\ge v\), then
\[
 V'\le v-U+t\le t\le\Phi(q)\le\Phi(L').
\]
If the two runs are distinct, \(U\ge1\).  Therefore \(U<v\) leaves
only the following three cases.

1. \(v=2,U=1\).  The gap is one thin exit and \(E=1\).
   Since \(L\ge2\), targets \(1,2\) force respectively
   \(L'\ge2\) and \(L'\ge3+\beta\), which give potential at least
   \(2,3\).  Target \(3\) forces
   \(L'\ge4+\mu>C\): if \(\mu=\alpha\), the excess is
   \(1-\beta>0\); if \(\mu=2\beta\), it is
   \(1+\beta-\alpha>0\).
2. \(v=3,U=1\).  Here \(L\ge3+\beta\).  Target \(1\) leaves
   \(L'\ge3+\beta\).  Target \(2\) gives
   \(L'\ge4+2\beta>C\), since the excess is
   \(1+\beta-\alpha>0\); target \(3\) is larger still.
3. \(v=3,U=2\).  The gap is either two thin exits, \(E=2\), or one
   mid exit, \(E=2+\beta\).  For target \(1\), the respective lower
   bounds are \(2+\beta\) and \(2\), so the new potential is at
   least \(2\).  For target \(2\), they are \(3+2\beta\) and
   \(3+\beta\), so it is \(3\).  For target \(3\), the mid bound is
   \(4+\mu>C\); the two-thin bound is
   \(4+\beta+\mu>C\), whose excess is
   \(1+\mu-\alpha>0\).

These potential values are exactly at least \(v-U+t\).  This proves
the transition. \(\square\)

There is also a terminal exit transition.  If (9) holds and a final
exit block has costs \(U,E\), then
\[
 V-U\le\Phi(L-E).
\tag{11}
\]
Indeed, \(U\ge v\) is immediate.  The only remaining cases are
\((v,U)=(2,1),(3,1),(3,2)\).  From the lower endpoint defining
\(\Phi\), subtraction of respectively \(1,1,2\) (two thin) or
\(2+\beta\) (one mid) leaves potential at least respectively
\(1,2,1\), which equals \(v-U\).

## 6. Placement-complete contradiction

List the nonempty runs in order.  Let \(L\) track the maximum
adjusted score of:

- a prefix frame, shifted upward by \(C-C(1-\sigma)=\sigma C\);
- every internal frame ending at the current run.

Equivalently, initialize
\[
 L_0=\sigma C,\qquad V_0=3\sigma,
\tag{12}
\]
subtract the leading exit costs, and use recurrence (10) at every
run.  The identity
\[
 \Phi(L_0)=V_0
\tag{13}
\]
holds because \(\Phi(0)=0\) and \(\Phi(C)=3\).

If at any run endpoint \(L>C\), either the shifted prefix term gives
a prefix frame above its cost, or an internal term gives an internal
frame above cost \(C\).  Hence (6) is a certificate.  Assume no such
certificate.  For \(\sigma=0\), the first transition starts from
\((L,V)=(0,0)\), and the \(U\ge v\) part of the potential proof
applies even if there is no leading exit.  For \(\sigma=1\), if
there is no leading exit then the first positive run gives
\(L>C\); otherwise the three-case transition applies.  Induction
therefore gives
\[
 V\le\Phi(L)
\tag{14}
\]
through the last run, and (11) preserves it through trailing exits.

At word end, the terms represented by \(L\) are of two kinds:

- the initial term is
  \(\sigma C+Q(\text{whole word})\);
- every reset term is the score of a suffix beginning after an exit,
  except a reset at position zero, which is again the whole-word
  score.

If the global frame does not certify, then
\[
 Q(\text{whole word})\le h-\sigma C,
\]
so the initial term is at most \(h\).  If no suffix frame certifies,
every other final term is at most \(h\).  Thus
\[
 L_{\rm end}\le h.
\tag{15}
\]

Finally, the placement weight \(h\) was chosen so that
\[
 \Phi(h)=I.
\tag{16}
\]
This is an explicit four-case check:

- \(I=0\): \(h=0<1\);
- \(I=1\): \(1\le h<2\), since \(\alpha,\beta<1\);
- \(I=2\): \(2\le h<3+\beta\); for
  \(\{t_1,t_2\}\), this is \(2+\alpha+\beta<3+\beta\) because
  \(\alpha<1\), and the other pairs are smaller than the same
  threshold;
- \(I=3\): \(h=C\ge3+\beta\).

The raw state at word end is
\[
 V_{\rm end}=3\sigma+T-U.
\]
The violation (2) therefore gives
\[
 V_{\rm end}\ge1+I.
\tag{17}
\]
But (14)–(16) give
\[
 V_{\rm end}\le\Phi(L_{\rm end})\le\Phi(h)=I,
\]
a contradiction.  Hence one of the four exact frames has negative
Farkas RHS, proving Theorem S2X-OM.

The argument also covers a word with no positive run: initialize by
(12), apply the terminal exit transition to all exits, and use the
global-frame bound in (15).

## 7. Falsification record

The independent implementation is
`verification/ordered_twoledger.py`. It rebuilds the placement-complete
prefix and conservation rows, constructs the selected multiplier,
and checks every column and RHS in exact rational arithmetic.

Current recorded gates:

- hardest placement, all words through length six at five parameter
  points: 179,729 violating words; zero enhanced-frame gaps; zero
  formula or column failures;
- all 16 source/terminal placements, all words through length five
  at four parameter points: 1,893,888 violating
  word/placement/parameter cases; zero uncovered and zero formula or
  column failures.
- placement-complete formula enumeration through length six at four
  parameter points: 15,774,060 violating
  word/placement/parameter cases; zero uncovered.

These are computational evidence and regression gates, not the
all-length proof. The independent audit in
[`reviews/InternalAudit.md`](reviews/InternalAudit.md) checked every
boundary RHS, the reset/suffix interpretation, all strict
inequalities, and the mapping from full D16.1 to the grouped
relaxation; it found no substantive error.

## 8. Exact Lean correspondence

[`S2XCorrespondence.lean`](S2XCorrespondence.lean) formalizes the
graph-to-word map, every prefix/internal/global/suffix mass inequality,
the exact raw Hoffman identity, arbitrary-length ordered-model
infeasibility, the extended Hoffman cut condition, and the resulting
integral carrier. The public theorem is `s2x_q1`.

Zero-target incoming arcs are absent from the compressed Lean word.
This is a proved relaxation, not a changed hypothesis: their raw
contribution is zero, while their omitted normalized mass is
nonnegative. The retention lemmas establish the needed inequality
direction separately for every frame type. No finite campaign count is
used in the formal proof.
