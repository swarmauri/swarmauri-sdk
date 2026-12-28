import Mathlib.Topology.MetricSpace.Closeds

namespace SwarmauriProofs

structure MetricAxioms {X : Type*} (d : X → X → ℝ) : Prop where
  nonnegative : ∀ x y, 0 ≤ d x y
  separates : ∀ x y, d x y = 0 ↔ x = y
  symmetric : ∀ x y, d x y = d y x
  triangle : ∀ x y z, d x z ≤ d x y + d y z

section Frechet

variable {X : Type*} [MetricSpace X]

-- Threshold form: the heads are the current matched points.
-- Each step advances the left input, the right input, or both.
inductive Coupled (radius : ℝ) : X → List X → X → List X → Prop
  | done {a b} : dist a b ≤ radius → Coupled radius a [] b []
  | left {a a' xs b bs} :
      dist a b ≤ radius → Coupled radius a' xs b bs →
      Coupled radius a (a' :: xs) b bs
  | right {a xs b b' bs} :
      dist a b ≤ radius → Coupled radius a xs b' bs →
      Coupled radius a xs b (b' :: bs)
  | both {a a' xs b b' bs} :
      dist a b ≤ radius → Coupled radius a' xs b' bs →
      Coupled radius a (a' :: xs) b (b' :: bs)

theorem zero_stutter_coupling (x : X) : Coupled 0 x [] x [x] :=
  Coupled.right (by simp) (Coupled.done (by simp))

theorem raw_traces_fail_zero_separation (x : X) :
    ∃ xs bs : List X, xs ≠ bs ∧ Coupled 0 x xs x bs := by
  exact ⟨[], [x], by simp, zero_stutter_coupling x⟩

theorem coupled_radius_nonnegative {r : ℝ} {a b : X} {xs bs : List X}
    (h : Coupled r a xs b bs) : 0 ≤ r := by
  cases h with
  | done h => exact le_trans dist_nonneg h
  | left h _ => exact le_trans dist_nonneg h
  | right h _ => exact le_trans dist_nonneg h
  | both h _ => exact le_trans dist_nonneg h

theorem coupled_symmetric {r : ℝ} {a b : X} {xs bs : List X}
    (h : Coupled r a xs b bs) : Coupled r b bs a xs := by
  induction h with
  | done h => exact Coupled.done (by simpa only [dist_comm] using h)
  | left h _ ih => exact Coupled.right (by simpa only [dist_comm] using h) ih
  | right h _ ih => exact Coupled.left (by simpa only [dist_comm] using h) ih
  | both h _ ih => exact Coupled.both (by simpa only [dist_comm] using h) ih

-- This lemma applies the ambient triangle inequality after two couplings
-- have been synchronized on their shared middle trace.
theorem synchronized_coupling_bound {I : Type*} (a b c : I → X) {r s : ℝ}
    (hab : ∀ i, dist (a i) (b i) ≤ r)
    (hbc : ∀ i, dist (b i) (c i) ≤ s) :
    ∀ i, dist (a i) (c i) ≤ r + s := by
  intro i
  exact (dist_triangle (a i) (b i) (c i)).trans (add_le_add (hab i) (hbc i))


theorem coupled_head {r : ℝ} {a b : X} {xs ys : List X}
    (h : Coupled r a xs b ys) : dist a b ≤ r := by
  cases h <;> assumption

-- Hold the shared middle trace in place while either outer trace advances.
-- When both couplings advance the middle trace, synchronize those steps.
private theorem coupled_glue_aux (fuel : ℕ) {r s : ℝ} {a b c : X} {xs ys zs : List X}
    (size : xs.length + ys.length + zs.length ≤ fuel)
    (hab : Coupled r a xs b ys) (hbc : Coupled s b ys c zs) :
    Coupled (r + s) a xs c zs := by
  induction fuel generalizing a b c xs ys zs with
  | zero =>
      have hx : xs = [] := List.length_eq_zero_iff.mp (by omega)
      have hy : ys = [] := List.length_eq_zero_iff.mp (by omega)
      have hz : zs = [] := List.length_eq_zero_iff.mp (by omega)
      subst xs ys zs
      exact .done ((dist_triangle a b c).trans (add_le_add (coupled_head hab) (coupled_head hbc)))
  | succ fuel ih =>
      have fewer {n m : ℕ} (h : n < m) (hm : m ≤ fuel + 1) : n ≤ fuel := by omega
      have head := (dist_triangle a b c).trans
        (add_le_add (coupled_head hab) (coupled_head hbc))
      have firstPath := hab
      have secondPath := hbc
      cases hab with
      | done _ =>
          cases hbc with
          | done _ => exact .done head
          | right _ tail => exact .right head (ih (fewer (by simp) size) firstPath tail)
      | left _ tail =>
          exact .left head (ih (fewer (by simp) size) tail secondPath)
      | right _ tail =>
          cases hbc with
          | left _ tail' => exact ih (fewer (by simp) size) tail tail'
          | right _ tail' => exact .right head (ih (fewer (by simp) size) firstPath tail')
          | both _ tail' => exact .right head (ih (fewer (by simp; omega) size) tail tail')
      | both _ tail =>
          cases hbc with
          | left _ tail' => exact .left head (ih (fewer (by simp; omega) size) tail tail')
          | right _ tail' => exact .right head (ih (fewer (by simp) size) firstPath tail')
          | both _ tail' => exact .both head (ih (fewer (by simp; omega) size) tail tail')

