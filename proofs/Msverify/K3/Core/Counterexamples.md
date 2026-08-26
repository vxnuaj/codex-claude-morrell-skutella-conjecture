# Exact Stage 3 counterexamples

This note contains standalone mathematical refutations. Computation was used
to discover the examples, but every certificate below is checked by exact
arithmetic and independently encoded in the corresponding Lean modules.

## K05 — the \(m=1\) per-mid-arc unit cap is false

### Exact statement being refuted

Fix the absorbed \(m=1\) carrier system
\[
 \widetilde n\ge n^0_{\mathrm{lo}},\qquad
 \operatorname{div}(\widetilde n)=\widetilde b,
 \qquad
 \widetilde b=(q+2)\mathbf1_s-q\mathbf1_{t_1}
 -\mathbf1_{t_2}-\mathbf1_{t_3}.
\]
The false historical extension asserted that a designated mid arc can also
be capped by \(\widetilde n_a\le1\), thereby excluding a forced
\(P_1\)-\(P_2\) pairing on that arc.

The certificate below refutes exactly that assertion. Its designated arc is
not thin, so this certificate does **not** refute a thin-arc cap.

### Graph, demands, and fractional flow

Use demands
\[
 (d_1,d_2,d_3)=(12,11,6).
\]
The vertices are
\[
 s,h_1,h_2,g,b,o,t_1,t_2,t_3,
\]
and the nine arcs and commodity loads are:

| arc | \(x^1\) | \(x^2\) | \(x^3\) | \(x\) |
|---|---:|---:|---:|---:|
| \(s\to h_1\) | 4 | 0 | 6 | 10 |
| \(h_1\to h_2\) | 12 | 0 | 6 | 18 |
| \(s\to g\) | 8 | 11 | 0 | 19 |
| \(g\to b\) | 8 | 11 | 0 | 19 |
| \(b\to o\) | 8 | 0 | 0 | 8 |
| \(o\to h_1\) | 8 | 0 | 0 | 8 |
| \(b\to t_2\) | 0 | 11 | 0 | 11 |
| \(h_2\to t_1\) | 12 | 0 | 0 | 12 |
| \(h_2\to t_3\) | 0 | 0 | 6 | 6 |

Each column is a nonnegative flow of the stated demand from \(s\) to its
terminal. For example, commodity 1 sends eight units through
\(s,g,b,o,h_1,h_2,t_1\) and four through \(s,h_1,h_2,t_1\);
commodity 2 sends eleven through \(s,g,b,t_2\); and commodity 3 sends six
through \(s,h_1,h_2,t_3\).

The ranking
\[
\begin{array}{c|ccccccc}
v&s&g&b&o,t_2&h_1&h_2&t_1,t_3\\ \hline
r(v)&0&1&2&3&4&5&6
\end{array}
\]
strictly increases on every arc, so the graph is a DAG.

### Exact window calculation

The floor-chain data are
\[
 m=\left\lfloor\frac{11}{6}\right\rfloor=1,\quad
 c=e_2=6,\quad
 q=\left\lfloor\frac{12}{6}\right\rfloor=2,\quad
 e_1=12,\quad
 \rho_1=0,\quad \rho_2=5>\frac c2.
\]

Let the designated capped arc be \(a^\ast=b\to o\). Its load is
\[
 x_{a^\ast}=8,\qquad d_3=6\le8<11=d_2.
\]
Thus \(a^\ast\) is a mid arc and is not thin.

Take
\[
 S=\{b,t_2\}.
\]
Then \(s,t_1,t_3\notin S\), \(t_2\in S\), and
\[
 \delta^-(S)=\{g\to b\},\qquad
 \delta^+(S)=\{b\to o\}.
\]
On the entering arc \(g\to b\),
\[
 p_1=\frac8{12}=\frac23,\qquad p_2=\frac{11}{11}=1,\qquad x^3=0.
\]
Consequently
\[
 x'=e_1p_1+e_2p_2+x^3=12\cdot\frac23+6=14
\]
and
\[
 \ell=\max\{\,\rho_2p_2-\rho_1(1-p_1),0\,\}=5.
\]
Therefore
\[
 n^0_{\mathrm{lo}}(g\to b)
 =\left\lceil\frac{\max\{0,14+5-6\}}6\right\rceil
 =\left\lceil\frac{13}{6}\right\rceil=3.
\]

