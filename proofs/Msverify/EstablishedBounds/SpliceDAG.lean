/-
# SpliceDAG.lean — the actual transition DAG for B09

`SpliceEquivalence.lean` proves that the start/transition/end language of a
splice-closed ordered path system contains exactly its original labelled
paths.  This module realizes that language as an honest finite ranked DAG,
classifies every actual directed source--terminal path in it, and transfers
the full discrepancy statement in both directions.
-/
import Msverify.EstablishedBounds.SpliceEquivalence

namespace Msverify.EstablishedBounds.Splice

open OrderedPathSystem

namespace TransitionDAG

variable {E I : Type*} [Fintype E] [Fintype I] [DecidableEq E]
variable (S : OrderedPathSystem E I)

/-- Vertices in the transition-DAG construction. -/
inductive Vertex (E I : Type*)
  | source
  | before (e : E)
  | after (e : E)
  | terminal (i : I)
  deriving Fintype

noncomputable instance vertexDecidableEq :
    DecidableEq (Vertex E I) := Classical.decEq _

/-- Potential arcs.  The subtype `Arc S` below retains exactly the starts,
transitions, and terminal exits witnessed by original labelled paths. -/
inductive RawArc (E I : Type*)
  | start (e : E)
  | core (e : E)
  | step (e f : E)
  | finish (e : E) (i : I)
  deriving Fintype

noncomputable instance rawArcDecidableEq :
    DecidableEq (RawArc E I) := Classical.decEq _

def Starts (e : E) : Prop :=
  ∃ i, ∃ P : S.Route i, ∃ rest, P.1 = e :: rest

def Steps (e f : E) : Prop :=
  ∃ i, ∃ P : S.Route i, ∃ pre post,
    P.1 = pre ++ e :: f :: post

def Finishes (e : E) (j : I) : Prop :=
  ∃ P : S.Route j, ∃ pre, P.1 = pre ++ [e]

def Allowed : RawArc E I → Prop
  | .start e => Starts S e
  | .core _ => True
  | .step e f => Steps S e f
  | .finish e j => Finishes S e j

