# Q1 Coverage Theorem — run-window proof

Date: 2026-07-23  
Scope: S2X ordered model, \(m=q=1\), \(s\notin S\), all three
terminals in \(S\).  
Status at first writing: **candidate proof on paper**. Current status:
proved on paper, incorporated into the placement-complete proof
[`S2X.md`](S2X.md), and exactly Lean-verified in
[`S2XCombinatorics.lean`](S2XCombinatorics.lean) and
[`OrderedModel.lean`](OrderedModel.lean), with the internal audit
recorded at [`reviews/InternalAudit.md`](reviews/InternalAudit.md).
External specialist review remains pending.

This file replaces the open interleaving induction in the K3 core
proof §17.4 by one exact certificate family and a four-level potential.
Finite checks are recorded separately and are not used as proof.

## 1. Exact statement

Let
\[
 \alpha=\rho _1/c,\qquad \beta=\rho _2/c,
 \qquad 0<\beta\le\alpha<1.
\]
Consider any word of D16.1 in the placement
\(s\notin S\), \(t_1,t_2,t_3\in S\).  Positive entries have targets
\(t\in\{1,2,3\}\); target-3 entries are branch A; branch-B targets
are \(1\) or \(2\).  Exits are thin or mid, with units \(1\) or \(2\).
If
\[
 \sum_{\rm entries}t-\sum_{\rm exits}u\ge4,
 \tag{V}
\]
then the grouped two-ledger relaxation has an exact Farkas
certificate.  Consequently the full ordered configuration is
infeasible.

The implication from the full ordered model to the two-ledger
relaxation uses only proved rows: put
\(m_{12}=X^1+X^2\), \(m_3=X^3\); sum the commodity-1/2 prefix and
conservation rows; retain the box and exit rows.  For a branch-B
entry,
\[
 {c\over d_2}m_{12}+m_3
 \ \ge\
 {c\over d_1}X^1+{c\over d_2}X^2+X^3>tc,
\]
because \(d_1\ge d_2\).  Thus infeasibility of the relaxation is
sufficient; no converse or unproved “frame sufficiency” is used.

## 2. Entry-runs and the enhanced window certificate

An **entry-run** is a maximal interval containing no exit.  Target-zero
slots may occur in a run and contribute no score.  For a run \(R\),
write:

- \(T_R\): its total target mass;
- \(A_R\): its number of positive branch-A entries;
- \(B_{2,R}\): its number of target-2 branch-B entries;
- \(F_R\): its number of positive branch-B entries;
- \(N_{3,R}\): its number of target-3 branch-A entries.

Define
\[
 H_R=\bigl(F_R+(1-\beta)N_{3,R}-1\bigr)^+
\tag{H}
\]
and the adjusted run score
\[
 q_R=T_R+\alpha A_R+\beta B_{2,R}+\beta H_R.
\tag{Q}
\]
Give a thin exit cost \(1\) and a mid exit cost \(2+\beta\).  Put
\[
 C=3+\alpha+\beta.
\tag{C}
\]

For any consecutive interval \(\mathcal I\) of nonempty entry-runs,
beginning immediately after an exit (or at the beginning of the
word) and ending at the last positive entry of its last run, there is
a valid certificate with normalized negative-RHS surplus
\[
 \mathcal S(\mathcal I)
 =\sum_{R\in\mathcal I}q_R
  -\sum_{\substack{\text{exits strictly}\\\text{between these runs}}}
    \bigl(u+\beta\mathbf1[u=2]\bigr)-C.
\tag{EW}
\]
In particular, \(\mathcal S(\mathcal I)>0\) certifies infeasibility.

### Exact assignment

Start with the \(c\)-frame window:

- weight \(c\) on each ordinary positive entry row and each enclosed
  exit-cap row;
- weight \(c\) on the group-12 and group-3 prefix rows at both window
  interfaces;
- no row for target-zero slots.

Every target-2 branch-B entry not handled by a block is locally
upgraded from weight \(c\) to \(d_2=c+\rho _2\), with weight
\(\rho _2\) on its own \(B_3\)-box.

For each run satisfying
\(F_R+(1-\beta)N_{3,R}>1\), add one group-3 block:

- upgrade every branch-B row in the run from \(c\) to \(d_2\);
- upgrade every target-3 branch-A row from \(c\) to \(d_2\), and put
  \(\rho _2\) on its \(B_{12}\)-box;
- put \(\rho _2\) on \(P^3_o\) immediately before the run and on
  \(P^3_i\) at the last upgraded entry (omit \(P^3_o\) at position
  zero).

