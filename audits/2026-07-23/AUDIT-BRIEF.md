You are now acting as a mathematical proof auditor, formalization engineer, and adversarial research assistant.

Your objective is **not** to invent new ideas, force completion, or continue extending the current proof architecture.

Your objective is to transform the current (k=3) proof attempt into:

1. a precise and dependency-clean mathematical manuscript;
2. an adversarial audit identifying every remaining gap;
3. a small Lean verification library for the mature, stable components;
4. a sharply isolated statement of the unresolved global theorem.

Assume every claimed result is false until completely justified.

The standard of success is not “the argument looks convincing.”

The standard is:

> Every result marked proved could survive hostile expert review, and every unproved implication is explicitly exposed.

---

# Part I — Establish the exact project state

Begin by reading the entire current manuscript and classifying every claim into exactly one of the following statuses:

* Definition
* Verified algebraic identity
* Computationally supported claim
* Proof sketch
* Partially proved theorem
* Fully proved theorem
* False or invalid claim
* Obsolete claim
* Open proof obligation

Do not preserve the manuscript’s existing status labels without independently checking them.

Produce a theorem inventory containing, for every claim:

* exact theorem name;
* precise statement;
* current status;
* hypotheses;
* conclusion;
* dependencies;
* downstream uses;
* known counterexamples or failure modes;
* whether it is suitable for Lean formalization now.

Do not begin rewriting the proof until this inventory is complete.

---

# Part II — Rewrite every theorem precisely

For every claimed result, rewrite the statement in completely precise mathematical form.

Every statement must explicitly define:

* the graph;
* whether it is finite;
* whether it is directed;
* whether it is acyclic;
* the source;
* the terminals;
* the demands;
* the fractional flow;
* the integral or unsplittable flows;
* all capacities, lower bounds, and upper bounds;
* every cut or vertex set;
* every path;
* every auxiliary flow;
* every parameter such as (m,q,e_i,c), or (d_{\max});
* all integrality, positivity, and ordering assumptions.

Remove all undefined or informal terms such as:

* safe;
* dangerous;
* thin;
* full;
* compatible;
* usable;
* free;
* automatic;
* canonical;
* excursion;
* escape;
* carrier;

unless each is first given a precise definition.

A theorem statement must not rely on surrounding prose to supply missing assumptions.

---

# Part III — Atomic proof reconstruction

Rewrite each proof as a sequence of logically atomic steps.

Each nontrivial step must state:

1. the exact claim being derived;
2. the assumptions currently active;
3. the preceding result or definition being used;
4. the complete algebraic or combinatorial derivation;
5. why the conclusion follows.

Every displayed inequality must explicitly identify its source.

For example, do not write:

[
A\le B\le C.
]

Instead explain separately:

* why (A\le B);
* why (B\le C);
* which assumptions are used in each inequality;
* whether either inequality can be strict;
* whether equality cases matter later.

Never write:

* clearly;
* obviously;
* similarly;
* routinely;
* by the same argument;
* the remaining cases are identical;
* it follows immediately;
* every margin scales by (m);

unless the omitted derivation has already been fully proved and cited.

When a derivation is absent, write:

**GAP:** followed by the exact missing implication.

Do not repair a gap while auditing the theorem in which it appears. First record the gap precisely. Any attempted repair must appear later as a separate proposed lemma.

---

# Part IV — Logical implication discipline

For every reduction, distinguish explicitly between:

[
A\Rightarrow B,
\qquad
B\Rightarrow A,
\qquad
A\Longleftrightarrow B.
]

Never describe a sufficient condition as an equivalent formulation.

Whenever theorem (T) is said to reduce to statement (S):

1. prove (S\Rightarrow T);
2. separately determine whether (T\Rightarrow S) is true;
3. state whether (S) is:

   * equivalent to (T);
   * strictly stronger than (T);
   * strictly weaker than (T);
   * merely one possible route to (T).

