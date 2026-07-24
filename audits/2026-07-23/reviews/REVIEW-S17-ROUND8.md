# Round-8 adversarial review — MANUSCRIPT §§17.2–17.4

Date: 2026-07-23  
Scope: every paper claim and reproducibility claim in
`proofs/Msverify/K3/Core/Proof.md` §§17.2–17.4.
Method: re-derive the Farkas columns and RHS values from `rows_exact`,
search first for counterexamples, verify every displayed certificate in
`Fraction` arithmetic, and rerun the checked-in gates through `uv`.

This review does **not** prove the Coverage Theorem.  Finite enumeration is
reported only as computational evidence.

## 1. Verdict

The reviewed section was not sound as written.  The review found:

1. **Proposition T1 was false as an iff statement.**  Its RHS formula is
   correct, but its column conditions omitted one positional condition.
2. **The proof and certificate named in Position Lemma S4 were false.**
   The conclusion is repairable with a different, already available
   best-mode suffix window.
3. **The split-cost iff was false for the master-span/thread certificate.**
   The exact split law is much smaller and agrees with the section's later
   observation that an alternating one-exit pattern is neutral.
4. **The checked-in length-7 gate did not reproduce the claimed zero count.**
   It omitted the master-span template that §17.4 counted as part of the
   final arsenal.  The first uncovered words have exact master-span
   certificates; they are template-implementation gaps, not feasible
   ordered configurations.
5. **The statistics hunt used an invalid lower bound**
   \(N_3^{\rm in}\ge N_3-1\).  P4/S4 permit one target-3 anchor on each
   boundary, and the chosen span can exclude more without an explicit
   positional argument.  The hunt is now conservative: it assigns zero
   \(N_3^{\rm in}\)-credit.
6. **The “one unified window family” wording was too strong.**  T1 requires
   a base window plus an incremental thread, and T3 uses conservation
   equalities.  Both are valid templates, but neither is literally a
   single choice from the family defined in §17.3.

After the repairs below:

- T0, corrected T1, original single-anchor T2, generalized T2′ column
  algebra, T3, T4/T4′, T5, and windowed T0 are **proved on paper
  (internally audited; pending external review)**.
- P4, repaired S4, the explicit master-span criterion, the boundary
  implication, and the corrected multi-thread split law are **proved on
  paper (internally audited; pending external review)**.
- The all-length Coverage Theorem remains **Open**.
- “The remaining words concentrate their target-3 anchors inside the
  span” remains only a **heuristic**; it is not a proved reduction.

## 2. Exact defect D1 — Proposition T1 missed an exit column

Use the manuscript's notation and assume the thread is active and there is
at least one ferry.  Besides its printed conditions C1 and C2, column
validity requires

\[
\tag{C3}
\text{there is no exit }e\text{ with }e_1<e<f^-.
\]

Indeed, the group-3 coefficient of such an exit is

\[
 c-c-\rho_2=-\rho_2:
\]

the skeleton exit row and terminal prefix cancel, the terminal thread
prefix contributes \(-\rho_2\), and the exit receives no \(B_3\) repair
because it precedes the first ferry.  The first exit receives the
\(+\rho_2\) out-prefix interface, and exits strictly between \(f^-\) and
\(f^+\) receive \(B_3\)-boxes; the omitted interval receives neither.

### Exact counterexample

\[
W=\texttt{E3A X2 X2 E2B E3A},\qquad
(c,\rho_1,\rho_2)=(12,11,6).
\]

Here \(T=8=\sum u+4\), \(N_A=2\), \(T_F=2\), \(k_m=2\), and \(I=0\).
C1 and C2 hold, and the printed RHS test holds:

\[
6(2+0+2-2)=12<12+11=23.
\]

Nevertheless the second exit has exact group-3 coefficient \(-6\).
The assignment has \(\lambda^Tb=-132\), but is not a Farkas certificate
because of that negative column.

### Corrected proposition

In the active-thread, nonempty-ferry scope, the T1 assignment is a valid
certificate iff C1, C2, C3, and

\[
\rho_2(k_m+I+2-T_F)
<
c+\rho_1(N_A-1)+cs
\tag{T1-RHS}
\]

hold, where \(s=T-\sum u-4\).  The displayed RHS formula in the
manuscript was correct and is unchanged.  If the thread is off, or if
there is no ferry, the assignment is the T0 skeleton and must use T0's
RHS criterion instead.

