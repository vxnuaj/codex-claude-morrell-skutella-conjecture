# Stage 3 open faces: exact statements and audit disposition

This note fixes the mathematical statements represented by ledger items
K43--K45 and records why K46 is not a proposition.  Its Lean companion is
[`OpenFaces.lean`](OpenFaces.lean).  That file contains definitions only:
it proves none of K43--K45 and introduces no axiom.

The audit statuses are:

| ID | object | status |
|---|---|---|
| K43 | simultaneous \(\pi\)-thin avoidance for \(m\ge2\) | open |
| K44 | safety of an ordinary thin-capped forced-full arc | open |
| K45 | closure of the native rows under the discretionary triple row | open |
| K46 | historical excursion/backward-mass assertion | obsolete: not formulated |

In particular, this note does not prove \(k=3\), Q1, Q2, joint selection,
or Morell--Skutella Conjecture 1.

## 1. Common data

Fix a finite ranked DAG \(D=(V,A)\), source \(s\), terminals
\(t_1,t_2,t_3\), ordered positive demands
\[
 d_1\ge d_2\ge d_3>0,
\]
and a fractional three-commodity flow
\(x=x^1+x^2+x^3\).  A path decomposition of each \(x^i\) is part of the
hypotheses below.  Use the exact Core notation
\[
 e_3=d_3,\qquad c=e_2=m e_3,\qquad e_1=qc,
\]
\[
 \rho_1=d_1-e_1,\qquad \rho_2=d_2-c,\qquad
 x'=e_1p_1+e_2p_2+x^3,
\]
and
\[
 \ell_a=\max\{\rho_2p_2(a)-\rho_1(1-p_1(a)),0\}.
\]
The open regime is \(0<\rho_2<e_3\).  An arc is *thin* when
\(x_a<d_3\).  For a directed path \(P\), write
\(\chi_P(a)\in\{0,1\}\) for its arc incidence.

The ordinary carrier supply is
\[
 b=(q+1)\mathbf 1_s-q\mathbf 1_{t_1}-\mathbf 1_{t_2}.
\]
The hard ordinary lower window is the integer vector
\(n^{(0)}_{\mathrm{lo}}\) named `undiscountedLower` in Lean.  Its
pointwise arithmetic definition and proved properties are in
[`Definitions.lean`](../../Foundations/Definitions.lean) and
[`WindowAlgebra.lean`](../../Foundations/WindowAlgebra.lean).

## 2. K43: simultaneous \(\pi\)-thin avoidance

Let \(\mathcal P_{\mathrm{thin}}(x)\) be the class of quadruples
\((n,Q,R,\pi)\) satisfying all of the following:

1. \(n\in\mathbb Z_{\ge0}^{A}\),
   \(\operatorname{div}(n)=b\), and
   \(n\ge n^{(0)}_{\mathrm{lo}}\);
2. \(n_a\le1\) on every thin arc \(a\);
3. \(Q:s\to t_1\) and \(R:s\to t_2\) are directed paths with
   \[
   \chi_Q(a)+\chi_R(a)\le n_a\qquad(a\in A);
   \]
4. on every thin arc,
   \[
   \chi_Q(a)+\chi_R(a)\le1;
   \]
5. \(\pi:s\to t_3\) is a directed path and, on every thin arc,
   \[
   \chi_Q(a)+\chi_R(a)+\chi_\pi(a)\le1.       \tag{K43.1}
   \]

The exact open proposition is
\[
\boxed{
  \text{decomposed}(x)\ \wedge\ \text{OpenRegime}\ \wedge\ m\ge2
  \quad\Longrightarrow\quad
  \mathcal P_{\mathrm{thin}}(x)\ne\varnothing .
}                                                     \tag{K43}
\]

This is `K43PiThinAvoidance` in Lean.  Its existential quantifier is
simultaneous: neither a carrier nor \(Q,R\) is fixed before \(\pi\) is
chosen.  Thus K43 does not silently assert the stronger sequential claim
that every output of FINAL-CAP and every subsequent choice of \(Q,R\)
admits a compatible \(\pi\).

K20 and K21 prove that conditions 1--4 can be met.  They do not prove
condition 5.  K42 refutes the old terminal-placement-insensitive exit
count used to argue for condition 5; it does not refute K43.  Conversely,
K43 controls only thin arcs and therefore does not by itself establish
the other joint-selection threshold rows.

## 3. K44: safety of forced-full ordinary carriers

For \(m\ge2\), define the exact admissible class
\[
\mathcal C_x=
\left\{
n\in\mathbb Z_{\ge0}^{A}:
\begin{array}{l}
\operatorname{div}(n)=b,\\
n\ge n^{(0)}_{\mathrm{lo}},\\
n_a\le1\ \text{whenever }x_a<d_3
\end{array}
\right\}.                                             \tag{K44.1}
\]
This is precisely the `ThinCappedCarrier X (lowerSupply … I)` type.
Under the decomposed-flow and \(m\ge2\) hypotheses, K20 proves
\(\mathcal C_x\ne\varnothing\).

An arc \(a\) is *ordinary forced full* when
\[
\operatorname{ForcedFull}_x(a)
\quad:\!\Longleftrightarrow\quad
\mathcal C_x\ne\varnothing
\ \wedge\
(\forall n\in\mathcal C_x,\ n_a=q+1).                  \tag{K44.2}
\]
The explicit nonemptiness clause prevents vacuous forcedness.