### Hoffman contradiction

Because \(S\) contains only \(t_2\) among the source and terminals,
\[
 \widetilde b(S)=-1.
\]
Suppose an integral carrier \(\widetilde n\) satisfied the absorbed
divergence equations, all lower windows, and the extra unit cap
\(\widetilde n_{b\to o}\le1\). Summing divergence over \(S\) gives
\[
-1=\widetilde b(S)
=\widetilde n(\delta^+(S))-\widetilde n(\delta^-(S))
=\widetilde n_{b\to o}-\widetilde n_{g\to b}.
\]
The lower window requires
\(\widetilde n_{g\to b}\ge3\), hence
\[
\widetilde n_{b\to o}
=\widetilde n_{g\to b}-1\ge2,
\]
contradicting the unit cap. Equivalently, the literal Hoffman violation is
\[
\widetilde b(S)+n^0_{\mathrm{lo}}(\delta^-(S))
=-1+3=2>1=u(\delta^+(S)).
\]

Thus the per-mid-arc unit-cap claim is false. This does not refute
CAP-M1’s simultaneous thin/mid cap system, Conjecture 1, or any
path-selection statement; it only shows that this stronger designated
mid-arc cap cannot be imposed in general.

### Formal certificate

Lean verifies the DAG, all three commodity divergences, nonnegativity,
floor-chain data, mid/not-thin classification, exact lower count, cut
arcs, absorbed supply, Hoffman inequality, and infeasibility in:

- `graph_is_acyclic`;
- `commodity_divergence`;
- `regime_data`;
- `capped_arc_is_mid_not_thin`;
- `entering_lower_count`;
- `hoffman_violation`; and
- `mid_unit_cap_infeasible`.

The original search summary is retained in
`experiments/legacy/results/t1dzig-cert.jsonl`; the proof above no longer
depends on that summary or on floating-point optimization.

## K23 — terminal-inside acyclicity-shield generalization is false

### Exact statement being refuted

K22 proves zero incoming flow for a source-inside set with a unique exit
only when every commodity terminal is outside the set. The false
generalization drops that terminal-placement hypothesis and claims the same
zero-incoming conclusion.

### Three-vertex certificate

Take the DAG
\[
 s \xrightarrow{\,a\,} u \xrightarrow{\,b\,} t_2
\]
and the vertex set
\[
 S=\{s,t_2\}.
\]
The rank assignment \(r(s)=0,r(u)=1,r(t_2)=2\) proves acyclicity. Directly
from the endpoints,
\[
 \delta^+(S)=\{a\},\qquad \delta^-(S)=\{b\}.
\]
The unique \(s\)-to-\(t_2\) path uses both arcs. Its unit indicator is an
exact integral \(s\)-\(t_2\) flow and satisfies
\[
 \mathbf1_P(a)=\mathbf1_P(b)=1.
\]
Thus the path exits \(S\) through its unique exit \(a\), then re-enters
through \(b\) to reach the terminal \(t_2\in S\). There is no directed
cycle, yet the entering flow is positive. Hence the all-terminals-outside
hypothesis in K22 is necessary.

### Formal certificate

[`AcyclicityShield.lean`](AcyclicityShield.lean), namespace
`Msverify.K3.CoreCounterexamples.K23`, verifies the ranked DAG, the explicit
simple path, both cut equalities, its exact divergence, and the positive
entering arc. The closing declaration is
`terminal_inside_generalization_is_false`.

## K38 — NEG-V1: the \(q=1,m\ge2\) simultaneous-cap system is false

### Exact statement being refuted