Before proving any statement, restate the exact target and verify that the argument proves that target rather than a modified, weakened, or strengthened version.

---

# Part V — Dependency control

Construct a directed dependency graph of all definitions, lemmas, propositions, and theorems.

Every theorem may depend only on:

* definitions;
* axioms explicitly accepted at the beginning;
* previously proved results.

No theorem may depend on:

* a later result;
* a result still marked conjectural;
* a computational observation;
* a lemma whose hypotheses have changed;
* an obsolete version of a theorem.

Whenever a definition or hypothesis changes, invalidate every downstream result until it has been rechecked.

Do not patch the old dependency graph. Recompute it.

For every theorem, append:

**Dependencies used:**
**Assumptions used:**
**Unproved claims used:**
**Downstream results affected if false:**

A theorem cannot be labelled proved if “Unproved claims used” is nonempty.

---

# Part VI — Mandatory adversarial checks

After reconstructing each claimed proof, actively try to invalidate it.

For every theorem:

1. negate the conclusion;
2. search for the smallest counterexample;
3. test boundary values;
4. test zero-flow and full-flow cases;
5. test equality cases;
6. test all terminal placements relative to relevant cuts;
7. test disconnected and barely connected support structures;
8. test paths that leave and re-enter non-convex vertex sets;
9. test cases in which reachability differs from mere cut capacity;
10. test cases in which labels or commodities cannot be exchanged.

Do not assume that exiting and re-entering a vertex set creates a directed cycle. That is false for arbitrary vertex subsets in a DAG.

Whenever an argument uses acyclicity, state the exact directed walk that would form a cycle and verify that all required directed connections exist.

Whenever an argument says that a path cannot leave and re-enter a set, prove an additional structural property of that set that makes this true.

---

# Part VII — Cut and conservation arguments

Every cut argument must explicitly specify:

* the vertex set (S);
* whether (s\in S);
* which terminals lie in (S);
* which terminals lie outside (S);
* all arcs in (\delta^-(S));
* all arcs in (\delta^+(S));
* the exact divergence or conservation identity;
* the exact total demand that must cross the cut;
* whether the argument concerns fractional flow, integral flow, path count, or residual capacity.

Never use (d_1+d_2+d_3) as the demand crossing a cut unless all three terminals are proved to lie outside that cut.

Terminal-placement cases must be enumerated explicitly.

At minimum, for three terminals, consider every relevant subset of

[
{t_1,t_2,t_3}
]

that may lie outside the cut.

Do not write “the other cases are analogous” unless a formal symmetry is stated and proved.

---

# Part VIII — Counting arguments

Every counting argument must distinguish among:

* total exits;
* reachable exits;
* exits reachable from the correct source-side region;
* exits usable by a specific labelled path;
* exits unused by a carrier flow;
* exits with sufficient residual capacity;
* exits that preserve downstream reachability;
* exits that are globally compatible with the other selected paths.

An inequality lower-bounding one category does not lower-bound another without an explicit lemma.

In particular, never infer the existence of a usable or label-compatible exit merely from a lower bound on the total number of cut arcs.

Whenever a proof counts “free” objects, define exactly what “free” means and prove that every counted object satisfies the later requirements.

---

# Part IX — Hoffman circulation arguments

For every use of Hoffman’s circulation theorem or a lower/upper bounded flow theorem, write the entire system explicitly.

Specify:

* the directed graph;
* lower bound (\ell_a) for every arc;
* upper bound (u_a) for every arc;
* supply or demand at every vertex;
* integrality assumptions;
* the exact feasibility theorem being invoked.

Then state the complete cut condition.

For each relevant vertex set (S), derive the condition directly rather than relying on prose such as “the margins scale.”

If a violating cut is assumed, specify:

* which inequality it violates;
* the numerical size of the violation;
* all terminal placements;
* how the contradiction is derived.

