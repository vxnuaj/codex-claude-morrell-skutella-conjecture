# Review packet 2: capped-carrier theorems (session 3) — request for adversarial review

*Self-contained; do not consult other project files. Attempt to REFUTE
each result: missing hypotheses, hidden case splits, wrong crossing
identities, terminal-placement errors. Three items; review each
separately.*

## Common setting

Finite DAG $D=(V,A)$ (parallel arcs allowed), source $s$, terminals
$t_1,t_2,t_3\ne s$, demands $d_1\ge d_2\ge d_3>0$, $d_3\nmid d_2$ over
$\mathbb R$. Fixed decomposition $x=x^1+x^2+x^3$ ($x^i\ge0$ conservative
$s\to t_i$, value $d_i$). Chain: $e_3=d_3$,
$c=\lfloor d_2/d_3\rfloor d_3$, $e_1=qc=\lfloor d_1/c\rfloor c$
($q\ge1$), $m=c/e_3\ge1$, $\rho_1=d_1-e_1\in[0,c)$,
$\rho_2=d_2-c\in(0,e_3)$. Arcwise: $p_i=x^i/d_i\in[0,1]$,
$x'=e_1p_1+cp_2+x^3$, $\ell=(\rho_2p_2-\rho_1(1-p_1))^+$,
$n^0_{\mathrm{lo}}=\lceil\max(0,x'+\ell-c)/c\rceil$. Classes by load:
**thin** $x_a<d_3$; **mid** $d_3\le x_a<d_2$; **fat-low**
$d_2\le x_a<d_2+d_3$. Supplies: $b=(q{+}1)\mathbf 1_s-q\mathbf 1_{t_1}
-\mathbf 1_{t_2}$; $\tilde b=b+\mathbf 1_s-\mathbf 1_{t_3}$.
Divergence = out − in. Gale–Hoffman (integral): infeasibility of
$\{lo\le n\le u,\operatorname{div} n=b\}$ yields $S$ with
$b(S)+lo(\delta^-(S))>u(\delta^+(S))$.
Available facts (may be assumed; previously reviewed SOUND):
(KEY) on $\operatorname{supp}(n^0_{\mathrm{lo}})$:
$n^0_{\mathrm{lo}}<(x-\rho_1p_1)/c$, and $x-\rho_1p_1\ge0$ everywhere;
per-commodity conservation across any $S$; for $m\ge2$ thin arcs have
$n^0_{\mathrm{lo}}=0$; for $m=1$ thin arcs have
$n^0_{\mathrm{lo}}\le1$; mid and fat-low arcs have
$n^0_{\mathrm{lo}}\le1$ resp. $\le2$ ($x'+\ell\le x$).

## Item 1 — Theorem V1Q2 ($m\ge2$, $q\ge2$)

**Claim.** For $m\ge2$, $q\ge2$:
$\{n\ge n^0_{\mathrm{lo}},\ n\le1$ thin$,\ n\le q$ mid$,\
\operatorname{div}(n)=b\}$ is feasible.

*Proof to attack.* Violating $S$ has exits thin ($u{=}1$, $k_t$) or mid
($u{=}q$, $k_m$): $b(S)+n^0_{\mathrm{lo}}(\delta^-(S))\ge k_t+qk_m+1$;
exit mass $x(\delta^+(S))<k_td_3+k_md_2$.
Case $s\in S$ ($o_i=\mathbf 1[t_i\notin S]$, $B_2=qo_1+o_2$):
conservation $x(\delta^+)-x(\delta^-)=\sum_{t_i\notin S}d_i\ge cB_2$.
If $n^0_{\mathrm{lo}}\equiv0$ on $\delta^-(S)$: $B_2\ge k_t+qk_m+1$ and
$cB_2\le x(\delta^+)<k_td_3+k_md_2$ give
$c(k_t{+}qk_m{+}1)<k_tc+k_m(c{+}\rho_2)$, i.e.
$(q{-}1)k_m+1<k_m\rho_2/c<k_m$ — impossible for $q\ge2$ (and $k_m=0$
gives $1<0$). Else, summing (KEY):
$k_t+qk_m+1<B_2+x(\delta^-)/c\le x(\delta^+)/c<k_t/m+k_m(1{+}\rho_2/c)$,
so $(q{-}1)k_m+1<k_m\rho_2/c+k_t(1/m-1)\le k_m/m\le k_m/2$ — impossible
for $q\ge2$.
Case $s\notin S$ ($i_j$, $B_3=qi_1+i_2$): sharpened (KEY) with
$p_1(\delta^-)\ge i_1$ and conservation
$x(\delta^-)<k_td_3+k_md_2+cB_3+\rho_1i_1+\rho_2i_2+d_3i_3$:
$k_t+qk_m+1<k_t/m+k_m(1{+}\rho_2/c)+(\rho_2i_2{+}d_3i_3)/c$, whence
$(q{-}1)k_m+1<(k_m{+}2)/m\le(k_m{+}2)/2$ — impossible for $q\ge2$.
($k=0$ successor-closed cuts: previously proved L1-undiscounted.)

## Item 2 — Theorem CAP-M1 ($m=1$, any $q\ge1$)

**Claim.** For $m=1$:
$\{\tilde n\ge n^0_{\mathrm{lo}},\ \tilde n\le1$ thin$,\ \tilde n\le
q{+}1$ mid$,\ \operatorname{div}(\tilde n)=\tilde b\}$ is feasible.

*Proof to attack.* Violation: $\tilde b(S)+\Sigma\ge k_t+(q{+}1)k_m+1$
($\Sigma:=n^0_{\mathrm{lo}}(\delta^-(S))$). Case $s\in S$
($B=qo_1+o_2+o_3$; $d_3=c$): conservation
$x(\delta^+)-x(\delta^-)=cB+\rho_1o_1+\rho_2o_2\ge cB$; exits
$x(\delta^+)<k_tc+k_m(c{+}\rho_2)$. Zero-sub-case:
$B\ge k_t+(q{+}1)k_m+1$ and $cB\le x(\delta^+)$ give
$qk_m+1<k_m\rho_2/c<k_m$: impossible ($q\ge1$; $k_m=0$: $1<0$).
Else: $k_t+(q{+}1)k_m+1<B+(x(\delta^+)-cB)/c=x(\delta^+)/c
<k_t+k_m(1{+}\rho_2/c)$: same contradiction.
Case $s\notin S$ ($B'=qi_1+i_2+i_3$): zero-sub-case: $-B'\ge1$
impossible. Else sharpened (KEY) + $p_1(\delta^-)\ge i_1$ +
conservation: $k_t+(q{+}1)k_m+1<k_t+k_m(1{+}\rho_2/c)+\rho_2i_2/c$,
so $qk_m+1<(k_m{+}i_2)\rho_2/c<k_m+1$: forces $qk_m<k_m$ — impossible
for $k_m\ge1$; $k_m=0$: $1<\rho_2/c<1$ — impossible.

## Item 3 — S2X partial chains ($m=1$, $q=1$; label: Partially proved)

**Claim under construction.** For $m=1$, $q=1$ (note: then
$\rho_1\ge\rho_2$, since $d_1\ge d_2$ gives $c+\rho_1\ge c+\rho_2$):
$\{\tilde n\ge n^0_{\mathrm{lo}},\ \tilde n\le1$ thin$,\ \tilde n\le2$
on mid∪fat-low$,\ \operatorname{div}=\tilde b\}$ is feasible.
The derived chains (REVIEW: verify these; the $s\notin S$, $\ell>0$
branch is admitted OPEN):
- Per entering-support arc, with $z:=x^3_a\le d_3=c$ and $t:=$ its
  $n^0_{\mathrm{lo}}$-value: $p_1(a)+p_2(a)\ge(x'_a-z)/c>(tc-\ell_a-z)/c$,
  so for $\ell_a=0$: $x_a\ge ct+\rho_2(tc-z)/c$ (uses $\rho_1\ge\rho_2$);
  for $\ell_a>0$: $x_a=x'_a+\ell_a+\rho_1>ct+\rho_1\ge ct+\rho_2$, but
  the $z$-telescoped form degrades by up to $\ell_a(1+\rho_2/c)$.
- $z$-budget: $\sum_{\delta^-(S)}x^3\le\sum_{\delta^+(S)}x^3
  +c\,\mathbf 1[t_3\in S]$, and $x^3\le d_3$ per arc bounds the exit
  side by $c\cdot|\delta^+(S)|$.
- Case $s\in S$, all terminals inside ($B=0$): mass
  $\ge c\Sigma t+\rho_2(c\Sigma t-Z)/c$ with $\Sigma t\ge k_t+2k_m+2k_f+1$
  and $Z\le c(k_t{+}k_m{+}k_f)$ against exit mass
  $<k_tc+k_m(c{+}\rho_2)+k_f(2c{+}\rho_2)$ yields $c+\rho_2<0$ —
  contradiction. All-outside ($B=3$): analogous with exact demand
  identity, residual $c(k_m{+}1)+\rho_1-\rho_2\ge c>0$ — contradiction.
- ADMITTED GAP: $s\notin S$ with $\ell>0$ entering arcs; candidate
  control $\sum\ell\le\rho_2(i_2+p_2(\delta^+))$ unproven to suffice.

Questions for the reviewer on Item 3: (a) are the two closed cases
correct? (b) does the $z$-telescope double-count anything when an arc
is simultaneously entering-support and $x^3$-rich? (c) can you refute
the full claim (a configuration the falsifier family might miss:
fat-exit zigzags were tried; s∉S-shaped cuts were NOT yet)?

## Falsification record (evidence, not proof)

V1Q2/CAP-M1: t1cap.py — 588 flows, exhaustive exact cuts, 0
violations, controls fired. CAP-M1 additionally: zigzag adversary
attack (in progress at packet time). S2X: fat-exit zigzag attack
across m=1 both q-regimes: 0 violations. NEG-V1 context (why caps at
$q$ fail for $m\ge2,q=1$): exact certificates exist; separate
verification stream.