For the ordinary carrier supply
\[
 b=(q+1)\mathbf1_s-q\mathbf1_{t_1}-\mathbf1_{t_2},
\]
consider the proposed system
\[
\begin{aligned}
 n_a&\in\mathbb Z_{\ge0},&
 n_a&\ge n^0_{\mathrm{lo}}(a),&
 \operatorname{div}n&=b,\\
 n_a&\le1 &&\text{if }x_a<d_3,&
 n_a&\le q &&\text{if }d_3\le x_a<d_2.
\end{aligned} \tag{K38.1}
\]
K36 proves this system feasible when \(m\ge2\) and \(q\ge2\). The false
K38 claim removes the hypothesis \(q\ge2\), and in particular asserts
feasibility at \(q=1\). The certificate below has \(m=2,q=1\) and proves
that (K38.1) is infeasible.

### Exact integer certificate

Let
\[
 (d_1,d_2,d_3)=(346800,346800,122400).
\]
The vertices are
\[
 a_0,\ldots,a_8,\quad u_1,\ldots,u_7,\quad
 v_1,\ldots,v_8,\quad t_1,t_2,t_3,
\]
with source \(s=a_0\). The complete arc set and the three commodity
loads are as follows; an omitted arc does not exist.

| arc | \(x^1\) | \(x^2\) | \(x^3\) | \(x\) |
|---|---:|---:|---:|---:|
| \(a_0\to u_1\) | 0 | 224196 | 122400 | 346596 |
| \(v_1\to a_1\) | 0 | 173689 | 122400 | 296089 |
| \(a_0\to a_1\) | 346800 | 122604 | 0 | 469404 |
| \(a_1\to u_2\) | 0 | 224196 | 122400 | 346596 |
| \(v_2\to a_2\) | 0 | 173689 | 122400 | 296089 |
| \(a_1\to a_2\) | 346800 | 72097 | 0 | 418897 |
| \(a_2\to u_3\) | 224196 | 0 | 122400 | 346596 |
| \(v_3\to a_3\) | 173689 | 0 | 122400 | 296089 |
| \(a_2\to a_3\) | 122604 | 245786 | 0 | 368390 |
| \(a_3\to u_4\) | 224196 | 0 | 122400 | 346596 |
| \(v_4\to a_4\) | 72675 | 101014 | 122400 | 296089 |
| \(a_3\to a_4\) | 72097 | 245786 | 0 | 317883 |
| \(a_4\to u_5\) | 144772 | 79424 | 122400 | 346596 |
| \(v_5\to a_5\) | 173689 | 0 | 122400 | 296089 |
| \(a_4\to a_5\) | 0 | 267376 | 0 | 267376 |
| \(a_5\to u_6\) | 129931 | 94265 | 122400 | 346596 |
| \(v_6\to a_6\) | 0 | 173689 | 122400 | 296089 |
| \(a_5\to a_6\) | 43758 | 173111 | 0 | 216869 |
| \(a_6\to u_7\) | 43758 | 195942 | 106896 | 346596 |
| \(v_7\to a_7\) | 43758 | 195942 | 75804 | 315504 |
| \(a_6\to a_7\) | 0 | 150858 | 15504 | 166362 |
| \(v_8\to a_8\) | 303042 | 0 | 31092 | 334134 |
| \(a_7\to a_8\) | 43758 | 346800 | 91308 | 481866 |
| \(u_1\to v_1\) | 0 | 173689 | 122400 | 296089 |
| \(u_2\to v_2\) | 0 | 173689 | 122400 | 296089 |
| \(u_3\to v_3\) | 173689 | 0 | 122400 | 296089 |
| \(u_1\to v_4\) | 0 | 50507 | 0 | 50507 |
| \(u_2\to v_4\) | 0 | 50507 | 0 | 50507 |
| \(u_4\to v_4\) | 72675 | 0 | 122400 | 195075 |
| \(u_4\to v_5\) | 28917 | 0 | 0 | 28917 |
| \(u_5\to v_5\) | 144772 | 0 | 122400 | 267172 |
| \(u_5\to v_6\) | 0 | 79424 | 0 | 79424 |
| \(u_6\to v_6\) | 0 | 94265 | 122400 | 216665 |
| \(u_7\to v_7\) | 43758 | 195942 | 75804 | 315504 |
| \(u_3\to v_8\) | 50507 | 0 | 0 | 50507 |
| \(u_4\to v_8\) | 122604 | 0 | 0 | 122604 |
| \(u_6\to v_8\) | 129931 | 0 | 0 | 129931 |
| \(u_7\to v_8\) | 0 | 0 | 31092 | 31092 |
| \(a_8\to t_1\) | 346800 | 0 | 0 | 346800 |
| \(a_8\to t_2\) | 0 | 346800 | 0 | 346800 |
| \(a_8\to t_3\) | 0 | 0 | 122400 | 122400 |