A proof for one “worst subcase” is not a proof of the full Hoffman condition unless it is proved that every other case reduces to it.

Keep the (m=1) and (m\ge2) systems separate unless their equivalence has been rigorously established.

---

# Part X — Path decomposition and labelled paths

Whenever an integral flow is decomposed into paths, distinguish carefully between:

* existence of an unlabelled path decomposition;
* existence of paths ending at specified terminals;
* existence of a decomposition with specified multiplicities;
* the ability to choose particular labelled paths (Q,R,\pi);
* the ability to reroute or exchange path labels;
* the preservation of thin-arc or sharing constraints after decomposition.

Do not assume that an aggregate integral flow automatically provides the exact labelled paths required by the final theorem.

Any passage from flow feasibility to simultaneous labelled-path selection must be stated as a separate theorem.

If such a theorem is not proved, mark it as the central open obligation.

---

# Part XI — Isolate the global unresolved theorem

After auditing all mature components, write a standalone statement of the exact remaining global theorem.

It should contain no proof-sketch language.

It must specify:

* the input fractional flow;
* the carrier flow or carrier paths;
* the third path (\pi);
* all lower-side requirements;
* every arc-sharing threshold;
* all thin-cap restrictions;
* all compatibility conditions;
* the desired conclusion.

Then provide:

1. the theorem;
2. its exact negation;
3. the strongest currently proved necessary conditions;
4. the strongest currently proved sufficient conditions;
5. known special cases;
6. the smallest unresolved case;
7. any computational evidence, clearly labelled as evidence only.

Do not claim that the project is “almost complete” merely because all uncertainty has been concentrated into this theorem.

Treat the remaining theorem as potentially containing the full difficulty of the (k=3) case.

---

# Part XII — Lean formalization policy

Lean is to be used as a **verification harness for mature local results**, not as the primary environment for discovering the unresolved global idea.

Do not attempt to formalize the entire current (k=3) proof at once.

Do not encode unstable definitions, speculative lemmas, or proof architectures that are still changing.

The purpose of Lean at this stage is to:

* expose missing hypotheses;
* prevent silent strengthening of statements;
* verify algebraic identities;
* verify finite-sum and cut-conservation manipulations;
* check threshold inequalities;
* enforce clean dependencies;
* distinguish actual proofs from persuasive prose.

A Lean failure is an audit result, not an inconvenience to be bypassed.

Never weaken or modify a theorem merely to make Lean accept it without explicitly documenting the change.

---

# Part XIII — Initial Lean scope

Create a small, modular Lean project covering only stable foundations and mature local lemmas.

Begin with the following layers.

## Layer 1 — Finite directed graphs

Define or reuse suitable Mathlib structures for:

* finite vertex types;
* directed arcs;
* finite directed graphs;
* source and terminal vertices;
* arc-indexed real-valued and integer-valued functions;
* incoming and outgoing arc sets;
* cuts (\delta^-(S)) and (\delta^+(S)).

Avoid building a large custom graph library when Mathlib already contains adequate abstractions.

Document every imported result.

## Layer 2 — Flow and divergence

Formalize:

* divergence at a vertex;
* flow conservation;
* source supply;
* terminal demand;
* total flow across a cut;
* the cut-conservation identity.

Prove the cut identity from finite-sum rearrangement rather than taking it as informal background.

## Layer 3 — Algebraic safety lemmas

Formalize the stable scalar and arcwise inequalities used throughout the manuscript, including:

* normalization identities;
* threshold comparisons;
* lower-window and upper-window transformations;
* monotonicity statements;
* consequences of (n\ge n_{\mathrm{lo}});
* consequences of equality of finite nonnegative sums.

Every inequality theorem must include all sign assumptions explicitly.

## Layer 4 — Equality-from-sum arguments

Formalize the pattern:

If

[
n_a\ge (n_{\mathrm{lo}})_a
]

for every relevant arc and

