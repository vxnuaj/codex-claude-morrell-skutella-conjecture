# Q1 — PC1(d) ordered-model extension and proof

Date: 2026-07-23  
Scope: the residual crossing-witness case of PC1 in
[`../Core/Proof.md`](../Core/Proof.md) §12.
Current status: **proved on paper, internally audited, and exactly
Lean-verified; pending external specialist review**. It is incorporated
into the core proof at §18.

This file supplies the item that D16.1 could not express: the
designated exit \(a^\ast\), its cap-one/count contribution, its
mass bound \(x_{a^\ast}<d_2\), and the structural fact
\(x^3_{a^\ast}=0\).

## 1. Exact PC1(d) ordered model and REL

Recall \(d_1=c+\rho_1\), \(d_2=c+\rho_2\), and
\[
 0<\rho_2\le\rho_1<c,\qquad
 \alpha={\rho_1\over c},\quad
 \beta={\rho_2\over c},\quad
 \mu=\min(\alpha,2\beta).
\tag{1}
\]

The only PC1 witness class left open before this proof, in the core
proof's §12, has
\(s\notin W\), crosses the successor-closed region
\(U_3=\{v:v\not\rightsquigarrow t_3\}\), and has the designated arc
\(a^\ast\in\delta^+(W)\) with
\(\operatorname{head}(a^\ast)\in U_3\).  The other witness classes
(\(s\in W\), \(W\subseteq U_3\), and \(W\supseteq U_3\)) are already
proved impossible there.

**PC1D ordered shape.** In topological arc order, retain every
crossing arc of \(W\).

- An entry has target \(t\in\{0,1,2,3\}\).  Positive entries have
  branch A or B, with target 3 necessarily branch A.
- An ordinary thin exit has count unit \(1\) and mass \(<c\).
- An ordinary mid exit has count unit \(2\) and mass \(<d_2\).
- There is exactly one designated exit \(X^\ast\), namely
  \(a^\ast\).  It has count unit \(1\), mass \(<d_2\), and
  \(X^3=0\).
- Per-commodity boxes, prefix rows, and conservation are retained,
  with \(s\notin W\).  If
  \(\iota_i=\mathbf1[t_i\in W]\), conservation is
  \(\mathrm{In}_i-\mathrm{Out}_i=d_i\iota_i\).
- If \(T\) is total entry target and \(U\) is the sum of the exit
  count units, the Hoffman violation is
  \[
  T-U\ge1+I,\qquad I=\iota_1+\iota_2+\iota_3.
  \tag{2}
  \]

**Theorem REL-PC1D.** A residual crossing witness for PC1 induces a
feasible weak configuration of the PC1D ordered shape.

*Proof.* The extra cap differs from CAP-M1 only on \(a^\ast\).
Since CAP-M1 is feasible, a violating witness must have
\(a^\ast\in\delta^+(W)\); otherwise the same cut violates CAP-M1.
The arc is mid, so its mass is \(<d_2\), while the extra cap makes
its count contribution \(1\).  Its head is in \(U_3\), and Lemma
Z-REGION gives \(X^3_{a^\ast}=0\).

Every other finite-cap exit is thin or mid: an arc above the mid
range has infinite CAP-M1 capacity and cannot leave a finite
Hoffman witness.  Thus its mass and count rows are exactly those
listed above. Entry targets and branch rows are the same ceiling rows
used in §16; the proved range facts give \(t\le3\) and exclude target-3
branch B. In the full word, entries of target zero may remain as slots.
In the equivalent retained word used below and in Lean, they are
deleted: their raw target is zero, and their omitted normalized mass is
nonnegative, so every required frame inequality is preserved in the
needed direction.
Lemma PRE gives every prefix row and per-commodity conservation gives
the equalities.  Finally the integral strict Hoffman violation gives
(2).  Every asserted model row is therefore a relaxation of a
proved graph fact. \(\square\)