For \(1\le i\le7\), assign ranks
\[
 r(a_{i-1})=3(i-1),\qquad r(u_i)=3(i-1)+1,\qquad
 r(v_i)=3(i-1)+2.
\]
Also set
\[
 r(a_7)=21,\quad r(v_8)=22,\quad r(a_8)=23,\quad
 r(t_1)=r(t_2)=r(t_3)=24.
\]
Inspection of the displayed complete arc table shows
\(r(\operatorname{tail}a)<r(\operatorname{head}a)\) for every arc.
Hence this is a DAG.

For each \(j\in\{1,2,3\}\), summing the displayed \(x^j\)-values leaving
and entering every vertex gives
\[
 \operatorname{div}x^j(v)=
 \begin{cases}
 d_j,&v=a_0,\\
 -d_j,&v=t_j,\\
 0,&\text{otherwise}.
 \end{cases} \tag{K38.2}
\]
Every entry is nonnegative. Thus the three columns are legitimate
fractional commodity flows of the required demands. Since the graph is a
finite DAG, the externally certified finite-DAG decomposition theorem F02
also supplies the required weighted path decompositions. Equation
(K38.2), including all \(3\cdot27\) vertex equalities, is independently
checked by `commodityZ_divergence` in Lean.

### Floor-chain and cut calculations

The exact floor-chain data are
\[
\begin{aligned}
 m&=\left\lfloor\frac{346800}{122400}\right\rfloor=2,&
 c=e_2&=2(122400)=244800,\\
 q&=\left\lfloor\frac{346800}{244800}\right\rfloor=1,&
 e_1&=244800,\\
 \rho_1&=346800-244800=102000,&
 \rho_2&=346800-244800=102000.
\end{aligned} \tag{K38.3}
\]

Take
\[
 S=\{a_0,\ldots,a_8,t_1,t_2,t_3\}.
\]
All supply vertices lie in \(S\), so \(b(S)=0\). Directly from the
complete arc table,
\[
\begin{aligned}
 \delta^+(S)
   &=\{a_{i-1}\to u_i:1\le i\le7\},\\
 \delta^-(S)
   &=\{v_i\to a_i:1\le i\le8\}.
\end{aligned} \tag{K38.4}
\]
Every outgoing arc has aggregate load \(346596\). Therefore
\[
 d_3=122400\le346596<346800=d_2,
\]
so all seven exits are mid arcs. Their total permitted carrier capacity
in (K38.1) is consequently
\[
 7q=7. \tag{K38.5}
\]

On each of the eight entering arcs, exact substitution into the window
definitions gives
\[
 x'=245004,\qquad \ell=0.
\]
Indeed, this can be checked separately from the table using
\[
 x'=e_1\frac{x^1}{d_1}+e_2\frac{x^2}{d_2}+x^3
\]
and (K38.3); the differing unrounded aggregate values on the last two
entries do not affect this rounded expression. Hence each entering lower
count is
\[
 n^0_{\mathrm{lo}}
 =\left\lceil
   \frac{\max\{0,245004+0-244800\}}{244800}
  \right\rceil
 =\left\lceil\frac{204}{244800}\right\rceil=1. \tag{K38.6}
\]
Thus
\[
 n^0_{\mathrm{lo}}(\delta^-(S))=8. \tag{K38.7}
\]