The manuscript's \(N_A\le1\) consequence survives only after adding C3.
The old generated family happened to alternate each ferry group with a
single preceding exit, so it never exercised the missing interval.

## 3. Exact defect D2 — S4 used the wrong suffix modes

The all-\(d_2\) T2′ assignment charges every suffix anchor

\[
G:=c(2\rho_2-\rho_1)+\rho_2^2.
\]

It is therefore not true that suffix target mass at least four alone
makes that assignment negative when several target-1 or target-2 anchors
occur.

### Exact counterexample to the named certificate

\[
W=\texttt{E3A E3A X2 E1A E1A E1A E1A},\qquad
(c,\rho_1,\rho_2)=(12,11,11).
\]

The word is violating and its post-last-exit target mass is \(4\).
The all-\(d_2\) T2′ assignment has exact RHS

\[
\lambda^Tb=736>0.
\]

Thus the stated S4 proof and the statement “T2′-covered” were false.

### Repaired S4

Use a \(d_2\)-frame suffix window with the best anchor mode:

- target-1 and target-2 anchors use weight \(c\);
- target-3 anchors use weight \(d_2\) and a \(\rho_2B_{12}\)-box;
- ferries use weight \(d_2\).

For the counterexample this gives the exact certificate
\(\lambda^Tb=-276\).

For a general suffix, let \(n_t\) count branch-A target-\(t\) entries
and let \(W\) be total suffix target mass.  Its exact RHS is

\[
\begin{aligned}
R={}&c(D_{12}+d_2)-cd_2W\\
 &+n_1c(\rho_2-\rho_1)
  +n_2c(2\rho_2-\rho_1)
  +n_3\bigl(c(2\rho_2-\rho_1)+\rho_2^2\bigr).
\end{aligned}
\tag{S4-RHS}
\]

Set \(a=\rho_1/c\) and \(b=\rho_2/c\), so
\(0<b\le a<1\).  The minimum normalized credits for entries of target
1, 2, and 3 are

\[
g_1=1+b,\quad
g_2=2+\min(a,2b),\quad
g_3=3+a+b-b^2,
\]

while the fixed window cost is \(3+a+2b\).  Every inclusion-minimal
target multiset of mass at least four is one of

\[
1111,\quad211,\quad22,\quad31,\quad32,\quad33.
\]

The credit minus the fixed cost in these six cases is respectively

\[
\begin{array}{c|c}
1111&1+2b-a\\
211&1+\min(a,2b)-a\\
22&1+2\min(a,2b)-a-2b\\
31&1-b^2\\
32&2-b-b^2+\min(a,2b)\\
33&3+a-2b^2 .
\end{array}
\]

Every entry is strictly positive under \(0<b\le a<1\); in the `22`
line, split into \(a\le2b\) and \(a>2b\).  Adding further entries only
adds positive credit.  Hence \(R<0\) for every suffix target mass
\(W\ge4\).

Therefore the **conclusion** “post-last-exit target mass is at most
three in a hard word” survives, but its certificate and proof have
changed.

## 4. P4 — sound conclusion, rewritten proof

T4 uses \(c\)-mode on anchors and \(d_2\)-mode on ferries.  Its exact
RHS has the same fixed cost as (S4-RHS), with target-3 normalized credit
\(g_3=3+a\) instead.  The same six inclusion-minimal target multisets
give strict positive surplus; the only changed lines are

\[
31:\ 1-b,\qquad
32:\ 2-2b+\min(a,2b),\qquad
33:\ 3+a-2b.
\]

They are positive because \(b<1\).  Thus P4 is sound.  The former
three-category sentence did not explicitly enumerate three- and
four-anchor compositions; the calculation above closes them.

## 5. The exact master-span certificate

The reviewed text gave the RHS criterion but not a checkable assignment.
Here is the precise certificate.

Start with the full-word T0 certificate.  Choose a block
\(J=[a,b]\) such that:

- \(a=0\), or \(a-1\) is an exit;
- \(b\) is a positive entry;
- every positive ferry entry lies in \(J\).

Add a \(\rho_2\)-incremental block:

- \(+\rho_2\) on every enclosed EB2 ferry row;
- \(+\rho_2\) on every enclosed target-3 EA row and its \(B_{12}\)-box;
- \(+\rho_2\) on the \(B_3\)-box of every enclosed exit;
- \(+\rho_2\) on \(P^3_i@b\), and, if \(a>0\), on
  \(P^3_o@{a-1}\).

Let \(I_J\) be the number of exits in \(J\), \(T_F\) the target mass
of all ferries, and \(N_{3,J}\) the number of target-3 anchors in \(J\).

