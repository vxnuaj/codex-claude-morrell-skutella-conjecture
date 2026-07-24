# Review packet: FINAL-CAP (Theorem FC), m ≥ 2 case — request for adversarial review

*Self-contained. Please attempt to REFUTE the proof below: hunt for a
missing hypothesis, a hidden case split, a wrong crossing identity, a
terminal-placement error (this project's recurring failure mode), or a
counterexample configuration. The claim is believed proved; the standard
is hostile expert review.*

## Setting (complete)

Finite DAG $D=(V,A)$ (parallel arcs allowed), source $s$, terminals
$t_1,t_2,t_3\ne s$ (may coincide with each other), real demands
$d_1\ge d_2\ge d_3>0$ with $d_3\nmid d_2$ over $\mathbb R$. Fixed
commodity decomposition $x=x^1+x^2+x^3$, each $x^i\ge0$ conservative
$s\to t_i$ of value $d_i$. Chain: $e_3=d_3$,
$c=e_2=\lfloor d_2/d_3\rfloor d_3$, $e_1=qc=\lfloor d_1/c\rfloor c$,
$m=c/e_3\in\mathbb Z_{\ge1}$, $\rho_1=d_1-e_1\in[0,c)$,
$\rho_2=d_2-c\in(0,e_3)$. Arcwise: $p_i=x^i/d_i\in[0,1]$,
$x'=e_1p_1+e_2p_2+x^3$,
$\ell=(\rho_2p_2-\rho_1(1-p_1))^+$,
$n^0_{\mathrm{lo}}=\lceil\max(0,x'+\ell-c)/c\rceil$.
Supply $b=(q{+}1)\mathbf 1_s-q\mathbf 1_{t_1}-\mathbf 1_{t_2}$
(note: NO $t_3$ entry). An arc is **thin** iff $x_a<d_3$.
Divergence convention: $\operatorname{div}(f)(v)=f(\delta^+(v))-f(\delta^-(v))$.

**Claim (FC, $m\ge2$).** The system
$\{n\in\mathbb Z^A:\ n\ge n^0_{\mathrm{lo}},\ n_a\le1\text{ on thin arcs},\
\operatorname{div}(n)=b\}$ is feasible.

## Facts used (each with proof sketch; challenge these too)

- (H) Gale–Hoffman: infeasibility gives $S\subseteq V$ with
  $b(S)+n^0_{\mathrm{lo}}(\delta^-(S))>u(\delta^+(S))$; finiteness
  forces all exits thin, $u(\delta^+(S))=k:=|\delta^+(S)|$.
- (AL8b) $m\ge2$, thin $a$ ⟹ $n^0_{\mathrm{lo}}(a)=0$
  [$x'\le x<e_3$, $\ell\le\rho_2p_2<e_3$, so $x'+\ell<2e_3\le c$] —
  so bounds are pointwise consistent.
- (KEY) on $\operatorname{supp}(n^0_{\mathrm{lo}})$:
  $n^0_{\mathrm{lo}}(a)<(x_a-\rho_1p_1(a))/c$
  [$\lceil z\rceil<z+1$ gives $n^0_{\mathrm{lo}}<(x'+\ell)/c$; and
  $x-(x'+\ell)\ge\rho_1p_1$: if $\ell>0$, $x-x'-\ell=\rho_1$ exactly;
  if $\ell=0$, $x-x'=\rho_1p_1+\rho_2p_2\ge\rho_1p_1$]; also
  $x-\rho_1p_1\ge0$ on every arc.
- (F2) crossing identity per commodity; $(TH)$ thin exits:
  $x(\delta^+(S))<k\,d_3$, strict for $k\ge1$.
- $k=0$ (successor-closed $S$): the condition is the L1-undiscounted
  Hoffman condition, separately proved (not under review here; assume).

## The proof under review

Violation: $b(S)+n^0_{\mathrm{lo}}(\delta^-(S))\ge k+1$, all exits thin,
$k\ge1$.

**Case $s\in S$.** Set $o_i:=\mathbf 1[t_i\notin S]$. Then
$b(S)=q\,o_1+o_2=:B_2$, and per-commodity conservation:
$x(\delta^+(S))-x(\delta^-(S))=\sum_{t_i\notin S}d_i
=cB_2+\rho_1o_1+\rho_2o_2+d_3o_3\ge cB_2$.
Sub-case $n^0_{\mathrm{lo}}\equiv0$ on $\delta^-(S)$: violation reads
$B_2\ge k+1$; but $k\,d_3>x(\delta^+(S))\ge cB_2\ge c(k{+}1)>d_3(k{+}1)$
(using $c>d_3$ for $m\ge2$), i.e. $k>k+1$ — contradiction.
Sub-case otherwise: summing (KEY) over $\delta^-(S)$ (off-support terms
dropped; all terms $x-\rho_1p_1\ge0$):
$n^0_{\mathrm{lo}}(\delta^-(S))<x(\delta^-(S))/c$, strictly. Then
$$k+1\le B_2+n^0_{\mathrm{lo}}(\delta^-(S))
<B_2+\frac{x(\delta^+(S))-cB_2}{c}=\frac{x(\delta^+(S))}{c}
<\frac{k\,d_3}{c}=\frac{k}{m}\le k,$$
contradiction.

**Case $s\notin S$.** Set $i_j:=\mathbf 1[t_j\in S]$;
$b(S)=-(q\,i_1+i_2)=:-B_3$. Conservation:
$x(\delta^-(S))-x(\delta^+(S))=\sum_{t_j\in S}d_j
=qc\,i_1+\rho_1i_1+c\,i_2+\rho_2i_2+d_3i_3$, so
$x(\delta^-(S))<k\,d_3+cB_3+\rho_1i_1+\rho_2i_2+d_3i_3$ by (TH).
Sub-case $n^0_{\mathrm{lo}}\equiv0$ on $\delta^-(S)$: violation reads
$-B_3\ge k+1$ — impossible.
Sub-case otherwise: the sharpened (KEY) plus
$p_1(\delta^-(S))\ge i_1$ (conservation of $p_1$, $s\notin S$) give
$$n^0_{\mathrm{lo}}(\delta^-(S))<\frac{x(\delta^-(S))-\rho_1i_1}{c}
<\frac{k}{m}+B_3+\frac{\rho_2i_2+d_3i_3}{c}
\le\frac{k}{m}+B_3+\frac{2}{m}$$
(using $\rho_2<d_3=c/m$, $i_2,i_3\le1$). Violation then yields
$k+1<(k+2)/m\le(k+2)/2\le k+1$ — contradiction. $\square$

## Specific attack surfaces suggested

1. The $b(S)$ values: are the terminal-placement indicator identities
   right when terminals coincide ($t_1=t_2$ etc.) or lie at heads of
   exit arcs? (b sums per-vertex; coincident terminals add.)
2. (KEY)'s sum over $\delta^-(S)$: does dropping off-support terms and
   the $\rho_1p_1$ refinement double-count when an arc is both thin and
   entering? Is $x-\rho_1p_1\ge0$ enough off-support?
3. The $k\ge1$ strictness of (TH) when some exits carry $x_a=0$.
4. Parallel arcs; empty $\delta^-(S)$; $S$ touching $t_3$ only.
5. Whether the $m\ge2$ hypothesis is used anywhere silently beyond
   $c\ge2e_3$ (AL8b) and $c>d_3$, $\rho_2<c/m$.
6. Anything resembling this project's three prior terminal-placement
   errors: a demand total $d_1+d_2+d_3$ crossing a cut that some
   terminal does not actually lie beyond.

## Falsification record (evidence, not proof)

1,110 flows (incl. adversarial corpora), exhaustive exact-arithmetic
enumeration of ALL $2^{|V|}$ cuts per flow, zero violations of the
statement or of any chain inequality; positive control fired 8,464×.
