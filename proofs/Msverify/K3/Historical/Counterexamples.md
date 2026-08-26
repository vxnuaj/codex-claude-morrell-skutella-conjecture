# Exact counterexamples for Stage 4

Every numerical value in this file is rational.  The independent verifier
[`verification/stage4_exact.py`](verification/stage4_exact.py) reconstructs
the flows, enumerates the relevant paths, and checks the displayed
inequalities with `fractions.Fraction`.

## H04 — a strict quadratic local minimum can violate the final box

Take two commodities of equal demand \(7\) on the following ranked DAG.
The arc labels are used in the tables below.

\[
\begin{array}{c|c@{\qquad}c|c}
0&s\to A&1&s\to B\\
2&A\to D&3&B\to D\\
4&B\to C&5&C\to F\\
6&C\to E&7&D\to E\\
8&D\to F&9&E\to t_2\\
10&E\to t_1&11&F\to t_1
\end{array}
\]

Ranks \(0,1,2,3,4\) on
\(\{s\},\{A,B\},\{C,D\},\{E,F\},\{t_1,t_2\}\) certify acyclicity.
Use the fractional path decomposition
\[
\begin{array}{c|c|c}
\text{commodity}&\text{path}&\text{weight}\\ \hline
1&(1,4,5,11)&5/4\\
1&(1,4,6,10)&7/20\\
1&(0,2,8,11)&27/5\\
2&(1,4,6,9)&7 .
\end{array}
\]
The weights of each commodity sum to \(7\).  Its aggregate load is
\[
x=\left(
\frac{27}{5},\frac{43}{5},\frac{27}{5},0,\frac{43}{5},
\frac54,\frac{147}{20},0,\frac{27}{5},7,\frac7{20},
\frac{133}{20}\right). \tag{H04.1}
\]

Consider the unsplittable routing
\[
  P_1=(1,4,5,11),\qquad P_2=(0,2,7,9). \tag{H04.2}
\]
The layered graph has exactly the following paths:
\[
\begin{aligned}
\mathcal P_1={}&
(0,2,7,10),(0,2,8,11),(1,3,7,10),\\
& (1,3,8,11),(1,4,5,11),(1,4,6,10),\\
\mathcal P_2={}&
(0,2,7,9),(1,3,7,9),(1,4,6,9).
\end{aligned}
\]
This list is exhaustive: the first arc is \(0\) or \(1\); from \(A\)
only \(2\) is available; from \(B\) only \(3\) or \(4\) is available;
and the remaining two layers force one of the displayed suffixes.

For \(\Phi(y)=\sum_a(y_a-x_a)^2\), the current value is
\(17573/100\).  The exact potential increases for every alternative
single-commodity move are
\[
\begin{array}{c|c|c}
\text{commodity}&\text{alternative path}&\Delta\Phi\\ \hline
1&(0,2,7,10)&4893/10\\
1&(0,2,8,11)&455/2\\
1&(1,3,7,10)&3241/10\\
1&(1,3,8,11)&623/10\\
1&(1,4,6,10)&14/5\\
2&(1,3,7,9)&644/5\\
2&(1,4,6,9)&7/2
\end{array}
\]
Every entry is positive, so (H04.2) is a strict local minimum.  On arc
\(6\), however, its load is zero and
\[
  x_6-y_6=\frac{147}{20}
           =7+\frac7{20}>d_{\max}=7.
\]
Thus H04 is false.  This is not a counterexample to Conjecture 1: it
shows only that this particular local minimum is outside the box.

## H06 — L-C4 is false

Take demands
\[
  d=(8,5,3),\qquad e=(6,3,3).
\]
Use vertices \(s,u,t_1,t_2,t_3\) and arcs
\[
 a:s\to u,\quad b_i:u\to t_i\ (i=1,2,3),\quad
 c_1:s\to t_1,\quad c_2:s\to t_2.
\]
The fractional decomposition is
\[
\begin{array}{c|c|c}
1&(a,b_1)&4\\
1&(c_1)&4\\
2&(c_2)&5\\
3&(a,b_3)&3 .
\end{array}
\]
In arc order \((a,b_1,b_2,b_3,c_1,c_2)\),
\[
 x=(7,4,0,3,4,5),\qquad
 x'=(6,3,0,3,3,3).
\]