### Column proof

The T0 columns are nonnegative.  In the incremental block:

- its paired prefix rows contribute \(+\rho_2\) to entries in \(J\)
  and \(-\rho_2\) to exits in \(J\), cancelling outside \(J\);
- a ferry upgrade contributes
  \(-\rho_2c/d_2\) to its group-12 column, exactly consuming T0's
  \(c\rho_2/d_2\) ferry slack, and contributes \(-\rho_2\) to group 3;
- a target-3 upgrade contributes \(-\rho_2\) to both columns; its
  \(B_{12}\)-box repairs group 12 and the prefix block repairs group 3;
- each enclosed exit's \(B_3\)-box repairs the prefix block's
  \(-\rho_2\) exit coefficient;
- unupgraded enclosed entries retain \(+\rho_2\) slack.

Thus every column is nonnegative for every in-regime parameter value.

### RHS

Relative to T0, the block contributes, after division by \(c\),

\[
\rho_2(1+I_J-T_F)
-N_{3,J}\frac{\rho_2(c-\rho_2)}c.
\]

Consequently the assignment is a valid exact certificate iff

\[
\rho_2(k_m+I_J+2)
<
c+cs+\rho_1(N_A-1)+\rho_2T_F
+N_{3,J}\frac{\rho_2(c-\rho_2)}c.
\tag{M}
\]

This is the manuscript's formula with all objects now defined.  Choosing
the block from the interface immediately preceding the first ferry to
the last ferry reproduces the extremal-family criterion
\(2\rho_2<c+\rho_1\).  Other endpoints may include profitable target-3
anchors.

## 6. Boundary coincidence — sound after the M repair

Assume the word has at least one ferry and every all-ferry master span
fails (M).  Dropping the nonnegative
target-3 credit and using \(I_J\le k_t+k_m=:k\) gives

\[
\rho_2(k_m+k+2)
\ge c+cs+\rho_1(N_A-1)+\rho_2T_F.
\]

The violation equality is

\[
T_A+T_F=k_t+2k_m+4+s.
\]

Since \(k_m+k=k_t+2k_m\), substitution and cancellation of
\(\rho_2T_F\) yield

\[
\rho_2T_A
\ge c+2\rho_2-\rho_1+\rho_1N_A+s(c+\rho_2).
\]

Using \(T_A\le3N_A\) and dropping the last nonnegative term gives

\[
N_A(3\rho_2-\rho_1)
\ge c+2\rho_2-\rho_1.
\]

Thus the displayed boundary implication is correct.  It does **not**
by itself prove that many target-3 anchors lie inside the chosen span.

## 7. Exact defect D3 — the split-cost law

Consider one incremental block and two consecutive upgraded entries
separated by a gap of \(g\ge1\) exits and no other upgraded entry.
Split the block after the left upgraded entry and restart it after the
last gap exit.

All entry upgrades are unchanged.  Relative to the one-block
assignment:

- the split removes \(g\) \(B_3\)-boxes, saving \(gc\rho_2\);
- it introduces one additional \(P^3_i\) interface, costing
  \(c\rho_2\);
- the new \(P^3_o\) interface has RHS zero.

Therefore

\[
R_{\rm split}-R_{\rm one}=c\rho_2(1-g).
\tag{SPLIT}
\]

The split is neutral for \(g=1\) and strictly improves the RHS for
\(g\ge2\).  This agrees with the later `[f X f X f]` observation.
The printed condition

\[
\rho_2g>3c+\rho_1+2\rho_2
\]

corresponds to duplicating an entire \(d_2\)-frame base, not to splitting
the master-span thread, and is not an iff for the certificate being used.

### Exact counterexample

\[
\begin{aligned}
W={}&\texttt{X2 E1B X2 X2 E2B E1A E3A E3A},\\
(c,\rho_1,\rho_2)={}&(5,3,3).
\end{aligned}
\]

Here \(g=2\), so the printed test says the split does not pay:
\(6<24\).  T0 and the one-span assignment both have exact RHS \(+5\).
The two-thread assignment has exact RHS \(-10\), hence is a valid
certificate.  The change is \(-15=c\rho_2(1-2)\).

Multiple disjoint incremental blocks are mutually column-transparent by
the same interface calculation.  Their column identities are now proved;
the unresolved content is their global RHS/coverage analysis.

## 8. Unified-family scope correction