The exact open proposition is
\[
\boxed{
  \text{decomposed}(x)\ \wedge\ \text{OpenRegime}\ \wedge\ m\ge2
  \quad\Longrightarrow\quad
  \forall a\in A,\ 
  \operatorname{ForcedFull}_x(a)\Longrightarrow d_2\le x_a .
}                                                     \tag{K44}
\]

This is `K44ForcedFullSafety` in Lean.  It is the ordinary
\(m\ge2\) statement only.  The absorbed \(m=1\) system has a different
supply and carrier architecture and is not silently included.

K41 proves that the historical implication “a selected path exits and
re-enters the witness set, hence the DAG has a directed cycle” is false.
That certificate invalidates the old proof of K44, but it neither proves
nor refutes (K44).  No replacement structural argument or exact
counterexample is presently known.

## 4. K45: discretionary triple closure

Let \(\mathcal T^{-3}(x)\) be the set of tuples
\((n,Q,R,\pi)\) satisfying every native integral T3 row except the
triple row:

1. \(n\in\mathbb Z_{\ge0}^{A}\) and
   \(\operatorname{div}(n)=b\);
2. \(Q:s\to t_1\), \(R:s\to t_2\), and \(\pi:s\to t_3\) are directed
   paths;
3. for every \(a\in A\),
   \[
   x'_a+\ell_a-c
      \le c n_a+e_3\chi_\pi(a);                       \tag{K45.1}
   \]
4. for every \(a\in A\),
   \[
   \chi_Q(a)+\chi_R(a)\le n_a,                         \tag{K45.2}
   \]
   \[
   n_a-\chi_Q(a)-\chi_R(a)\le q-1;                    \tag{K45.3}
   \]
5. the three pair rows hold:
   \[
   x_a<d_2
   \Longrightarrow \chi_Q(a)+\chi_R(a)\le1,           \tag{K45.4}
   \]
   \[
   x_a<d_3
   \Longrightarrow \chi_Q(a)+\chi_\pi(a)\le1,         \tag{K45.5}
   \]
   \[
   x_a<d_2+d_3-d_1
   \Longrightarrow \chi_R(a)+\chi_\pi(a)\le1.         \tag{K45.6}
   \]

Let \(\mathcal T(x)\) impose the same rows and additionally
\[
x_a<d_2+d_3
\Longrightarrow
\chi_Q(a)+\chi_R(a)+\chi_\pi(a)\le2.                  \tag{K45.7}
\]

The exact open closure proposition is
\[
\boxed{
  \text{decomposed}(x)\ \wedge\ \text{OpenRegime}\ \wedge\
  \mathcal T^{-3}(x)\ne\varnothing
  \quad\Longrightarrow\quad
  \mathcal T(x)\ne\varnothing .
}                                                     \tag{K45}
\]

This is `K45DiscretionaryTripleClosure` in Lean.  The output may reselect
all four objects \(n,Q,R,\pi\); K45 does not assert that the triple row
can be added while holding an arbitrary input tuple fixed.  That
distinction prevents an unjustified sequential-choice strengthening.

No proof or exact counterexample is known.  Even a proof of K45 would
close only the triple-row face; it would not establish K43, K44, or the
remaining joint-selection rows.

## 5. K46: retirement of an unformulated mechanism

The historical manuscript displayed
\[
\mathrm{bwd}>
k\!\left(1-\frac{\rho_2}{c}\right)+\frac{e_3}{c}>0.    \tag{K46.hist}
\]
It described `bwd` as a backward or re-entry mass for a reachability cut
whose exits were thin and used by \(Q\) or \(R\).  The archived target
later suggested a family of possible bounds
\[
n(\delta^-(S))\le g(k,m,q,\rho_1,\rho_2).              \tag{K46.target}
\]

Neither display determines a proposition.  In particular, the source
text never fixes:

1. whether the carrier \(n\) is arbitrary, a FINAL-CAP output, or an
   optimizer under a specified tie-breaking rule;
2. how \(Q,R\), and hence the reachability set \(S\), are selected
   jointly with \(n\);
3. the definition of `bwd` and whether it counts carrier multiplicity,
   lower-bound mass, path multiplicity, arcs, or exits;
4. the quantifiers on \(S\), \(k\), and the terminal placements;
5. the exact conclusion that the bound must imply.

Consequently (K46.hist) has no well-defined negation and cannot honestly
be classified as true, false, open, or Lean-formalized.  K46 is therefore
retired as **obsolete (unformulated historical proof mechanism)**.  The
formula and its intended role are preserved here and in
[`PROOF-K3.md`](../../../../archive/failed-proof-attempts/PROOF-K3.md);
no information is deleted.

K46 is not a live prerequisite of K43.  It was one proposed route toward
K43, not a theorem entailed by K43 or required by its statement.  Any
future precise backward-mass conjecture must receive a new ledger item
with complete quantifiers and a falsify-first audit.

## 6. Formalization boundary

[`OpenFaces.lean`](OpenFaces.lean) defines:

- `PiThinAvoidanceData` and `K43PiThinAvoidance`;
- `OrdinaryForcedFullAt` and `K44ForcedFullSafety`;
- `T3WithoutTriple`, `T3TripleSafeSelection`, and
  `K45DiscretionaryTripleClosure`.

These are statement encodings, not proofs.  The file deliberately
contains no theorem asserting any of the three propositions, no
`axiom`, and no `sorry`.  K46 has no Lean proposition because inventing
missing quantifiers during formalization would change the historical
claim rather than audit it.