There is no exit inside such a run block.  Its prefix pair contributes
\(+\rho _2\) to every enclosed entry group-3 column.  A branch-B
upgrade consumes exactly the
\(c\rho _2/d_2\) group-12 slack left by its base row and consumes the
\(\rho _2\) group-3 prefix contribution.  A target-3 upgrade is
repaired in group 12 by \(B_{12}\) and in group 3 by the prefix
contribution.  Unupgraded entries retain nonnegative group-3 slack.
The local target-2 upgrade is repaired by its \(B_3\)-box.  Therefore
every column is nonnegative.

Before the block, a run contributes
\[
 T_R+\alpha A_R+\beta B_{2,R}.
\]
Relative to these local target-2 upgrades, its block gains one unit
for every branch-B entry, \(1-\beta\) for every target-3 anchor, and
pays one interface unit, all multiplied by \(\beta\).  Optimizing
between taking and omitting the block gives precisely \(\beta H_R\).
The fixed window cost is \(C\), and the two exit costs are the ones
displayed above.  Hence the exact weighted RHS is
\[
 \lambda^Tb=-c^2\mathcal S(\mathcal I).
\]

## 3. A run with no certificate has target at most three

If \(q_R>C\), the one-run instance of (EW) is already a certificate.
Assume \(q_R\le C\).

For target totals \(1,2,3\), direct enumeration of the integer
partitions and branch choices gives
\[
\begin{array}{c|c}
T_R&\text{minimum possible }q_R\\ \hline
1&1\\
2&2+\beta\\
3&3+\mu,\qquad \mu:=\min(\alpha,2\beta).
\end{array}
\tag{LB}
\]
Here are all cases behind the table.

- Total \(1\): A1 has score \(1+\alpha\), B1 has score \(1\).
- Total \(2\): A2 has \(2+\alpha\); B2 has \(2+\beta\);
  B1+B1 has base \(2\) and block gain \(\beta\);
  the remaining A1/B1 choices are no smaller.
- Total \(3\): A3 has \(3+\alpha\).  In partition \(2+1\),
  B2+B1 has \(3+2\beta\), while A2+B1 has \(3+\alpha\);
  all other branch choices are no smaller.  In partition
  \(1+1+1\), B1+B1+B1 has \(3+2\beta\), and replacing a B1 by A1
  cannot lower the score because \(\alpha\ge\beta\).

It remains to exclude \(T_R\ge4\).  Since \(C<5\), totals at least
five satisfy \(q_R\ge T_R\ge5>C\).  For total four, enumerate the
integer partitions:

\[
\begin{array}{c|c}
3+1&4+\alpha+\beta-\beta^2\\
2+2&4+3\beta,\quad4+\alpha+\beta,\quad4+2\alpha\\
2+1+1&\text{at least }\min(4+3\beta,\,4+\alpha+\beta)\\
1+1+1+1&
4+k\alpha+\beta(3-k)^+,\quad k=0,1,2,3,4 .
\end{array}
\]

Subtracting \(C=3+\alpha+\beta\), the first line leaves
\(1-\beta^2>0\).  The three expressions on the second line leave,
respectively,
\(1+2\beta-\alpha>0\), \(1\), and
\(1+\alpha-\beta>0\). The lower bound on the third line therefore
leaves at least
\(\min(1+2\beta-\alpha,1)>0\). On the last line the
five differences are
\[
1+2\beta-\alpha,\quad 1+\beta,\quad 1+\alpha,\quad
1+2\alpha-\beta,\quad1+3\alpha-\beta,
\]
all positive.  Thus \(T_R\ge4\) is impossible under \(q_R\le C\).

## 4. The four-level potential

Delete all exits before the first nonempty entry-run and after the
last one.  This can only decrease the exit-unit total, so (V) still
gives raw balance at least four for the remaining run sequence.

Let consecutive nonempty runs be \(R_1,\ldots,R_n\).  If the gap
between \(R_{j-1}\) and \(R_j\) contains \(k_t\) thin and \(k_m\)
mid exits, define its raw and adjusted costs
\[
 U_j=k_t+2k_m,\qquad E_j=k_t+(2+\beta)k_m.
\]
Let
\[
 L_1=q_{R_1},\qquad
 L_j=\max\{q_{R_j},\,L_{j-1}-E_j+q_{R_j}\}.
\tag{L}
\]
This is exactly the maximum adjusted score of an interval ending at
\(R_j\).  Therefore \(L_j>C\) is an (EW) certificate.  Suppose for
contradiction that \(L_j\le C\) for every \(j\).