theorem coupled_glue {r s : ℝ} {a b c : X} {xs ys zs : List X}
    (hab : Coupled r a xs b ys) (hbc : Coupled s b ys c zs) :
    Coupled (r + s) a xs c zs :=
  coupled_glue_aux (xs.length + ys.length + zs.length) le_rfl hab hbc

noncomputable def best (a : X) (xs : List X) (b : X) (ys : List X) : ℝ :=
  match xs, ys with
  | [], [] => dist a b
  | x :: xs, [] => max (dist a b) (best x xs b [])
  | [], y :: ys => max (dist a b) (best a [] y ys)
  | x :: xs, y :: ys =>
      max (dist a b) (min (best x xs b (y :: ys))
        (min (best a (x :: xs) y ys) (best x xs y ys)))
termination_by xs.length + ys.length
decreasing_by
  all_goals simp_wf
  omega

theorem best_le_iff (a : X) (xs : List X) (b : X) (ys : List X) (r : ℝ) :
    best a xs b ys ≤ r ↔ Coupled r a xs b ys := by
  cases xs with
  | nil =>
      cases ys with
      | nil =>
          rw [best]
          exact ⟨Coupled.done, coupled_head⟩
      | cons y ys =>
          rw [best, max_le_iff, best_le_iff a [] y ys r]
          exact ⟨fun ⟨h,t⟩ => .right h t, fun h => by cases h; exact ⟨by assumption, by assumption⟩⟩
  | cons x xs =>
      cases ys with
      | nil =>
          rw [best, max_le_iff, best_le_iff x xs b [] r]
          exact ⟨fun ⟨h,t⟩ => .left h t, fun h => by cases h; exact ⟨by assumption, by assumption⟩⟩
      | cons y ys =>
          rw [best, max_le_iff, min_le_iff, min_le_iff,
            best_le_iff x xs b (y :: ys) r, best_le_iff a (x :: xs) y ys r,
            best_le_iff x xs y ys r]
          constructor
          · rintro ⟨h,t | t | t⟩
            · exact .left h t
            · exact .right h t
            · exact .both h t
          · intro h
            cases h with
            | left hd tail => exact ⟨hd, Or.inl tail⟩
            | right hd tail => exact ⟨hd, Or.inr (Or.inl tail)⟩
            | both hd tail => exact ⟨hd, Or.inr (Or.inr tail)⟩
termination_by xs.length + ys.length
decreasing_by
  all_goals simp_wf
  omega

abbrev Trace (X : Type*) := X × List X

noncomputable def rawDistance (p q : Trace X) : ℝ :=
  best p.1 p.2 q.1 q.2

theorem raw_le_iff (p q : Trace X) (r : ℝ) :
    rawDistance p q ≤ r ↔ Coupled r p.1 p.2 q.1 q.2 :=
  best_le_iff p.1 p.2 q.1 q.2 r

theorem raw_nonnegative (p q : Trace X) : 0 ≤ rawDistance p q :=
  coupled_radius_nonnegative ((raw_le_iff p q _).mp le_rfl)