The single-window family in §17.3 is column-valid.  For a window
\([a,b]\), frame \(\delta\in\{c,d_2\}\), entry weight
\(w_j\in\{c,d_2\}\), and the printed box repairs, its exact RHS is

\[
\begin{aligned}
R={}&cD_{12}+\delta c\\
&+\sum_{\text{A entries }j}
 \left[-w_j(t_jc+\rho_1)
       +(w_j-c)^+D_{12}+(w_j-\delta)^+c\right]\\
&+\sum_{\text{B entries }j}
 \left[-w_jt_jc+(w_j-\delta)^+c\right]\\
&+\sum_{\text{exits }j}
 \left[cB_j+(\delta-c)^+c\right].
\end{aligned}
\tag{WINDOW-RHS}
\]

The six printed column identities are correct.  T0, T2′, T4/T4′, T5,
and windowed T0 are choices from this family.  Threaded T1 and (M)
are instead T0 plus one incremental block.  T3 uses conservation
equalities.  The gate may use all of them, but they are not literally
one single-window family.

## 9. Computational reproduction and controls

The independent review harness is `audits/2026-07-23/verification/review_s17.py`.
At maximum word length five and five parameter points it obtained:

- 18,175 active-thread T1 cases: the printed criterion has mismatches;
  corrected C1/C2/C3/(T1-RHS) has zero;
- 19,400 P4 certificates and 38,800 repaired-S4 certificates: zero
  failures;
- 80,505 explicit master spans: zero RHS-formula mismatches and zero
  column/sign mismatches;
- 8,015 positive controls where deleting a required \(B_3\)-repair
  breaks the certificate.

These are computational checks of the paper identities, not proofs of
an all-length coverage claim.

Reproduced unchanged:

- `dual_verify.py`: 1,144 passes, zero failures;
- `dual_verify2.py`: coverage
  `t1=2288, t2=18, both=46, neither=0`;
- checked-in length-6 gate: 179,729 words \(\times4\) parameter points,
  zero uncovered.

The original checked-in length-7 result and its repaired rerun are
recorded in §10.

## 10. Length-7 gate record

At the pre-review `dichotomy_gate.py` state, the exact run checked
1,582,030 violating words at four parameter points and left **four**
uncovered pairs, all at \((12,11,11)\):

1. `E2A E1B X2 E1B E1B X2 E3A`;
2. `E3A X2 E2A X2 E1B E1B E1B`;
3. `E1B E2A X2 E1B E1B X2 E3A`;
4. `E1B E1B E1B X2 E2A X2 E3A`.

The float LP triage gave negative margins
\(-0.11321,-1.23077,-0.11321,-1.23077\), respectively.  More
decisively, the explicit master-span family gives exact Farkas RHS
\(-12,-12,-12,-144\) (the second word also has a \(-144\) choice).
Thus these are certificate-implementation omissions, not feasible words.

The checked-in gate had not implemented (M), although §17.4 counted it
in the “final arsenal.”  `master_weights_all` has now been added.  The
full repaired length-7 rerun was used as the completion gate.

**Repaired gate result:** 1,582,030 violating words through length
seven, each tested at four parameter points; **zero uncovered**.  Every
accepted certificate was checked in exact `Fraction` arithmetic.  This
is computational evidence at certificate grade, not a proof of the
all-length Coverage Theorem.

## 11. Downstream status audit

The following downstream statements survive:

- exact finite certificates already accepted by `check_farkas`;
- the length-6 zero-uncovered gate;
- the repaired length-7 zero-uncovered gate, after adding (M);
- P4's conclusion;
- S4's boundary-mass conclusion, using the repaired best-mode window;
- the exact master-span RHS criterion, after supplying its assignment;
- the algebraic CORE′ boundary implication.

The following statements are withdrawn or demoted:

- original Proposition T1 iff: **False**; replaced by C1/C2/C3;
- “S4 is T2′-covered”: **False**; replaced by best-mode suffix coverage;
- original split-cost iff: **False**; replaced by (SPLIT);
- `coverage_hunt.py` as an exclusion tool: **Obsolete** (it lacks C3);
- \(N_3^{\rm in}\ge N_3-1\): **False / withdrawn**;
- “all hard words are localized to many in-span target-3 anchors”:
  **Heuristic**;
- the all-length Coverage Theorem: **Open**.

No defect found here refutes the two-ledger frame, Lemma OM, JS, the
\(k=3\) conjecture, or Conjecture 1.  The defects concern proof
statements and the completeness/reproducibility of the certificate
arsenal.