Define
\[
\Phi(L)=
\begin{cases}
0,&L<1,\\
1,&1\le L<2,\\
2,&2\le L<3+\beta,\\
3,&3+\beta\le L.
\end{cases}
\tag{P}
\]
Let \(V_j\) be the raw target-minus-exit balance from \(R_1\) through
\(R_j\).  We prove
\[
V_j\le\Phi(L_j)
\tag{I}
\]
by induction.

For \(j=1\), §3 gives \(T_{R_1}\le3\) and (LB) gives
\(\Phi(q_{R_1})\ge T_{R_1}\), because
\(\mu\ge\beta\).  This proves the base case.

For the induction step, put \(v=\Phi(L_{j-1})\),
\(U=U_j\), \(E=E_j\), \(t=T_{R_j}\), and \(q=q_{R_j}\).
Then
\[
V_j\le v-U+t.
\tag{1}
\]
If \(U\ge v\), the right side is at most \(t\), while
\(\Phi(L_j)\ge\Phi(q)\ge t\) by (LB).  Hence only \(U<v\) needs
checking.  Since \(U\ge1\) and \(v\le3\), there are exactly the
following cases.

1. \(v=2,U=1\).  The gap is one thin exit, so \(E=1\) and
   \(L_{j-1}\ge2\).
   - \(t=1\): \(L_j\ge2-1+1=2\), so \(\Phi(L_j)\ge2\).
   - \(t=2\): \(L_j\ge2-1+(2+\beta)=3+\beta\), so
     \(\Phi(L_j)=3\).
   - \(t=3\): \(L_j\ge4+\mu>C\).  Indeed, if
     \(\mu=\alpha\) the difference is \(1-\beta>0\); if
     \(\mu=2\beta\) it is \(1+\beta-\alpha>0\).
     This subcase contradicts the assumption \(L_j\le C\).

2. \(v=3,U=1\).  Again \(E=1\), now
   \(L_{j-1}\ge3+\beta\).
   - \(t=1\): \(L_j\ge3+\beta\), so \(\Phi(L_j)=3\).
   - \(t=2\): \(L_j\ge4+2\beta>C\), since the difference is
     \(1+\beta-\alpha>0\).
   - \(t=3\) has still larger \(q\), and also forces \(L_j>C\).

3. \(v=3,U=2\).  The gap is either two thin exits
   (\(E=2\)) or one mid exit (\(E=2+\beta\)).
   - \(t=1\): the two lower bounds for \(L_j\) are
     \(2+\beta\) and \(2\), so \(\Phi(L_j)\ge2\).
   - \(t=2\): the bounds are \(3+2\beta\) and
     \(3+\beta\), so \(\Phi(L_j)=3\).
   - \(t=3\): the mid-gap bound is \(4+\mu>C\), by the two
     calculations in case 1; the two-thin bound is
     \(4+\beta+\mu>C\), because its difference is
     \(1+\mu-\alpha>0\).

In every non-contradictory subcase, the displayed value of
\(\Phi(L_j)\) is at least \(v-U+t\), proving (I).

At \(j=n\), deletion of the exterior exits gave \(V_n\ge4\), while
(I) gives \(V_n\le\Phi(L_n)\le3\), a contradiction.  Therefore some
\(L_j>C\), and its realizing consecutive run interval has the exact
certificate (EW).

## 5. Falsification and exact checks

The independent implementation is
`verification/coverage_blocks.py`. It reconstructs every multiplier,
checks all columns and the RHS formula in `Fraction` arithmetic, and
separately enumerates the formula.  `coverage_dp.py` is a run-state
falsifier; it is not part of the proof.

The first simplified attempt—one full-word run-block certificate or
one unenhanced window—fails on the engineered length-10 word
\[
\mathrm{E3A\ X2\ E1B\ X2\ E3A\ X2\ E1B\ E1B\ X2\ E3A}
\]
at \((c,\rho_1,\rho_2)=(12,11,11)\).  Every former §17 template has
positive RHS and the two-ledger LP has margin
\(-0.127659\ldots\).  The enhanced window on slots \(4,\ldots,9\)
has the exact dual extracted by the LP and exact RHS \(-12\).  This
is a positive control for the new internal run block.

Exact campaign counts and the final audit verdict are recorded in
[`S2X.md`](S2X.md) §7 and
[`reviews/InternalAudit.md`](reviews/InternalAudit.md).