We now group commodities 1 and 2:
\[
 m_{12}=X^1+X^2,\qquad m_3=X^3.
\]
As derived in [`S2X.md`](S2X.md), the branch-B \(d_2\)-envelope is a
consequence of the full branch row because \(d_1\ge d_2\).
Grouped boxes, prefix rows, and conservation are sums of valid rows.
At \(X^\ast\), retain the special box \(m_3\le0\).  Hence it is enough
to prove the grouped model infeasible.

## 2. Ordinary run score and PC1D exit costs

For an entry-run \(R\), use the quantities of [`S2X.md`](S2X.md) and define
\[
\begin{aligned}
 b_R&=T_R+\alpha A_R+\beta B_{2,R},\\
 w_R&=F_R+(1-\beta)N_{3,R},\\
 q_R&=b_R+\beta(w_R-1)^+.
\end{aligned}
\tag{3}
\]
The same local multiplier construction proves this score.  The
ordinary adjusted exit costs are now
\[
 g(e)=
 \begin{cases}
 1,&e\text{ thin},\\
 1+\beta,&e\text{ ordinary mid or }X^\ast.
 \end{cases}
\tag{4}
\]
Indeed the \(c\)-weighted exit row has RHS \(c^2\) for a thin exit and
\(cd_2=c^2(1+\beta)\) for either kind of \(d_2\)-bounded exit.

The prefix/internal/terminal boundary costs are unchanged:
\[
 C=3+\alpha+\beta,\qquad
 h=\iota_1(1+\alpha)+\iota_2(1+\beta)+\iota_3.
\tag{5}
\]
Thus an ordinary aligned prefix or internal frame with score \(>C\),
or an ordinary suffix/global frame with score \(>h\), is an exact
Farkas certificate.

The integer-partition calculation in [`S2X.md`](S2X.md) applies without
change.  If no one-run frame certifies, then \(T_R\le3\), and
\[
\begin{array}{c|ccc}
t&1&2&3\\ \hline
\min q_R&1&2+\beta&3+\mu.
\end{array}
\tag{6}
\]

## 3. The terminal group-3 thread

The designated exit costs an extra \(\beta\) relative to a thin exit.
Its zero group-3 box returns exactly that amount through a second
certificate state.

For a suffix beginning at the word start or immediately after an
exit, first use the ordinary \(c\)-frame.  Local run blocks may be
used up to a chosen run \(R_k\).  At \(R_k\), open a terminal thread:

- add \(\rho_2\) to the group-3 conservation multiplier;
- if \(R_k\) does not start at position zero, add
  \(\rho_2 P_o^3\) immediately before it;
- from \(R_k\) onward, upgrade every branch-B entry and every
  target-3 branch-A entry as in the local block;
- add \(\rho_2 B_3\) at every later exit.

The extra conservation plus out-prefix rows give \(+\rho_2\) on
every suffix entry and \(-\rho_2\) on every suffix exit.  The entry
upgrades consume the positive columns.  Every exit box repairs a
negative column.  Its RHS cost is \(c\rho_2\) at an ordinary thin or
mid exit, but is **zero at \(X^\ast\)** because \(m_3(X^\ast)=0\).
All columns are nonnegative.

Define the open-run score
\[
 r_R=b_R+\beta w_R.
\tag{7}
\]
If an intervening gap contains \(n\) non-designated exits, its
open-thread cost is
\[
 G=\sum_{e\text{ in gap}}g(e)+\beta n.
\tag{8}
\]
The terminal thread adds \(\beta\iota_3\) to the boundary cost,
because the extra conservation RHS is
\(\rho_2(c\iota_3)\).  Therefore a terminal-thread suffix/global
score greater than
\[
 h+\beta\iota_3
\tag{9}
\]
is an exact Farkas certificate.

The run minima for (7), obtained by the same complete partitions of
targets \(1,2,3\), are
\[
\begin{array}{c|ccc}
t&1&2&3\\ \hline
\min r_R&1+\beta&2+\mu&\text{strictly greater than }3+\beta.
\end{array}
\tag{10}
\]
For target 2, the minima are \(2+\alpha\) (one A2) and
\(2+2\beta\) (the all-B options), giving \(2+\mu\).  For target 3,
the potentially smallest cases are
\[
3+\alpha+\beta-\beta^2,\quad
3+3\beta,\quad
3+\alpha+\beta,
\]
all strictly greater than \(3+\beta\): in the first,
\(\alpha-\beta^2>0\); the other two are immediate.

