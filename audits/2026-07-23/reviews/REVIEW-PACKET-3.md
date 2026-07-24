# Review packet 3: session-3/4 ordered-model chains — adversarial review request

*Self-contained. Attack each item. Setting: $m=1$, $q=1$: $d_3=c$,
$d_2=c+\rho_2$, $d_1=c+\rho_1$, $\rho_1\ge\rho_2>0$, $\rho_1<c$,
$\rho_2<c$. The ordered model: a cut $S$ of a DAG induces (provably —
item 0) an ordered sequence of crossing slots; entering-support slots
("entries") have targets $t\ge1$ with per-slot masses
$(X^1,X^2,X^3)\ge0$, $X^i\le d_i$; entering constraint
$x'+\ell>tc$ with $x'=c(X^1/d_1+X^2/d_2)+X^3$,
$\ell=\max(0,\rho_2X^2/d_2-\rho_1(1-X^1/d_1))$; exits have class
caps $u\in\{1,2\}$ and masses $<c$ (thin) resp. $<2c+\rho_2$ (u=2);
prefix rows per commodity: for $s\notin S$:
$\mathrm{In}_i(\le\tau)\le d_i+\mathrm{Out}_i(<\tau)$ and
$\mathrm{Out}_i(\le\tau)\le\mathrm{In}_i(<\tau)$; for $s\in S$ the
mirrored forms ($\mathrm{In}\le\mathrm{Out}(<)$;
$\mathrm{Out}\le d_i+\mathrm{In}(<)$); conservation per placement;
violation condition $\Sigma t\ge\Sigma u+1-\tilde b(S)$,
$\tilde b(S)=3\cdot\mathbf 1[s\in S]-\#\{i:t_i\in S\}$.

## Item 0 (substrate; previously stated, review the proofs)
(a) PRE: per-path crossing alternation gives the prefix rows.
(b) REL: every Hoffman-violating cut of the cap systems induces a
feasible ordered configuration (each model constraint is a proved
graph fact) — so ordered-infeasibility for all shapes implies cap-
system feasibility.
(c) BUF: $\beta_i(\tau):=d_i\mathbf 1[s\notin S]+\mathrm{Out}_i(\tau)
-\mathrm{In}_i(\tau)\in[0,d_i]$ for all $\tau$, both placements.
(d) GAP: exits strictly between consecutive entries carry mass $\ge$
(sum of the entries' masses through the gap) $-D$, $D=d_1+d_2+d_3$;
per-group versions with $D_{12}$ and $c$.

## Item A (s∈S chains; claimed proved)
With $\kappa_1,\kappa_2$ thin/u2-exit counts, $B=o_1+o_2+o_3$
(outside terminals), $N_A$ = branch-A entries ($\ell>0$), $T_B$ =
units on branch-B entries, $Z$ = total $X^3$ on entries:
- (MASTER) violation $\Rightarrow$
  $c+\Sigma\mathrm{waste}<\kappa_2\rho_2-\rho_1o_1-\rho_2o_2$, where
  $\Sigma\mathrm{waste}\ge\rho_1N_A+\rho_2T_B-(\rho_2/c)Z_B$;
- (CORE) with $Z\le\kappa c$: $c<\#A(3\rho_2-\rho_1)$; hence the
  $s\in S$ side is impossible for $\rho_1\ge3\rho_2$ and for
  all-branch-B configurations;
- (C12) $\rho_1\#A<\kappa_2\rho_2$ (so $\#A<\kappa_2$);
- (C12-V) the $t{=}1$ branch-A coefficient is $\rho_2-\rho_1\le0$
  (t1-A slots never help a violator);
- (corner-kill) $t{=}2$-A $z$-full one-exit-per-slot configurations
  die on the exact demand-outflow term.
Verify each chain's algebra AND hunt for placements/branch patterns
they miss.

## Item B (the killed extremal families; claimed)
1. $(n_3,\kappa_2)$: $n_3$ $t{=}3$-branch-A entries ($z>c-\rho_2$
   each), $\kappa_2$ u2-exits, $B=0$, $s\in S$: claimed killed by:
   single-exit gaps impossible ($z$-refill $\ge c{-}\ldots$ plus
   c12-refill exceed one $B$-budget), two-exit gaps force
   $\kappa_2\ge2n_3$ contradicting $T=3n_3\ge2\kappa_2+1-B$.
2. $t2$-A-$z$-full chains: $cB<N(\rho_2-\rho_1)\le0$.
3. $t2$-B-$z$-full chains: $Nc$ of $z$ cannot return through $N{-}1$
   exits with $X^3\le c$.
Check the arithmetic and whether the families are correctly delimited
(e.g. mixed A/B chains, partial-$z$, interleaved light entries).

## Item C (the open assembly)
The general mixed-multiset assembly is admitted OPEN. Questions:
(a) can you construct a mixed configuration satisfying all of Item A's
chains plus BUF/GAP (i.e. a candidate the mechanism misses)? Exact
arithmetic; sizes beyond 8 slots allowed and encouraged.
(b) is scalar-mass GAP-telescoping provably insufficient (the packet
claims yes) — confirm or refute with your own derivation.
(c) propose (do not assume) the tightest charging scheme you can
verify for the general assembly.

## Falsification record (evidence, not proof)
4.2M+ ordered LPs (all shapes to 8 slots, ferries, both profiles,
all 8+5 placements): zero feasible. 12k+ targeted orderings of the
$(n_3,\kappa_2)$ family to sizes $(8,11)$: all infeasible.
