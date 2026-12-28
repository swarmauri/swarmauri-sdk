import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
open scoped ENNReal
namespace swarmauri_semimetric_sorensen_dice
variable {X : Type*} [NormedAddCommGroup X]
noncomputable def d (x y : X) := ‖x-y‖ / (‖x‖+‖y‖)
variable (x y : X)
theorem distance_D_nonnegative : 0 ≤ d x y := div_nonneg (norm_nonneg _) (add_nonneg (norm_nonneg _) (norm_nonneg _))
theorem bound : d x y ≤ 1 := div_le_one_of_le₀ (norm_sub_le x y) (add_nonneg (norm_nonneg _) (norm_nonneg _))
theorem distance_D_zero_diagonal : d x x = 0 := by simp [d]
theorem distance_D_symmetry : d x y = d y x := by unfold d; rw [norm_sub_rev,add_comm]
theorem distance_D_separation (h : d x y = 0) : x = y := by
  by_cases hx : x = 0
  · subst x; simp [d] at h; exact h.symm
  have hn := add_pos_of_pos_of_nonneg (norm_pos_iff.mpr hx) (norm_nonneg y)
  simpa [d, hn.ne', sub_eq_zero] using h

variable {R : Type*} (f : R → X) (a b : R)
theorem distance_U_nonnegative : 0 ≤ d (f a) (f b) := distance_D_nonnegative _ _
theorem distance_U_zero_diagonal : d (f a) (f a) = 0 := distance_D_zero_diagonal _
theorem distance_U_symmetry : d (f a) (f b) = d (f b) (f a) := distance_D_symmetry _ _

#print axioms distance_D_nonnegative
#print axioms bound
#print axioms distance_D_zero_diagonal
#print axioms distance_D_symmetry
#print axioms distance_D_separation
#print axioms distance_U_nonnegative
#print axioms distance_U_zero_diagonal
#print axioms distance_U_symmetry
end swarmauri_semimetric_sorensen_dice