Route every commodity through \(a\), then through its own \(b_i\).
The rounded and original routing loads are
\[
 y^e=(12,6,3,3,0,0),\qquad
 y^d=(16,8,5,3,0,0).
\]
Hence
\[
 D=y^e-x'=(6,3,3,0,-3,-3).
\]
On every arc,
\[
  -e_1=-6\le D_a\le
  \max\{e_i:i\text{ is selected on }a\},
\]
where the maximum is \(0\) on an unused arc.  The routing is therefore
C4-good.  On the common arc \(a\),
\[
  y^d_a-x_a=16-7=9>d_1=8.
\]
So a C4-good routing need not be final-good.

## H07 — a valid mixture can consist entirely of damaged members

Take
\[
  d=(8,5,4),\qquad e=(8,4,4).
\]
Let \(a,b:s\to u\) be parallel arcs and let
\(c_i:u\to t_i\) for \(i=1,2,3\).  Each commodity splits half of its
fractional demand along \(a\) and half along \(b\), then uses \(c_i\).
Thus
\[
\begin{array}{c|ccccc}
       &a&b&c_1&c_2&c_3\\ \hline
x      &17/2&17/2&8&5&4\\
x'     &8&8&8&4&4 .
\end{array}
\]

Let \(R_a\) route all three commodities on \(a\), and let \(R_b\) route
all three on \(b\).  Both use the appropriate \(c_i\).  For \(R_a\),
\[
  y^e-x'=(8,-8,0,0,0);
\]
for \(R_b\) the first two coordinates are interchanged.  Both vectors
satisfy the C4 interval \([-e_1,\max_{i\in S}e_i]\) on every arc.