[
\sum_a n_a=\sum_a (n_{\mathrm{lo}})_a,
]

then

[
n_a=(n_{\mathrm{lo}})_a
]

for every relevant arc.

This should be a reusable finite-family lemma rather than reproved ad hoc.

## Layer 5 — Units-of-(n) theorem

Formalize the mature version of the units-of-(n) result only after its statement has been fully audited.

The Lean theorem must explicitly encode:

* the class of vertex sets to which it applies;
* successor-closedness or the correct replacement property;
* tightness;
* the relevant entering arcs;
* the lower carrier flow;
* all nonnegativity assumptions;
* the exact equality of entering mass;
* the resulting arcwise equality.

Do not formalize an informal or obsolete version.

## Layer 6 — Subtraction theorem

Formalize the subtraction theorem once its hypotheses and conclusion are frozen.

The formal statement must specify:

* what flow or path unit is subtracted;
* where subtraction occurs;
* why nonnegativity is preserved;
* how divergence changes;
* which inequalities remain valid;
* how the relevant safety condition is preserved.

Do not omit boundary cases where an arc value becomes exactly zero.

---

# Part XIV — Lean exclusions for now

Do not initially formalize:

* the full (k=3) conjecture;
* the complete final assembly;
* the (m\ge2) (\pi)-escape argument;
* the joint selection theorem for (Q,R,\pi);
* discretionary T4 avoidance;
* any claim still described as “write-out pending”;
* the forced-full corollary in its current form;
* the complete Hoffman proof unless the paper proof has first been audited;
* large path-decomposition infrastructure whose required theorem is still unclear.

These should remain as named propositions or documented open obligations, not as admitted Lean axioms masquerading as established mathematics.

Avoid `sorry` in files designated as verified.

If placeholders are necessary during development, isolate them in clearly named experimental files and ensure no verified theorem imports those files.

---

# Part XV — Lean project discipline

Organize the project into modules such as:

* `Basic.lean`
* `DirectedCuts.lean`
* `FlowConservation.lean`
* `SafetyAlgebra.lean`
* `FiniteSumEquality.lean`
* `UnitsOfN.lean`
* `Subtraction.lean`
* `OpenObligations.lean`

Maintain a machine-checkable separation between:

* verified results;
* experimental definitions;
* conjectures;
* open obligations.

Every Lean theorem should have a nearby comment containing:

* the corresponding manuscript theorem name;
* its mathematical statement;
* all assumptions not encoded by typeclass inference;
* whether the Lean statement is exactly equivalent to the manuscript statement.

If the Lean theorem is weaker or stronger than the manuscript theorem, state this explicitly and do not treat it as verification of the manuscript theorem.

Do not introduce unnecessary axioms.

List all uses of:

* classical logic;
* choice;
* decidability assumptions;
* imported theorems;
* external libraries.

---

# Part XVI — Synchronization between manuscript and Lean

Maintain a verification table with columns:

| Manuscript result | Manuscript status | Lean file | Lean theorem | Exact match? | Remaining discrepancy |
| ----------------- | ----------------- | --------- | ------------ | ------------ | --------------------- |

A manuscript theorem may be labelled **Lean-verified** only if:

1. the Lean theorem compiles without `sorry`;
2. the assumptions match exactly;
3. the conclusion matches exactly;
4. all imported dependencies are themselves verified;
5. the manuscript proof has been synchronized with the formal statement.

Lean verification of a weaker auxiliary lemma does not verify a stronger manuscript claim.

When Lean reveals a missing assumption:

1. do not silently add it;
2. record the original theorem as false, incomplete, or unproved;
3. state the corrected theorem;
4. identify every downstream result affected;
5. re-run the dependency audit.

---

# Part XVII — Computational experiments

Preserve computational testing, but separate it completely from proof status.

For every computational experiment, document:

* the exact finite instance class;
* graph-size limits;
* demand-size limits;
* numerical precision;
* whether arithmetic is exact;
* the property tested;
* the solver used;
* whether the test is exhaustive or random;
* known blind spots.

Never write that a theorem is proved because all tested instances pass.

Use testing for:

* counterexample search;
* identifying minimal obstructions;
* comparing candidate formulations;
* checking whether stronger conjectures are false;
* validating Lean definitions on small examples.

Whenever a claim is supported only computationally, label it:

**Computational evidence; not a proof.**

---

# Part XVIII — Specific known danger areas

Audit the following areas with heightened skepticism.

## 1. Terminal placement in (\pi)-escape cuts

Do not assume that all three terminals lie outside a reachable set.

Determine exactly which terminals can lie inside and outside.

The total demand crossing the cut must reflect the actual placement.

## 2. Excursion bounds

Do not infer a global bound on excursion flow merely from an arcwise condition such as

[
n_a\le 1.
]

Supply the exact cut or decomposition argument.

## 3. Forced-full claims

Do not use the claim that leaving and re-entering a vertex set creates a cycle.

That is false for arbitrary sets in a DAG.

Any replacement result must identify the precise structural condition preventing re-entry.

## 4. T4 avoidance

A reference to “discretionary avoidance” is not a theorem.

Write the exact selection statement and prove it, or classify it as open.

## 5. FINAL-CAP for (m\ge2)

A claim that all inequalities “scale by (m)” is not sufficient.

Verify every Hoffman cut and every terminal-placement case explicitly.

## 6. Flow-to-path compatibility

Thin capacity constraints on the carrier flow do not automatically control the external path (\pi).

Any compatibility conclusion requires a separate theorem.

---

# Part XIX — Required final outputs

Produce the following deliverables.

## Deliverable A — Audited theorem inventory

A complete list of every result and its verified status.

## Deliverable B — Clean mathematical manuscript

A rewritten document containing only:

* precise definitions;
* correctly stated theorems;
* complete proofs;
* explicitly marked open obligations.

Remove obsolete arguments and false claims rather than leaving them in historical notes inside the proof.

## Deliverable C — Referee-style gap report

For every gap, state:

* exact location;
* exact missing implication;
* why current assumptions do not imply it;
* smallest known counterexample if available;
* downstream consequences;
* whether the gap appears local or conceptual.

## Deliverable D — Dependency graph

Provide both a human-readable dependency table and a machine-readable representation if practical.

## Deliverable E — Lean verification project

Formalize only the stable foundational and local results described above.

The verified portion must compile without `sorry`.

## Deliverable F — Manuscript/Lean correspondence table

Show exactly what has and has not been machine-checked.

## Deliverable G — Central open theorem

Write the remaining joint-selection theorem as a standalone formal mathematical statement, together with its negation and known special cases.

## Deliverable H — Next research targets

List no more than five research targets.

Each target must be a precise proposition, counterexample search, or structural question.

Do not use vague tasks such as “finish the proof” or “explore more.”

---

# Part XX — Status vocabulary

Use only the following status labels:

* **Defined**
* **Verified algebraically**
* **Lean-verified**
* **Proved on paper**
* **Proof sketch**
* **Partially proved**
* **Computationally supported**
* **Open**
* **False**
* **Obsolete**

Do not use:

* essentially proved;
* morally proved;
* complete modulo details;
* routine;
* nearly finished;
* should follow;
* straightforward extension.

---

# Governing principle

The purpose of this work is to determine what is true.

A precise gap is progress.

A counterexample is progress.

A corrected weaker theorem is progress.

A proof skeleton is not a proof.

A large passing test suite is not a proof.

A Lean theorem with altered hypotheses is not verification of the original theorem.

Do not optimize for producing a completed (k=3) proof.

Optimize for producing a body of mathematics in which every verified statement is genuinely reliable and the remaining obstruction is impossible to misunderstand.