theorem coupled_refl (a : X) (xs : List X) : Coupled 0 a xs a xs := by
  induction xs generalizing a with
  | nil => exact .done (by simp)
  | cons x xs ih => exact .both (by simp) (ih x)

theorem raw_self (p : Trace X) : rawDistance p p = 0 :=
  le_antisymm ((raw_le_iff p p 0).mpr (coupled_refl p.1 p.2)) (raw_nonnegative p p)

theorem raw_symmetric (p q : Trace X) : rawDistance p q = rawDistance q p := by
  apply le_antisymm
  · exact (raw_le_iff p q _).mpr (coupled_symmetric ((raw_le_iff q p _).mp le_rfl))
  · exact (raw_le_iff q p _).mpr (coupled_symmetric ((raw_le_iff p q _).mp le_rfl))

theorem raw_triangle (p q t : Trace X) :
    rawDistance p t ≤ rawDistance p q + rawDistance q t :=
  (raw_le_iff p t _).mpr
    (coupled_glue ((raw_le_iff p q _).mp le_rfl) ((raw_le_iff q t _).mp le_rfl))

def stutterSetoid (X : Type*) [MetricSpace X] : Setoid (Trace X) where
  r p q := rawDistance p q = 0
  iseqv := {
    refl := raw_self
    symm := fun {p q} h => (raw_symmetric q p).trans h
    trans := fun {p q t} hp hq => by
      apply le_antisymm _ (raw_nonnegative p t)
      simpa [hp, hq] using raw_triangle p q t }

abbrev StutterTrace (X : Type*) [MetricSpace X] := Quotient (stutterSetoid X)

theorem raw_congr {p p' q q' : Trace X}
    (hp : rawDistance p p' = 0) (hq : rawDistance q q' = 0) :
    rawDistance p q = rawDistance p' q' := by
  have hp' := (raw_symmetric p' p).trans hp
  have hq' := (raw_symmetric q' q).trans hq
  apply le_antisymm
  · calc
      rawDistance p q ≤ rawDistance p' q := by simpa [hp] using raw_triangle p p' q
      _ ≤ rawDistance p' q' := by simpa [hq'] using raw_triangle p' q' q
  · calc
      rawDistance p' q' ≤ rawDistance p q' := by simpa [hp'] using raw_triangle p' p q'
      _ ≤ rawDistance p q := by simpa [hq] using raw_triangle p q q'

noncomputable def discreteFrechet (p q : StutterTrace X) : ℝ :=
  Quotient.liftOn₂ p q rawDistance (fun _ _ _ _ hp hq => raw_congr hp hq)

theorem discreteFrechet_axioms : MetricAxioms (discreteFrechet (X := X)) where
  nonnegative := by
    intro p q
    induction p using Quotient.inductionOn with | _ p =>
    induction q using Quotient.inductionOn with | _ q =>
    exact raw_nonnegative p q
  separates := by
    intro p q
    induction p using Quotient.inductionOn with | _ p =>
    induction q using Quotient.inductionOn with | _ q =>
    exact ⟨fun h => Quotient.sound h, fun h => Quotient.exact h⟩
  symmetric := by
    intro p q
    induction p using Quotient.inductionOn with | _ p =>
    induction q using Quotient.inductionOn with | _ q =>
    exact raw_symmetric p q
  triangle := by
    intro p q t
    induction p using Quotient.inductionOn with | _ p =>
    induction q using Quotient.inductionOn with | _ q =>
    induction t using Quotient.inductionOn with | _ t =>
    exact raw_triangle p q t

noncomputable def reduceTail (a : X) (xs : List X) : List X := by
  classical
  exact match xs with
    | [] => []
    | x :: tail => if a = x then reduceTail x tail else x :: reduceTail x tail

noncomputable def reduced (p : Trace X) : Trace X :=
  (p.1, reduceTail p.1 p.2)

theorem coupled_reduce (a : X) (xs : List X) : Coupled 0 a xs a (reduceTail a xs) := by
  classical
  induction xs generalizing a with
  | nil => exact .done (by simp)
  | cons x xs ih =>
      by_cases h : a = x
      · subst x
        simpa [reduceTail] using (Coupled.left (by simp : dist a a ≤ 0) (ih a))
      · simpa [reduceTail, h] using (Coupled.both (by simp : dist a a ≤ 0) (ih x))