The \(1/2,1/2\) mixture of \(R_a,R_b\) has rounded barycenter exactly
\(x'\).  Nevertheless,
\[
  y^d_a(R_a)-x_a=17-\frac{17}{2}=\frac{17}{2}>8
\]
and the same strict violation occurs for \(R_b\) on \(b\).  Every member
of this valid mixture is damaged, so its damaged weight is exactly one.
This refutes \(A1<1\).

## H16 — S* has an exact four-vertex counterexample

Take
\[
  d=(7,5,3),\qquad e=(6,3,3)
\]
on vertices \(s,t_1,t_2,t_3\) with arcs
\[
  a:s\to t_1,\quad b:s\to t_2,\quad
  c:s\to t_3,\quad d:t_2\to t_3.
\]
Commodity 1 uses \(a\) with weight \(7\), commodity 2 uses \(b\) with
weight \(5\), and commodity 3 splits weight \(3/2\) on each of
\((c)\) and \((b,d)\).  Consequently
\[
  x'=(6,9/2,3/2,3/2).
\]
On each exclusive third-commodity arc \(c,d\), \(p_1=p_2=0\), so
\[
  w=2,\qquad \ell=0,\qquad e_2-w=1.
\]

The nonnegative \(e_2\)-integral carrier for
\((e_1@t_1,e_2@t_2)\) is forced to be
\[
  g=(6,3,0,0):
\]
flow conservation at \(t_3\) forces \(g_c=g_d=0\), the \(t_2\) balance
then forces \(g_b=3\), and the \(t_1\) balance forces \(g_a=6\).

There are two \(s\)-to-\(t_3\) paths.  If \(P_3=(c)\), then on \(c\)
\[
  g_c+e_3-x'_c=0+3-\frac32=\frac32>1=e_2-w.
\]
If \(P_3=(b,d)\), the same calculation holds on \(d\).  Every possible
choice violates the upper S* window, so S* is false.

## H18 and H21 — the thin-repair count and capped SL-2 rungs are false

Use the five vertices \(0,2,3,4,5\), terminals
\((t_1,t_2,t_3)=(5,2,3)\), and arcs
\[
\begin{array}{c|c@{\quad}c|c}
0&0\to2&1&0\to3\\
2&0\to4&3&0\to5\\
4&2\to3&5&2\to5\\
6&3\to4&7&4\to5.
\end{array}
\]
Take
\[
  d=(45,11,6),\qquad e=(42,6,6).
\]
The exact path weights are
\[
\begin{array}{c|c|c}
1&(3)&7/5\\
1&(2,7)&107/10\\
1&(1,6,7)&57/5\\
1&(0,5)&41/10\\
1&(0,4,6,7)&87/5\\
2&(0)&11\\
3&(1)&1/10\\
3&(0,4)&59/10.
\end{array} \tag{H18.1}
\]
They sum to the stated demand for each commodity.

For the third path \(P_3=(1)\), the exact lower and upper integer
windows for \(n=g/e_2\) are
\[
\begin{aligned}
n_{\rm lo}&=(5,0,1,0,3,0,4,6),\\
n_{\rm hi}&=(6,1,1,0,4,0,4,6).
\end{aligned} \tag{H18.2}
\]
For \(P_3=(0,4)\), they are
\[
\begin{aligned}
n_{\rm lo}&=(4,1,1,0,2,0,4,6),\\
n_{\rm hi}&=(5,2,1,0,3,0,4,6).
\end{aligned} \tag{H18.3}
\]
The verifier derives these integers from (H18.1), rather than accepting
them as input.

Let \(S=\{0,2,3,5\}\).  Its outgoing arcs are \(2,6\), its entering arc
is \(7\), and its carrier supply is
\[
  b(S)=8-1-7=0.
\]
For either third path, the Hoffman right side is
\[
  n_{\rm hi}(2)+n_{\rm hi}(6)-n_{\rm lo}(7)
    =1+4-6=-1.
\]
The deficit is therefore \(0-(-1)=1\).  Neither outgoing arc has
\(n_{\rm hi}=0\), so the number of eligible thin repair exits is zero.
The proposed inequality \(0\ge1\) is false, refuting H18.

SL-2R allows an upper-window violation only where \(n\le1\).  Relative
to the S* box, this can increase capacity only on an arc with
\(n_{\rm hi}=0\), raising that capacity to one.  The witness cut has no
such outgoing arc; arc \(2\) already has upper bound one and arc \(6\)
already has upper bound four.  Its Hoffman deficit remains one for both
choices of \(P_3\).  Hence SL-2R is infeasible on this instance.
SL-2R″ adds restrictions and is therefore infeasible as well.  This
refutes both H21 rungs without relying on MILP status.

## H28 — the pure pattern-row matrix is not integral

The full native no-gap statement remains open.  The precise negative
fact retained from the historical TDI discussion is narrower: the
pairwise sharing rows, considered as a universal integral matrix system,
are not integral for arbitrary integral right-hand sides.

Consider
\[
  P=\{(q,r,p)\in[0,1]^3:
       q+r\le1,\ q+p\le1,\ r+p\le1\}.
\]
The point \((1/2,1/2,1/2)\) belongs to \(P\) and has objective
\(q+r+p=3/2\).  Every integral point of \(P\) has at most one coordinate
equal to one, so its objective is at most \(1\).  Thus the LP and IP
optima differ for the integral objective \((1,1,1)\) and integral right
side \((1,1,1)\).

Equivalently, the three pairwise rows contain
\[
 M=\begin{pmatrix}
 1&1&0\\
 1&0&1\\
 0&1&1
 \end{pmatrix},
 \qquad \det M=-2.
\]
This rules out total unimodularity and any TDI claim for this standalone
system.  It does **not** refute native T3 feasibility: a proof may still
use the special native right-hand side, flow conservation, or other
instance structure.  The archived `t3gap` solver records are retained as
computational evidence only because they did not store an exact LP
solution plus an exact IP-infeasibility proof.