### Hoffman contradiction

Suppose a carrier \(n\) satisfied (K38.1). Summing its divergence over
\(S\) and using (K38.4) gives
\[
 0=b(S)=n(\delta^+(S))-n(\delta^-(S)).
\]
The eight lower bounds (K38.6) imply
\[
 n(\delta^-(S))\ge8,
\]
whereas the seven mid-arc caps (K38.5) imply
\[
 n(\delta^+(S))\le7.
\]
These inequalities contradict the displayed divergence identity.
Equivalently, the exact Hoffman inequality fails by one:
\[
 b(S)+n^0_{\mathrm{lo}}(\delta^-(S))=0+8>7
   =u(\delta^+(S)).
\]
Therefore K38 is false.

This is a distributed obstruction: every exit separately admits one
carrier unit, but the seven capped exits cannot simultaneously carry the
eight units forced on the entering side. It does not refute K36, whose
hypothesis is \(q\ge2\), any uncapped carrier theorem, any path-selection
claim, \(k=3\), or Conjecture 1.

### Formal certificate

[`CapCounterexamples.lean`](CapCounterexamples.lean), namespace
`Msverify.K3.CoreCounterexamples.K38`, verifies:

- the exact ranked DAG (`graph_is_acyclic`);
- nonnegativity and all commodity divergence equations
  (`commodityZ_nonneg`, `commodityZ_divergence`);
- the exact floor-chain parameters (`regime_data`);
- the two cut boundaries (`witness_cut_arcs`);
- all seven mid classifications (`exit_a0u1_mid` through
  `exit_a6u7_mid`);
- all eight exact lower counts and their sum (`lower_v1a1` through
  `lower_v8a8`, `entering_lower_sum`);
- the literal Hoffman violation (`hoffman_violation`); and
- nonexistence of the proposed simultaneous capped carrier
  (`negV1_infeasible`).

The earlier optimizer-produced records remain preserved in
`experiments/legacy/results/t1zig-cert-full.jsonl`, but neither the proof
above nor the Lean certificate depends on floating-point optimization or
on trusting those records.

## K39 — S2X is false for \(m=1,q\ge2\)

### Exact statement being refuted

For \(m=1\), let
\[
 \widetilde b=(q+2)\mathbf1_s-q\mathbf1_{t_1}
 -\mathbf1_{t_2}-\mathbf1_{t_3}.
\]
The S2X system asks for an integral carrier \(\widetilde n\) satisfying
\[
\begin{aligned}
 \widetilde n_a&\ge0,&
 \widetilde n_a&\ge n^0_{\mathrm{lo}}(a),&
 \operatorname{div}\widetilde n&=\widetilde b,\\
 \widetilde n_a&\le1 &&\text{if }x_a<d_3,&
 \widetilde n_a&\le2 &&\text{if }d_3\le x_a<d_2+d_3.
\end{aligned} \tag{K39.1}
\]
Arcs of load at least \(d_2+d_3\) are uncapped. K39 asserted that this
system remains feasible throughout the \(m=1,q\ge2\) regime. The following
finite DAG-flow certificate refutes that assertion at \(q=2\).

### Graph, demands, and complete flow

Use the integer-scaled demands
\[
 (d_1,d_2,d_3)=(1800,1650,900).
\]
The source is \(h_0\), the terminals are \(t_1,t_2,t_3\), and the complete
arc set with commodity loads is:

