import Mathlib.Analysis.Normed.Lp.PiLp
open scoped ENNReal
namespace swarmauri_metric_discrete
variable {X : Type*} (r : X → X → Prop) [DecidableRel r]
def d (x y : X) : ℝ := if r x y then 0 else 1
variable (h : Equivalence r) (x y z : X)
theorem relation_nonnegative : 0 ≤ d r x y := by unfold d; split <;> simp
include h in
theorem relation_zero_diagonal : d r x x = 0 := if_pos (h.refl x)
include h in
theorem relation_symmetry : d r x y = d r y x := by
  have e : r x y ↔ r y x := ⟨fun a => h.symm a, fun a => h.symm a⟩
  simp only [d, e]
include h in
theorem relation_triangle : d r x z ≤ d r x y + d r y z := by
  have bound : d r x z ≤ 1 := by unfold d; split <;> simp
  by_cases a : r x y
  · by_cases b : r y z
    · simp [d, a, b, h.trans a b]
    · rw [show d r x y = 0 from if_pos a, show d r y z = 1 from if_neg b, zero_add]
      exact bound
  · rw [show d r x y = 1 from if_neg a]
    exact bound.trans (le_add_of_nonneg_right (relation_nonnegative r y z))

variable [DecidableEq X]
theorem distance_M_nonnegative : 0 ≤ d Eq x y := relation_nonnegative Eq x y
theorem distance_M_zero_diagonal : d Eq x x = 0 := if_pos rfl
theorem distance_M_separation : d Eq x y = 0 → x = y := by simp [d]
theorem distance_M_symmetry : d Eq x y = d Eq y x := relation_symmetry Eq (⟨fun _ => rfl, Eq.symm, Eq.trans⟩) x y
theorem distance_M_triangle : d Eq x z ≤ d Eq x y + d Eq y z := relation_triangle Eq (⟨fun _ => rfl, Eq.symm, Eq.trans⟩) x y z

#print axioms relation_nonnegative
#print axioms relation_zero_diagonal
#print axioms relation_symmetry
#print axioms relation_triangle
#print axioms distance_M_nonnegative
#print axioms distance_M_zero_diagonal
#print axioms distance_M_separation
#print axioms distance_M_symmetry
#print axioms distance_M_triangle
end swarmauri_metric_discrete