## 4. Two exact max-plus states

Compress the word to its nonempty runs.  Let \(V\) be raw
target-minus-exit balance through the current run.  Let:

- \(L\) be the maximum ordinary adjusted score of an aligned segment
  ending at the current run;
- \(R\) be the maximum score of a segment ending at the current run
  whose terminal thread is open.

If the next gap has ordinary cost \(g\), open cost \(G\), and the
next run has scores \(q,r\), then
\[
\begin{aligned}
 L'&=\max\{q,L-g+q\},\\
 R'&=\max\{r,L-g+r,R-G+r\}.
\end{aligned}
\tag{11}
\]
The three terms for \(R'\) respectively open the thread at a reset,
open it after an earlier ordinary portion, and continue an already
open thread.  These are precisely the three exact multiplier
constructions; no optimization theorem is being assumed.

If \(L>C\), the realizing prefix/internal ordinary frame certifies.
Assume henceforth that this never occurs.

### State invariant

Before \(X^\ast\) has occurred, the following holds at every run
endpoint:
\[
\begin{array}{c|c|c}
V&L\text{ lower bound}&R\text{ lower bound}\\ \hline
1&1&1+\beta\\
2&2+\beta&2+\mu\\
3&3+\beta&3+\beta
\end{array}
\tag{12}
\]
and, in the \(V=3\) row,
\[
 L\ge3+\mu\quad\text{or}\quad R\ge3+\mu+\beta.
\tag{13}
\]
After \(X^\ast\) has occurred:
\[
\begin{array}{c|c|c}
V&L\text{ lower bound}&R\text{ lower bound}\\ \hline
1&1&1+\beta\\
2&2&2+\mu\\
3&3&3+\beta
\end{array}
\tag{14}
\]
and, in the \(V=3\) row,
\[
 L\ge3+\mu-\beta\quad\text{or}\quad
 R\ge3+\mu+\beta.
\tag{15}
\]
In both stages, \(V\le3\).

We prove these assertions by induction, including every gap type.
If a gap has raw unit cost \(U\), its possible \((g,G)\) values
relevant when \(U<3\) are
\[
\begin{array}{c|c|c|c}
\text{gap}&U&g&G\\ \hline
\text{one thin}&1&1&1+\beta\\
\text{one mid}&2&1+\beta&1+2\beta\\
\text{two thin}&2&2&2+2\beta\\
X^\ast&1&1+\beta&1+\beta\\
X^\ast+\text{one thin}&2&2+\beta&2+2\beta.
\end{array}
\tag{16}
\]
Any gap containing \(X^\ast\) and a mid exit has \(U\ge3\).

At the first run, or whenever the previous raw level is at most the
gap cost, the reset terms \(q,r\), together with (6) and (10), give
the required row for the new raw level.  Thus only
\[
(V,U)=(2,1),(3,1),(3,2)
\tag{17}
\]
need checking.

The complete transition table is below.  “\(4\)” means the proposed
new raw value is at least four and the displayed lower bound forces
\(L'>C\).

| stage and old \((V,U)\) | \(t=1\) | \(t=2\) | \(t=3\) |
|---|---|---|---|
| before, \((2,1)\), thin | row 2 | row 3, (13) via \(L'\ge3+2\beta\) | \(L'\ge4+\beta+\mu>C\) |
| before, \((3,1)\), thin | row 3 and (13) preserved | \(L'\ge4+2\beta>C\) | \(4\) |
| before, \((3,2)\), two thin | row 2, using (13) for \(R'\) | row 3, \(L'\ge3+2\beta\) | \(L'\ge4+\beta+\mu>C\) |
| before, \((3,2)\), one mid | row 2 directly | row 3 with \(L'\ge4\) | \(L'\ge5+\mu-\beta>C\) |
| crossing, \((2,1)\), \(X^\ast\) | post row 2 | post row 3 and (15), \(L'\ge3+\beta\) | \(L'\ge4+\mu>C\) |
| crossing, \((3,1)\), \(X^\ast\) | post row 3; (13) maps to (15) | \(L'\ge4+\beta>C\) | \(4\) |
| crossing, \((3,2)\), \(X^\ast+\)thin | post row 2, using (13) | post row 3 and (15) | \(L'\ge4+\mu>C\) |
| after, \((2,1)\), thin | row 2 | row 3 and (15), \(L'\ge3+\beta\) | \(L'\ge4+\mu>C\) |
| after, \((3,1)\), thin | row 3 and (15) preserved | \(L'\ge4+\beta>C\) | \(4\) |
| after, \((3,2)\), two thin | row 2, using (15) | row 3 and (15) | \(L'\ge4+\mu>C\) |
| after, \((3,2)\), one mid | row 2 directly | row 3 and (15), \(L'\ge4\) | \(L'\ge5+\mu-\beta>C\) |

Here are the algebraic checks hidden by no table entry:

1. Throughout,
   \[
   \beta\le\mu\le2\beta,\qquad \mu\le\alpha.
   \tag{18}
   \]
2. In every row-2 transition requiring the disjunction, if its
   \(L\)-side holds, the \(L-g+r\) term of \(R'\) gives
   \(R'\ge2+\mu\); if its \(R\)-side holds, the \(R-G+r\) term gives
   the same inequality.  For example, after two thin exits,
   \[
   (3+\mu-\beta)-2+(1+\beta)=2+\mu,
   \]
   while
   \[
   (3+\mu+\beta)-(2+2\beta)+(1+\beta)=2+\mu.
   \]
   Before the star replace \(3+\mu-\beta\) by \(3+\mu\);
   across \(X^\ast+\)thin the ordinary cost is \(2+\beta\), giving
   the same endpoint \(2+\mu\).
3. A row-3 transition from row 2 has
   \[
   R'\ge(2+\mu)-(1+\beta)+(2+\mu)
      =3+2\mu-\beta\ge3+\beta.
   \]
   Its ordinary side satisfies
   \(L'\ge3+\beta\).  Moreover
   \(L'\ge3+\mu-\beta\), because the target-2 bound
   \(q\ge2+\beta\) and \(\mu\le2\beta\).  This proves (15);
   before the star the sharper \(L\ge2+\beta\) gives
   \(L'\ge3+2\beta\ge3+\mu\), proving (13).
4. A target-1 transition within raw row 3 preserves the applicable
   disjunction.  For a B1 run, continuation leaves the relevant
   \(R\)-side unchanged; the ordinary \(L\)-side is unchanged across
   a thin gap and drops by exactly \(\beta\) across \(X^\ast\), which
   is precisely the change from (13) to (15).  For an A1 run,
   \(q=r=1+\alpha\), so both sides increase by
   \(\alpha-\beta\ge0\).
5. Every asserted \(L'>C\) is strict.  Lower bounds for the distinct
   differences after subtracting \(C\) are
   \[
   1-\alpha,\quad 1-\alpha+\beta,\quad
   1+\mu-\alpha,\quad
   1+\mu-\alpha-\beta,\quad
   2+\mu-\alpha-2\beta.
   \]
   The third is \(1-\beta>0\) if \(\mu=\alpha\), and
   \(1+\beta-\alpha>0\) if \(\mu=2\beta\).  The fourth is positive
   because if \(\mu=\alpha\) it is \(2-2\beta>0\), while if
   \(\mu=2\beta\) it is \(2-\alpha>0\).  The other two are
   immediate from \(\alpha<1\) and \(\mu>0\).

This proves (12)–(15), including the claim \(V\le3\).

## 5. Terminal contradiction, with all tail placements

Let \(V_0,L_0,R_0\) be the state after the last positive run, and let
the trailing exits have raw unit total \(U_{\rm tail}\).  The final
violation is
\[
 V_0-U_{\rm tail}\ge1+I.
\tag{19}
\]
The invariant gives \(V_0\le3\), so the following is the exhaustive
case table.

### No trailing exit

- \(I=0\): (19) gives \(V_0\ge1\), hence \(L_0\ge1>h=0\).
- \(I=1\): \(V_0\ge2\), hence \(L_0\ge2>h\), since every
  one-terminal value of \(h\) is strictly below \(2\).
- \(I=2\): \(V_0=3\), so \(R_0\ge3+\beta\).  The terminal-thread
  cost (9) is strictly smaller:
  \[
  \begin{array}{c|c}
  \{t_1,t_2\}&2+\alpha+\beta<3+\beta\\
  \{t_1,t_3\}&2+\alpha+\beta<3+\beta\\
  \{t_2,t_3\}&2+2\beta<3+\beta.
  \end{array}
  \]
- \(I=3\): (19) requires \(V_0\ge4\), impossible.

Thus an ordinary or terminal-thread suffix/global frame certifies in
every no-tail placement.

### A nonempty trailing exit block

For \(I=2\), (19) already requires \(V_0\ge4\), impossible.  For
\(I=1\), only \(U_{\rm tail}=1,V_0=3\) can occur.  A trailing thin
exit leaves ordinary score at least \(3-1=2>h\).  If the trailing
exit is \(X^\ast\), it had not previously occurred, so the
pre-star bound gives
\[
 L_{\rm end}\ge(3+\beta)-(1+\beta)=2>h.
\]

For \(I=0\), the only possibilities are:

- \(U_{\rm tail}=1,V_0\ge2\): a thin exit leaves \(L_{\rm end}\ge1\);
  a trailing \(X^\ast\) uses the pre-star bound
  \((2+\beta)-(1+\beta)=1\).
- \(U_{\rm tail}=2,V_0=3\): two thin exits leave at least \(1\); one
  ordinary mid leaves at least \(3-(1+\beta)=2-\beta>0\); and
  \(X^\ast+\)one thin uses the pre-star bound
  \((3+\beta)-(2+\beta)=1\).

Every value is strictly larger than \(h=0\).  Larger tail unit totals
are incompatible with (19) and \(V_0\le3\).  This explicitly covers
every terminal placement and every possible location of the
designated exit.

Therefore one of the exact certificate frames has negative Farkas
RHS.  The grouped PC1D ordered model is infeasible, so by
REL-PC1D the residual crossing witness is impossible.  Together with
the three witness classes already proved impossible in the core proof
§12, this proves PC1.

## 6. Falsification and exact checks

The exact model is independently rebuilt in
`verification/pc1d_ordered.py`; the certificate construction is
`verification/pc1d_coverage.py`.

Recorded checks at the time of writing:

- weak grouped PC1D feasibility, all violating words through length
  four at four parameter points: 28,760 cases, zero feasible;
- exact multiplier reconstruction through length five at five
  parameter points: 455,350 violating
  word/placement/parameter cases, zero uncovered, zero RHS formula
  failures, and zero column failures.
- independent formula enumeration through length six at five
  parameter points: 5,100,250 violating
  word/placement/parameter cases, zero uncovered.
- independent state-recurrence enumeration through length six at five
  parameter points: 2,594,685 word/parameter cases, zero invariant
  failures.

These are computational evidence and regression gates, not the
all-length proof.  The independent audit of the model correspondence,
terminal-thread RHS, two disjunctive state invariants, and terminal
case table is [`reviews/InternalAudit.md`](reviews/InternalAudit.md);
it found no substantive error.

## 7. Exact Lean correspondence

[`PC1Correspondence.lean`](PC1Correspondence.lean) formalizes the
literal designated arc, exact raw cut identity, ordinary and group-3
frame bounds, arbitrary-length two-state contradiction, CAP-M1
comparison, extended Hoffman cut condition, and integral carrier. The
public theorem is `pc1_q1`.

Three scope checks are explicit in the formal proof:

1. designated-exit uniqueness is derived from `Nodup` of the ordered
   graph cut;
2. the group-3 suffix begins at the actual opening block, after any
   earlier ordinary blocks; and
3. a failed PC1 cut is shown to contain the designated arc because
   otherwise it would contradict the verified CAP-M1 cut condition.

The zero third-commodity load of the designated arc is derived from
path decomposition and head-unreachability. No finite campaign count is
used in the formal proof.