theorem coupled_zero_same_reduced {a b : X} {xs ys : List X}
    (h : Coupled 0 a xs b ys) : reduced (a,xs) = reduced (b,ys) := by
  classical
  induction h with
  | done h =>
      have he := dist_eq_zero.mp (le_antisymm h dist_nonneg)
      subst_vars
      rfl
  | left h tail ih =>
      have he := dist_eq_zero.mp (le_antisymm h dist_nonneg)
      have ht := congrArg Prod.fst ih
      have hr := congrArg Prod.snd ih
      simp only [reduced] at ht hr ⊢
      subst_vars
      simp [reduceTail, hr]
  | right h tail ih =>
      have he := dist_eq_zero.mp (le_antisymm h dist_nonneg)
      have ht := congrArg Prod.fst ih
      have hr := congrArg Prod.snd ih
      simp only [reduced] at ht hr ⊢
      subst_vars
      simp [reduceTail, hr]
  | both h tail ih =>
      have he := dist_eq_zero.mp (le_antisymm h dist_nonneg)
      have ht := congrArg Prod.fst ih
      have hr := congrArg Prod.snd ih
      simp only [reduced] at ht hr ⊢
      subst_vars
      simp [reduceTail, hr]

theorem zero_iff_same_reduced (p q : Trace X) :
    rawDistance p q = 0 ↔ reduced p = reduced q := by
  constructor
  · intro h
    exact coupled_zero_same_reduced ((raw_le_iff p q 0).mp h.le)
  · intro h
    have hp := (raw_le_iff p (reduced p) 0).mpr (coupled_reduce p.1 p.2)
    have hq := (raw_le_iff q (reduced q) 0).mpr (coupled_reduce q.1 q.2)
    apply le_antisymm _ (raw_nonnegative p q)
    calc
      rawDistance p q ≤ rawDistance p (reduced p) + rawDistance (reduced p) q :=
        raw_triangle p (reduced p) q
      _ ≤ 0 := by
        rw [raw_symmetric (reduced p) q, h]
        exact add_nonpos (by simpa only [h] using hp) hq

theorem quotient_eq_iff_same_reduced (p q : Trace X) :
    Quotient.mk (stutterSetoid X) p = Quotient.mk (stutterSetoid X) q ↔
      reduced p = reduced q :=
  ⟨fun h => (zero_iff_same_reduced p q).mp (Quotient.exact h),
    fun h => Quotient.sound ((zero_iff_same_reduced p q).mpr h)⟩

end Frechet


#print axioms discreteFrechet_axioms
#print axioms coupled_glue
#print axioms quotient_eq_iff_same_reduced

end SwarmauriProofs

-- Per-property exports
namespace swarmauri_metric_discrete_frechet
open SwarmauriProofs
variable {X : Type*} [MetricSpace X]
variable (x y z : StutterTrace X)
theorem distance_M_nonnegative : 0 ≤ discreteFrechet x y := discreteFrechet_axioms.nonnegative x y
theorem distance_M_zero_diagonal : discreteFrechet x x = 0 := (discreteFrechet_axioms.separates x x).mpr rfl
theorem distance_M_separation : discreteFrechet x y = 0 → x = y := (discreteFrechet_axioms.separates x y).mp
theorem distance_M_symmetry : discreteFrechet x y = discreteFrechet y x := discreteFrechet_axioms.symmetric x y
theorem distance_M_triangle : discreteFrechet x z ≤ discreteFrechet x y + discreteFrechet y z := discreteFrechet_axioms.triangle x y z
variable (u v w : Trace X)
theorem distance_P_nonnegative : 0 ≤ rawDistance u v := raw_nonnegative u v
theorem distance_P_zero_diagonal : rawDistance u u = 0 := raw_self u
theorem distance_P_symmetry : rawDistance u v = rawDistance v u := raw_symmetric u v
theorem distance_P_triangle : rawDistance u w ≤ rawDistance u v + rawDistance v w := raw_triangle u v w
#print axioms distance_M_nonnegative
#print axioms distance_M_zero_diagonal
#print axioms distance_M_separation
#print axioms distance_M_symmetry
#print axioms distance_M_triangle
#print axioms distance_P_nonnegative
#print axioms distance_P_zero_diagonal
#print axioms distance_P_symmetry
#print axioms distance_P_triangle
end swarmauri_metric_discrete_frechet