| arc | \(x^1\) | \(x^2\) | \(x^3\) | \(x\) |
|---|---:|---:|---:|---:|
| \(h_0\to h_1\) | 0 | 1639 | 0 | 1639 |
| \(h_1\to h_2\) | 730 | 0 | 0 | 730 |
| \(h_2\to h_3\) | 1800 | 0 | 900 | 2700 |
| \(h_0\to g_{10}\) | 0 | 11 | 897 | 908 |
| \(g_{10}\to b_1\) | 0 | 11 | 897 | 908 |
| \(h_0\to g_{11}\) | 1800 | 0 | 3 | 1803 |
| \(g_{11}\to b_1\) | 1800 | 0 | 3 | 1803 |
| \(b_1\to o_1\) | 1800 | 11 | 736 | 2547 |
| \(o_1\to h_1\) | 1800 | 11 | 736 | 2547 |
| \(b_1\to b_2\) | 0 | 0 | 164 | 164 |
| \(h_1\to g_{20}\) | 0 | 1650 | 3 | 1653 |
| \(g_{20}\to b_2\) | 0 | 1650 | 3 | 1653 |
| \(h_1\to g_{21}\) | 1070 | 0 | 733 | 1803 |
| \(g_{21}\to b_2\) | 1070 | 0 | 733 | 1803 |
| \(b_2\to o_2\) | 1070 | 0 | 900 | 1970 |
| \(o_2\to h_2\) | 1070 | 0 | 900 | 1970 |
| \(b_2\to t_2\) | 0 | 1650 | 0 | 1650 |
| \(h_3\to t_1\) | 1800 | 0 | 0 | 1800 |
| \(h_3\to t_3\) | 0 | 0 | 900 | 900 |

Assign ranks
\[
\begin{array}{c|ccccccccccc}
v&h_0&g_{10},g_{11}&b_1&o_1&h_1&g_{20},g_{21}&b_2&o_2,t_2&
h_2&h_3&t_1,t_3\\ \hline
r(v)&0&1&2&3&4&5&6&7&8&9&10.
\end{array}
\]
Every displayed arc strictly increases rank, so the graph is acyclic.

Every entry in the three flow columns is nonnegative. Direct summation at
all fifteen vertices gives, for \(j=1,2,3\),
\[
 \operatorname{div}x^j(v)=
 \begin{cases}
 d_j,&v=h_0,\\
 -d_j,&v=t_j,\\
 0,&\text{otherwise}.
 \end{cases} \tag{K39.2}
\]
Thus these are valid commodity flows. F02 supplies path decompositions
because the graph is a finite DAG. Lean checks all \(45\) balance
equalities directly in `commodityZ_divergence`.

### Exact chain and window data

The floor-chain parameters are
\[
\begin{aligned}
 m&=\left\lfloor\frac{1650}{900}\right\rfloor=1,&
 c=e_2&=900,\\
 q&=\left\lfloor\frac{1800}{900}\right\rfloor=2,&
 e_1&=1800,\\
 \rho_1&=0,&
 \rho_2&=750.
\end{aligned} \tag{K39.3}
\]

Take
\[
 S=\{b_1,b_2,t_2\}.
\]
The source and \(t_1,t_3\) are outside \(S\), while \(t_2\in S\).
Consequently
\[
 \widetilde b(S)=-1. \tag{K39.4}
\]
The complete arc table gives
\[
\begin{aligned}
 \delta^-(S)
   &=\{g_{10}\to b_1,g_{11}\to b_1,
        g_{20}\to b_2,g_{21}\to b_2\},\\
 \delta^+(S)
   &=\{b_1\to o_1,b_2\to o_2\}. \tag{K39.5}
\end{aligned}
\]

The four entering-window calculations are:

| entering arc | \(x'\) | \(\ell\) | \(n^0_{\mathrm{lo}}\) |
|---|---:|---:|---:|
| \(g_{10}\to b_1\) | 903 | 5 | \(\lceil(903+5-900)/900\rceil=1\) |
| \(g_{11}\to b_1\) | 1803 | 0 | \(\lceil(1803-900)/900\rceil=2\) |
| \(g_{20}\to b_2\) | 903 | 750 | \(\lceil(903+750-900)/900\rceil=1\) |
| \(g_{21}\to b_2\) | 1803 | 0 | \(\lceil(1803-900)/900\rceil=2\) |

For completeness, these values follow directly from
\[
 x'=1800\frac{x^1}{1800}
     +900\frac{x^2}{1650}+x^3,\qquad
 \ell=750\frac{x^2}{1650},
\]
where the latter equality uses \(\rho_1=0\). Therefore
\[
 n^0_{\mathrm{lo}}(\delta^-(S))=1+2+1+2=6. \tag{K39.6}
\]

The two exit loads are
\[
 x_{b_1o_1}=2547,\qquad x_{b_2o_2}=1970.
\]
Both lie in the S2X capped interval because
\[
 900=d_3\le1970,2547<2550=d_2+d_3.
\]
Hence (K39.1) permits at most two units on each exit:
\[
 u(\delta^+(S))=2+2=4. \tag{K39.7}
\]

### Hoffman contradiction

If an S2X carrier existed, summing its divergence over \(S\) would give
\[
 -1=\widetilde b(S)
 =\widetilde n(\delta^+(S))-\widetilde n(\delta^-(S)).
\]
The entering lower bounds imply
\(\widetilde n(\delta^-(S))\ge6\), so this identity requires
\(\widetilde n(\delta^+(S))\ge5\). But the two S2X caps give
\(\widetilde n(\delta^+(S))\le4\), a contradiction. Equivalently, the
literal Hoffman inequality fails:
\[
 \widetilde b(S)+n^0_{\mathrm{lo}}(\delta^-(S))
 =-1+6=5>4=u(\delta^+(S)).
\]
Thus K39 is false.

This certificate does not refute CAP-M1: CAP-M1 does not impose S2X’s
cap on the entire interval up to \(d_2+d_3\). It also does not refute the
separate \(q=1\) S2X theorem proved on paper in Q1, any joint-selection
claim, \(k=3\), or Conjecture 1.

### Formal certificate

[`CapCounterexamples.lean`](CapCounterexamples.lean), namespace
`Msverify.K3.CoreCounterexamples.K39`, verifies:

- the ranked DAG and every commodity balance;
- \(m=1,c=900,q=2,\rho_1=0,\rho_2=750\);
- the exact incoming and outgoing cut arcs;
- both S2X exit classifications;
- the four exact lower counts and their total;
- the absorbed cut supply and exact Hoffman violation; and
- `s2x_infeasible` and the packaged theorem
  `s2x_m1_q_ge_two_claim_is_false`.

The discovery-only summary remains preserved in
`experiments/legacy/results/t1dzig-cert.jsonl`. The formal certificate
uses the smaller \(K=2,E=2\) record, clears its common denominator \(150\),
and no longer depends on the LP solver or the metadata file.

## K41 — exit and re-entry do not force a directed cycle

### Exact statement being refuted

The historical forced-full argument used the implication

> if a directed commodity path exits a vertex set and later re-enters it,
> then those two crossings create a directed cycle.

This implication is false because a vertex set need not be convex in a
topological order. The certificate refutes only that inference; it does
not refute, prove, or otherwise decide the desired forced-full safety
conclusion K44.

### Exact certificate

Use the ranked DAG
\[
 s\xrightarrow{\,a\,}u\xrightarrow{\,b\,}t_2
\]
and the non-convex set
\[
 S=\{s,t_2\}.
\]
The rank function
\[
 r(s)=0,\qquad r(u)=1,\qquad r(t_2)=2
\]
strictly increases on both arcs, so a directed cycle is impossible.
Direct inspection gives
\[
 \delta^+(S)=\{a\},\qquad \delta^-(S)=\{b\}.
\]
The unique directed \(s\)-to-\(t_2\) path is \((a,b)\). It therefore exits
\(S\) on \(a\) and re-enters \(S\) on \(b\), while the displayed strict
ranking proves that the graph remains acyclic. Thus the implication’s
antecedent is true and its conclusion is false.

The same three-vertex graph serves K23, but K41 formalizes the historical
implication itself:
\[
 \bigl(\text{exit and re-entry through }a,b\bigr)
 \Longrightarrow \neg\operatorname{IsRankedDAG}.
\]
Its negation is witnessed by the data above.

### Formal certificate

[`HistoricalCounterexamples.lean`](HistoricalCounterexamples.lean),
namespace `Msverify.K3.CoreCounterexamples.K41`, defines
`ExitAndReentry` and `HistoricalCycleInference`, proves the exact
antecedent in `exact_exit_and_reentry`, and proves
`historical_cycle_inference_is_false`. The latter theorem contains both
the positive ranked-DAG certificate and the literal negation of the
historical implication.

## K42 — the historical \(\pi\)-escape exit count is false

### Exact statement being refuted

In the operative \(m\ge2\) placement, the historical \(\pi\)-escape
argument assumed only
\[
 s\in S,\qquad t_3\notin S,
\]
and that every exit is thin, but concluded
\[
 \frac{d_1+d_2+d_3}{e_3}
 \le |\delta^+(S)|.                                  \tag{K42.1}
\]
The missing hypotheses are \(t_1,t_2\notin S\). When those terminals lie
inside \(S\), their demands need not cross its boundary.

### Graph, demands, and exact flow

Take
\[
 (d_1,d_2,d_3)=(7,5,2).
\]
The graph has vertices \(s,t_1,t_2,u_1,u_2,t_3\) and arcs
\[
 s\to t_1,\quad s\to t_2,\quad
 s\to u_1,\quad s\to u_2,\quad
 u_1\to t_3,\quad u_2\to t_3.
\]
Assign rank zero to \(s\), rank one to \(t_1,t_2,u_1,u_2\), and rank two
to \(t_3\). Every arc increases rank.

The commodity flows are:

| arc | \(x^1\) | \(x^2\) | \(x^3\) | \(x\) |
|---|---:|---:|---:|---:|
| \(s\to t_1\) | 7 | 0 | 0 | 7 |
| \(s\to t_2\) | 0 | 5 | 0 | 5 |
| \(s\to u_1\) | 0 | 0 | 1 | 1 |
| \(s\to u_2\) | 0 | 0 | 1 | 1 |
| \(u_1\to t_3\) | 0 | 0 | 1 | 1 |
| \(u_2\to t_3\) | 0 | 0 | 1 | 1 |

Every column is visibly a nonnegative flow of its stated demand. In
particular, commodity 3 is split equally between the two length-two
paths.

The floor-chain data are
\[
 m=\left\lfloor\frac52\right\rfloor=2,\qquad
 e_2=c=4,\qquad
 q=\left\lfloor\frac74\right\rfloor=1,\qquad
 e_3=2,\qquad \rho_2=1>0.
\]
Thus this is an open-regime \(m=2\) instance.

### Placement-correct boundary calculation

Set
\[
 S=\{s,t_1,t_2\}.
\]
Then
\[
 s,t_1,t_2\in S,\qquad t_3\notin S,
\]
and
\[
 \delta^-(S)=\varnothing,\qquad
 \delta^+(S)=\{s\to u_1,s\to u_2\}.
\]
Both exits have aggregate load \(1<2=d_3=e_3\), so both are thin.
There are exactly two exits and their total outgoing mass is
\[
 x(\delta^+(S))=1+1=2=d_3.                           \tag{K42.2}
\]
This is exactly what conservation predicts: only the terminal outside
\(S\), namely \(t_3\), contributes net crossing demand. By contrast,
the false bound (K42.1) demands
\[
 |\delta^+(S)|\ge\frac{7+5+2}{2}=7,
\]
while the left side is \(2\). This is an exact contradiction.

The example does not show that the desired \(\pi\)-thin-avoidance theorem
K43 is false. It shows only that the old all-three-demand counting proof
cannot establish it in the operative terminal placement.

### Formal certificate

[`HistoricalCounterexamples.lean`](HistoricalCounterexamples.lean),
namespace `Msverify.K3.CoreCounterexamples.K42`, verifies:

- the strict rank function and every commodity divergence equation;
- the open-regime data \(m=2,q=1,e_3=2\);
- all four terminal placements and both cut boundaries;
- the two exact exit loads and their thin classification;
- equation (K42.2) and its strict separation from total demand; and
- the literal negation `historical_pi_escape_count_is_false` of
  `HistoricalPiEscapeCount`.