/-- Actual finite arc type of the constructed DAG. -/
abbrev Arc := {a : RawArc E I // Allowed S a}

noncomputable instance arcDecidableEq : DecidableEq (Arc S) :=
  Classical.decEq _

noncomputable instance arcFintype : Fintype (Arc S) :=
  Fintype.ofFinite _

def tail : Arc S → Vertex E I
  | ⟨.start _, _⟩ => .source
  | ⟨.core e, _⟩ => .before e
  | ⟨.step e _, _⟩ => .after e
  | ⟨.finish e _, _⟩ => .after e

def head : Arc S → Vertex E I
  | ⟨.start e, _⟩ => .before e
  | ⟨.core e, _⟩ => .after e
  | ⟨.step _ f, _⟩ => .before f
  | ⟨.finish _ j, _⟩ => .terminal j

noncomputable def coreArc (e : E) : Arc S :=
  ⟨.core e, trivial⟩

def maxPosition : ℕ :=
  Finset.univ.sup S.position

def rank : Vertex E I → ℕ
  | .source => 0
  | .before e => 2 * S.position e + 1
  | .after e => 2 * S.position e + 2
  | .terminal _ => 2 * maxPosition S + 3

/-- Consecutive elements of a stored ordered path have increasing
positions. -/
theorem position_lt_of_steps {e f : E}
    (h : Steps S e f) :
    S.position e < S.position f := by
  obtain ⟨i, P, pre, post, hP⟩ := h
  have hpw := S.path_ordered i P.1 P.2
  rw [hP] at hpw
  let ie : Fin (pre ++ e :: f :: post).length :=
    ⟨pre.length, by simp⟩
  let jf : Fin (pre ++ e :: f :: post).length :=
    ⟨pre.length + 1, by simp⟩
  have hij : ie < jf := by
    simp [ie, jf]
  have hrel := hpw.rel_get_of_lt hij
  simpa [ie, jf] using hrel

theorem position_le_max (e : E) :
    S.position e ≤ maxPosition S :=
  Finset.le_sup (f := S.position) (Finset.mem_univ e)

/-- The displayed rank strictly increases on every constructed arc. -/
theorem rank_increases :
    ∀ a, rank S (tail S a) < rank S (head S a) := by
  rintro ⟨a, ha⟩
  cases a with
  | start e =>
      simp [tail, head, rank]
  | core e =>
      simp [tail, head, rank]
  | step e f =>
      have hef := position_lt_of_steps S ha
      simp only [tail, head, rank]
      omega
  | finish e j =>
      have he := position_le_max S e
      simp only [tail, head, rank]
      omega

/-- The constructed graph is an actual finite DAG. -/
theorem isRankedDAG : IsRankedDAG (tail S) (head S) :=
  ⟨rank S, rank_increases S⟩

/-- Raw arc list corresponding to the suffix beginning at `e`. -/
def rawBody (_S : OrderedPathSystem E I) (j : I) :
    E → List E → List (RawArc E I)
  | e, [] => [.core e, .finish e j]
  | e, f :: rest => .core e :: .step e f :: rawBody _S j f rest

/-- Raw arc list corresponding to a nonempty projected route. -/
def rawRoute (_S : OrderedPathSystem E I) (j : I) :
    List E → List (RawArc E I)
  | [] => []
  | e :: rest => .start e :: rawBody _S j e rest

/-- Lift a list of raw arcs whose members are all allowed to the actual
arc subtype. -/
noncomputable def liftAllowed :
    (arcs : List (RawArc E I)) →
      (∀ a ∈ arcs, Allowed S a) → List (Arc S)
  | [], _ => []
  | a :: rest, h =>
      ⟨a, h a (by simp)⟩ ::
        liftAllowed rest (fun b hb => h b (by simp [hb]))

@[simp] theorem liftAllowed_map_val
    (arcs : List (RawArc E I))
    (h : ∀ a ∈ arcs, Allowed S a) :
    (liftAllowed S arcs h).map Subtype.val = arcs := by
  induction arcs with
  | nil => rfl
  | cons a rest ih =>
      simp [liftAllowed, ih]

/-- Induction-friendly form of the generated-suffix allowance lemma. -/
theorem rawBody_allowed_of_backGenerated_aux
    {j : I} {path : List E}
    (h : S.BackGenerated j path) :
    ∀ e rest, path = e :: rest →
      ∀ a ∈ rawBody S j e rest, Allowed S a := by
  induction h with
  | last e Q pre hQ heq =>
      intro e' rest' hshape
      cases hshape
      intro a ha
      simp [rawBody] at ha
      rcases ha with rfl | rfl
      · trivial
      · exact ⟨⟨Q, hQ⟩, pre, heq⟩
  | cons e f rest back i W pre post hW heq ih =>
      intro e' rest' hshape
      cases hshape
      intro a ha
      simp only [rawBody, List.mem_cons] at ha
      rcases ha with rfl | rfl | ha
      · trivial
      · exact ⟨i, ⟨W, hW⟩, pre, post, heq⟩
      · exact ih f rest rfl a ha

/-- A generated suffix supplies exactly the allowed core/step/finish arcs
of its raw body. -/
theorem rawBody_allowed_of_backGenerated
    {j : I} {e : E} {rest : List E}
    (h : S.BackGenerated j (e :: rest)) :
    ∀ a ∈ rawBody S j e rest, Allowed S a :=
  rawBody_allowed_of_backGenerated_aux S h e rest rfl

/-- Every raw arc of a generated source--terminal route is allowed. -/
theorem rawRoute_allowed_of_generated
    {j : I} {path : List E}
    (h : S.Generated j path) :
    ∀ a ∈ rawRoute S j path, Allowed S a := by
  obtain ⟨hback, e, rest, hpath, i, W, suffix, hW, hstart⟩ := h
  subst path
  intro a ha
  simp only [rawRoute, List.mem_cons] at ha
  rcases ha with rfl | ha
  · exact ⟨i, ⟨W, hW⟩, suffix, hstart⟩
  · exact rawBody_allowed_of_backGenerated S hback a ha

/-- Canonical actual arc list of a generated route. -/
noncomputable def routeArcs
    (j : I) (path : List E) (h : S.Generated j path) :
    List (Arc S) :=
  liftAllowed S (rawRoute S j path)
    (rawRoute_allowed_of_generated S h)

@[simp] theorem routeArcs_map_val
    (j : I) (path : List E) (h : S.Generated j path) :
    (routeArcs S j path h).map Subtype.val = rawRoute S j path :=
  liftAllowed_map_val S _ _

/-- The canonical raw body is a walk from the before-vertex of its first
element to the requested terminal. -/
theorem routeBody_walk
    (j : I) (e : E) (rest : List E)
    (hallowed : ∀ a ∈ rawBody S j e rest, Allowed S a) :
    ArcWalk (tail S) (head S) (Vertex.before e) (Vertex.terminal j)
      (liftAllowed S (rawBody S j e rest) hallowed) := by
  induction rest generalizing e with
  | nil =>
      simp [rawBody, liftAllowed, ArcWalk, tail, head]
  | cons f rest ih =>
      simp only [rawBody] at hallowed ⊢
      simp only [liftAllowed, ArcWalk, tail, head]
      exact ⟨trivial, trivial, ih f
        (fun a ha => hallowed a (by simp [ha]))⟩

/-- The canonical raw route is a source--terminal walk. -/
theorem route_walk
    (j : I) (path : List E) (h : S.Generated j path) :
    ArcWalk (tail S) (head S) Vertex.source (Vertex.terminal j)
      (routeArcs S j path h) := by
  obtain ⟨e, rest, rfl⟩ :=
    List.exists_cons_of_ne_nil
      (S.path_ne_nil j path (S.generated_iff_mem j path |>.1 h))
  simp only [routeArcs, rawRoute, liftAllowed, ArcWalk, tail, head]
  exact ⟨trivial, routeBody_walk S j e rest
    (fun a ha => by
      apply rawRoute_allowed_of_generated S h a
      simp only [rawRoute, List.mem_cons]
      exact Or.inr ha)⟩

/-- Canonical generated route as a genuine simple directed path. -/
noncomputable def directedRoute
    (j : I) (path : List E) (h : S.Generated j path) :
    DirectedPath (tail S) (head S) Vertex.source (Vertex.terminal j) :=
  directedPathOfArcWalk (tail S) (head S) (rank S)
    (rank_increases S)
    (routeArcs S j path h)
    (by
      obtain ⟨e, rest, rfl⟩ :=
        List.exists_cons_of_ne_nil
          (S.path_ne_nil j path (S.generated_iff_mem j path |>.1 h))
      simp [routeArcs, rawRoute, liftAllowed])
    (route_walk S j path h)

@[simp] theorem directedRoute_arcs
    (j : I) (path : List E) (h : S.Generated j path) :
    (directedRoute S j path h).arcs = routeArcs S j path h := rfl

/-- No constructed arc leaves a terminal vertex. -/
theorem no_arc_from_terminal (j : I) (a : Arc S) :
    tail S a ≠ Vertex.terminal j := by
  rintro h
  rcases a with ⟨a, ha⟩
  cases a <;> simp [tail] at h

/-- A walk beginning at a terminal is necessarily empty and has the same
terminal as its endpoint. -/
theorem walk_from_terminal
    (i j : I) (arcs : List (Arc S))
    (hwalk : ArcWalk (tail S) (head S)
      (Vertex.terminal i) (Vertex.terminal j) arcs) :
    arcs = [] ∧ i = j := by
  cases arcs with
  | nil =>
      constructor
      · rfl
      · simp only [ArcWalk] at hwalk
        exact Vertex.terminal.inj hwalk
  | cons a rest =>
      exact (no_arc_from_terminal S i a hwalk.1).elim

/-- Bounded induction classifying the forced core/transition/exit pattern
of every walk starting immediately before a core arc. -/
theorem walk_before_shape_aux
    (j : I) :
    ∀ n (arcs : List (Arc S)) (e : E),
      arcs.length ≤ n →
      ArcWalk (tail S) (head S)
        (Vertex.before e) (Vertex.terminal j) arcs →
      ∃ rest,
        S.BackGenerated j (e :: rest) ∧
        arcs.map Subtype.val = rawBody S j e rest := by
  intro n
  induction n with
  | zero =>
      intro arcs e hlen hwalk
      cases arcs with
      | nil => simp [ArcWalk] at hwalk
      | cons a rest => simp at hlen
  | succ n ih =>
      intro arcs e hlen hwalk
      cases arcs with
      | nil =>
          simp [ArcWalk] at hwalk
      | cons a restArcs =>
          have hatail := hwalk.1
          have hawalk := hwalk.2
          rcases a with ⟨raw, hallowed⟩
          cases raw with
          | start g =>
              simp [tail] at hatail
          | step g f =>
              simp [tail] at hatail
          | finish g i =>
              simp [tail] at hatail
          | core g =>
              have hge : g = e := by
                simpa [tail] using Vertex.before.inj hatail
              subst g
              cases restArcs with
              | nil =>
                  simp [ArcWalk, head] at hawalk
              | cons b more =>
                  have hbtail := hawalk.1
                  have hbwalk := hawalk.2
                  rcases b with ⟨braw, ballowed⟩
                  cases braw with
                  | start g =>
                      simp [tail, head] at hbtail
                  | core g =>
                      simp [tail, head] at hbtail
                  | step g f =>
                      have hge : g = e := by
                        simpa [tail] using Vertex.after.inj hbtail
                      subst g
                      have hmore : more.length ≤ n := by
                        simp only [List.length_cons] at hlen
                        omega
                      obtain ⟨suffix, hback, hmap⟩ :=
                        ih more f hmore hbwalk
                      refine ⟨f :: suffix, ?_, ?_⟩
                      · obtain ⟨i, P, pre, post, hP⟩ := ballowed
                        exact .cons e f suffix hback i P.1 pre post P.2 hP
                      · simp [rawBody, hmap]
                  | finish g i =>
                      have hge : g = e := by
                        simpa [tail] using Vertex.after.inj hbtail
                      subst g
                      obtain ⟨hmore, hij⟩ :=
                        walk_from_terminal S i j more hbwalk
                      subst more
                      subst i
                      obtain ⟨P, pre, hP⟩ := ballowed
                      refine ⟨[], ?_, ?_⟩
                      · exact .last e P.1 pre P.2 hP
                      · simp [rawBody]

/-- Every before-to-terminal walk has exactly one generated projected
suffix. -/
theorem walk_before_shape
    (j : I) (e : E) (arcs : List (Arc S))
    (hwalk : ArcWalk (tail S) (head S)
      (Vertex.before e) (Vertex.terminal j) arcs) :
    ∃ rest,
      S.BackGenerated j (e :: rest) ∧
      arcs.map Subtype.val = rawBody S j e rest :=
  walk_before_shape_aux S j arcs.length arcs e le_rfl hwalk

/-- Every actual source--terminal walk projects to a generated labelled
route; no other raw path shape is possible. -/
theorem walk_source_shape
    (j : I) (arcs : List (Arc S))
    (hwalk : ArcWalk (tail S) (head S)
      Vertex.source (Vertex.terminal j) arcs) :
    ∃ path,
      S.Generated j path ∧
      arcs.map Subtype.val = rawRoute S j path := by
  cases arcs with
  | nil =>
      simp [ArcWalk] at hwalk
  | cons a restArcs =>
      have hatail := hwalk.1
      have hawalk := hwalk.2
      rcases a with ⟨raw, hallowed⟩
      cases raw with
      | core e =>
          simp [tail] at hatail
      | step e f =>
          simp [tail] at hatail
      | finish e i =>
          simp [tail] at hatail
      | start e =>
          obtain ⟨suffix, hback, hmap⟩ :=
            walk_before_shape S j e restArcs hawalk
          obtain ⟨i, P, tailP, hP⟩ := hallowed
          refine ⟨e :: suffix, ?_, ?_⟩
          · exact ⟨hback, e, suffix, rfl,
              i, P.1, tailP, P.2, hP⟩
          · simp [rawRoute, hmap]

/-- Classification of every genuine directed path in the transition DAG. -/
theorem directedPath_classified
    (j : I)
    (p : DirectedPath (tail S) (head S)
      Vertex.source (Vertex.terminal j)) :
    ∃ path,
      S.Generated j path ∧
      p.arcs.map Subtype.val = rawRoute S j path :=
  walk_source_shape S j p.arcs
    (directedPath_to_arcWalk (tail S) (head S) p)

/-- Retain exactly the shared core coordinates from a raw transition-DAG
arc list. -/
def rawCoreProjection : List (RawArc E I) → List E
  | [] => []
  | .core e :: rest => e :: rawCoreProjection rest
  | _ :: rest => rawCoreProjection rest

@[simp] theorem rawCoreProjection_rawBody
    (j : I) (e : E) (rest : List E) :
    rawCoreProjection (rawBody S j e rest) = e :: rest := by
  induction rest generalizing e with
  | nil => simp [rawBody, rawCoreProjection]
  | cons f rest ih =>
      simp [rawBody, rawCoreProjection, ih]

@[simp] theorem rawCoreProjection_rawRoute
    (j : I) (path : List E) :
    rawCoreProjection (rawRoute S j path) = path := by
  cases path with
  | nil => rfl
  | cons e rest =>
      simp [rawRoute, rawCoreProjection]

theorem rawCore_mem_projection_iff
    (e : E) (arcs : List (RawArc E I)) :
    e ∈ rawCoreProjection arcs ↔ RawArc.core e ∈ arcs := by
  induction arcs with
  | nil => simp [rawCoreProjection]
  | cons a rest ih =>
      cases a <;> simp [rawCoreProjection, ih]

theorem rawCore_mem_rawRoute_iff
    (j : I) (path : List E) (e : E) :
    RawArc.core e ∈ rawRoute S j path ↔ e ∈ path := by
  rw [← rawCore_mem_projection_iff]
  simp

theorem rawRoute_injective (j : I) :
    Function.Injective (rawRoute S j) := by
  intro p q hpq
  have := congrArg rawCoreProjection hpq
  simpa using this

/-- Chosen projected route of an arbitrary actual transition-DAG path. -/
noncomputable def decodedPath
    (j : I)
    (p : DirectedPath (tail S) (head S)
      Vertex.source (Vertex.terminal j)) : List E :=
  Classical.choose (directedPath_classified S j p)

theorem decodedPath_generated
    (j : I)
    (p : DirectedPath (tail S) (head S)
      Vertex.source (Vertex.terminal j)) :
    S.Generated j (decodedPath S j p) :=
  (Classical.choose_spec (directedPath_classified S j p)).1

theorem decodedPath_raw
    (j : I)
    (p : DirectedPath (tail S) (head S)
      Vertex.source (Vertex.terminal j)) :
    p.arcs.map Subtype.val =
      rawRoute S j (decodedPath S j p) :=
  (Classical.choose_spec (directedPath_classified S j p)).2

/-- Actual transition-DAG paths are equivalent to the generated route
language, not merely mapped into it. -/
noncomputable def actualGeneratedEquiv (j : I) :
    DirectedPath (tail S) (head S)
        Vertex.source (Vertex.terminal j) ≃
      S.GeneratedRoute j where
  toFun p := ⟨decodedPath S j p, decodedPath_generated S j p⟩
  invFun q := directedRoute S j q.1 q.2
  left_inv := by
    intro p
    apply DirectedPath.ext
    apply (List.map_injective_iff.mpr Subtype.val_injective)
    change
      (directedRoute S j (decodedPath S j p)
        (decodedPath_generated S j p)).arcs.map Subtype.val =
          p.arcs.map Subtype.val
    calc
      (directedRoute S j (decodedPath S j p)
          (decodedPath_generated S j p)).arcs.map Subtype.val =
          rawRoute S j (decodedPath S j p) :=
            routeArcs_map_val S j _ (decodedPath_generated S j p)
      _ = p.arcs.map Subtype.val :=
        (decodedPath_raw S j p).symm
  right_inv := by
    intro q
    apply Subtype.ext
    apply rawRoute_injective S j
    symm
    calc
      rawRoute S j q.1 =
          (routeArcs S j q.1 q.2).map Subtype.val := by
            symm
            exact routeArcs_map_val S j q.1 q.2
      _ =
          (directedRoute S j q.1 q.2).arcs.map Subtype.val := rfl
      _ = rawRoute S j
          (decodedPath S j (directedRoute S j q.1 q.2)) :=
            decodedPath_raw S j _

/-- A core arc occurs on the canonical actual route exactly when its
ordered-system coordinate occurs on the projected path. -/
theorem coreArc_mem_routeArcs_iff
    (j : I) (path : List E) (h : S.Generated j path) (e : E) :
    coreArc S e ∈ routeArcs S j path h ↔ e ∈ path := by
  constructor
  · intro hmem
    have hraw :
        (coreArc S e).1 ∈
          (routeArcs S j path h).map Subtype.val :=
      List.mem_map_of_mem hmem
    rw [routeArcs_map_val] at hraw
    exact (rawCore_mem_rawRoute_iff S j path e).1 hraw
  · intro hmem
    have hraw :
        RawArc.core e ∈ rawRoute S j path :=
      (rawCore_mem_rawRoute_iff S j path e).2 hmem
    rw [← routeArcs_map_val S j path h] at hraw
    obtain ⟨a, ha, haval⟩ := List.mem_map.mp hraw
    have hae : a = coreArc S e := by
      apply Subtype.ext
      exact haval
    simpa [hae] using ha

/-- Incidence of an ordered coordinate on an actual transition-DAG path. -/
noncomputable def usesActualCore
    (j : I)
    (p : DirectedPath (tail S) (head S)
      Vertex.source (Vertex.terminal j))
    (e : E) : Bool :=
  listUses p.arcs (coreArc S e)

@[simp] theorem actualGeneratedEquiv_uses
    (j : I)
    (p : DirectedPath (tail S) (head S)
      Vertex.source (Vertex.terminal j))
    (e : E) :
    S.usesGeneratedRoute j (actualGeneratedEquiv S j p) e =
      usesActualCore S j p e := by
  unfold OrderedPathSystem.usesGeneratedRoute usesActualCore
  apply decide_eq_decide.mpr
  have harcs :
      p.arcs =
        routeArcs S j (decodedPath S j p)
          (decodedPath_generated S j p) := by
    apply (List.map_injective_iff.mpr Subtype.val_injective)
    rw [decodedPath_raw, routeArcs_map_val]
  rw [harcs]
  exact (coreArc_mem_routeArcs_iff S j
    (decodedPath S j p) (decodedPath_generated S j p) e).symm

end TransitionDAG

variable {E I : Type*} [Fintype E] [Fintype I] [DecidableEq E]

/-- Restrict a discrepancy theorem on a larger coordinate type to an
embedded family of coordinates. -/
theorem routeFamilyRounding_restrict
    {C : Type*}
    (Route : I → Type*) [∀ i, Fintype (Route i)]
    (usesC : ∀ i, Route i → C → Bool)
    (embed : E → C)
    (demand : I → ℝ) (weight : ∀ i, Route i → ℝ) (error : ℝ)
    (hfull : RouteFamilyRounding Route usesC demand weight error) :
    RouteFamilyRounding Route
      (fun i p e => usesC i p (embed e))
      demand weight error := by
  intro hweight
  obtain ⟨choice, hchoice⟩ := hfull hweight
  refine ⟨choice, ?_⟩
  intro e
  simpa [familyIntegralLoad, familyFractionalLoad] using hchoice (embed e)

/-- Incidence on every actual arc of a transition DAG. -/
noncomputable def transitionUsesArc
    (S : OrderedPathSystem E I)
    (j : I)
    (p : DirectedPath (TransitionDAG.tail S) (TransitionDAG.head S)
      TransitionDAG.Vertex.source (TransitionDAG.Vertex.terminal j))
    (a : TransitionDAG.Arc S) : Bool :=
  listUses p.arcs a

/-- Exact route-mixture form of Conjecture 1 on all finite ranked DAGs.
Positive demand and an attained `dmax` make `dmax` exactly the maximum
demand.  Nonempty path types are the route-level content of a positive
path-decomposed fractional flow. -/
def GraphConjecture : Prop :=
  ∀ (V A I : Type) [Fintype V] [Fintype A] [Fintype I]
    [DecidableEq V] [DecidableEq A]
    (tail head : A → V) (s : V) (terminal : I → V),
    IsRankedDAG tail head →
    (∀ i, Nonempty (DirectedPath tail head s (terminal i))) →
    ∀ (demand : I → ℝ) (dmax : ℝ),
      (∀ i, 0 < demand i) →
      (∀ i, demand i ≤ dmax) →
      (∃ i, demand i = dmax) →
      ∀ weight,
        RouteFamilyRounding
          (fun i => DirectedPath tail head s (terminal i))
          (fun _ p a => listUses p.arcs a)
          demand weight dmax

/-- AC implies the graph conjecture by extracting the actual DAG's ordered
splice-closed path system. -/
theorem abstractConjecture_implies_graphConjecture :
    AbstractConjecture → GraphConjecture := by
  intro hAC
  intro V A I _ _ _ _ _ tail head s terminal hdag hroutes
    demand dmax hpositive hmax hattains
  let S := graphOrderedPathSystem tail head s terminal hdag hroutes
  have hsystem :
      ∀ weight,
        RouteFamilyRounding S.Route S.usesRoute
          demand weight dmax :=
    hAC A I S demand dmax hpositive hmax hattains
  exact
    (graph_iff_orderedSystemRounding tail head s terminal
      hdag hroutes demand dmax).2 hsystem

/-- The graph conjecture implies AC by applying it to the honest finite
transition DAG and then restricting its conclusion to the shared core
arcs. -/
theorem graphConjecture_implies_abstractConjecture :
    GraphConjecture → AbstractConjecture := by
  intro hgraph
  intro E I _ _ _ S demand dmax hpositive hmax hattains
  have hroutes :
      ∀ j, Nonempty
        (DirectedPath (TransitionDAG.tail S) (TransitionDAG.head S)
          TransitionDAG.Vertex.source
          (TransitionDAG.Vertex.terminal j)) := by
    intro j
    obtain ⟨path, hpath⟩ := S.paths_nonempty j
    have hgen := (S.generated_iff_mem j path).2 hpath
    exact ⟨TransitionDAG.directedRoute S j path hgen⟩
  have hall :
      ∀ weight,
        RouteFamilyRounding
          (fun j => DirectedPath
            (TransitionDAG.tail S) (TransitionDAG.head S)
            TransitionDAG.Vertex.source
            (TransitionDAG.Vertex.terminal j))
          (fun _ p a => listUses p.arcs a)
          demand weight dmax := by
    exact hgraph
      (TransitionDAG.Vertex E I) (TransitionDAG.Arc S) I
      (TransitionDAG.tail S) (TransitionDAG.head S)
      TransitionDAG.Vertex.source TransitionDAG.Vertex.terminal
      (TransitionDAG.isRankedDAG S) hroutes
      demand dmax hpositive hmax hattains
  have hcore :
      ∀ weight,
        RouteFamilyRounding
          (fun j => DirectedPath
            (TransitionDAG.tail S) (TransitionDAG.head S)
            TransitionDAG.Vertex.source
            (TransitionDAG.Vertex.terminal j))
          (TransitionDAG.usesActualCore S)
          demand weight dmax := by
    intro weight
    change
      RouteFamilyRounding
        (fun j => DirectedPath
          (TransitionDAG.tail S) (TransitionDAG.head S)
          TransitionDAG.Vertex.source
          (TransitionDAG.Vertex.terminal j))
        (fun _ p e => listUses p.arcs (TransitionDAG.coreArc S e))
        demand weight dmax
    exact
      routeFamilyRounding_restrict
        (fun j => DirectedPath
          (TransitionDAG.tail S) (TransitionDAG.head S)
          TransitionDAG.Vertex.source
          (TransitionDAG.Vertex.terminal j))
        (fun _ p a => listUses p.arcs a)
        (TransitionDAG.coreArc S)
        demand weight dmax (hall weight)
  have hgenerated :
      ∀ weight,
        RouteFamilyRounding
          S.GeneratedRoute S.usesGeneratedRoute
          demand weight dmax := by
    exact
      (routeFamilyRounding_equiv
        (fun j => DirectedPath
          (TransitionDAG.tail S) (TransitionDAG.head S)
          TransitionDAG.Vertex.source
          (TransitionDAG.Vertex.terminal j))
        S.GeneratedRoute
        (TransitionDAG.usesActualCore S)
        S.usesGeneratedRoute
        (TransitionDAG.actualGeneratedEquiv S)
        (TransitionDAG.actualGeneratedEquiv_uses S)
        demand dmax).1 hcore
  exact
    (original_iff_transitionDAGRounding S demand dmax).2 hgenerated

/-- B09 / Theorem E, now as one exact Lean equivalence between the full
graph conjecture and the abstract splice-closed path-system conjecture. -/
theorem abstractConjecture_iff_graphConjecture :
    AbstractConjecture ↔ GraphConjecture :=
  ⟨abstractConjecture_implies_graphConjecture,
    graphConjecture_implies_abstractConjecture⟩

end Msverify.EstablishedBounds.Splice
