import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
open scoped ENNReal
namespace swarmauri_distance_jaccard_index
-- Steinhaus transform. For finite-set indicators under L1 the numerator
-- is twice the symmetric difference size and the denominator twice the union size.
variable {X : Type*} [NormedAddCommGroup X]
noncomputable def d (x y : X) := 2 * ‖x-y‖ / (‖x‖+‖y‖+‖x-y‖)
variable (x y z : X)
theorem distance_M_nonnegative : 0 ≤ d x y := by unfold d; positivity
theorem distance_M_zero_diagonal : d x x = 0 := by simp [d]
theorem distance_M_symmetry : d x y = d y x := by unfold d; rw [norm_sub_rev,add_comm ‖x‖]
theorem distance_M_separation (h : d x y = 0) : x = y := by
  by_contra hn
  have hp : 0 < ‖x-y‖ := norm_pos_iff.mpr (sub_ne_zero.mpr hn)
  have : 0 < d x y := by unfold d; positivity
  exact this.ne' h
theorem bound : d x y ≤ 1 := by
  apply div_le_one_of_le₀ _ (by positivity)
  linarith [norm_sub_le x y]
theorem distance_M_triangle : d x z ≤ d x y + d y z := by
  by_cases e : x = z
  · subst z; rw [distance_M_zero_diagonal]; exact add_nonneg (distance_M_nonnegative _ _) (distance_M_nonnegative _ _)
  have a : 0 < ‖x-z‖ := norm_pos_iff.mpr (sub_ne_zero.mpr e)
  have b := norm_sub_le_norm_sub_add_norm_sub x y z
  have c : ‖y‖ ≤ ‖z‖ + ‖y-z‖ := by simpa [sub_add_cancel, add_comm] using norm_add_le (y-z) z
  have g : ‖y‖ ≤ ‖x‖ + ‖x-y‖ := by rw [norm_sub_rev]; simpa [add_comm] using norm_add_le (y-x) x
  let t := ‖x‖ + ‖z‖ + (‖x-y‖ + ‖y-z‖)
  have step (u v : X) (h : ‖u‖+‖v‖+‖u-v‖ ≤ t) : 2*‖u-v‖/t ≤ d u v := by
    by_cases k : u = v
    · subst v; simp [d]
    have hp := norm_pos_iff.mpr (sub_ne_zero.mpr k)
    exact div_le_div_of_nonneg_left (by positivity) (by positivity) h
  refine le_trans ?_ (add_le_add (step x y (by unfold t; linarith)) (step y z (by unfold t; linarith)))
  rw [← add_div]
  unfold d t
  apply (div_le_div_iff₀ (by positivity) (by linarith [norm_nonneg x,norm_nonneg z])).mpr
  nlinarith [mul_le_mul_of_nonneg_left b (add_nonneg (norm_nonneg x) (norm_nonneg z))]

variable {R : Type*} (f : R → X) (a b c : R)
theorem distance_P_nonnegative : 0 ≤ d (f a) (f b) := distance_M_nonnegative _ _
theorem distance_P_zero_diagonal : d (f a) (f a) = 0 := distance_M_zero_diagonal _
theorem distance_P_symmetry : d (f a) (f b) = d (f b) (f a) := distance_M_symmetry _ _
theorem distance_P_triangle : d (f a) (f c) ≤ d (f a) (f b) + d (f b) (f c) := distance_M_triangle _ _ _
noncomputable def s := 1 - d (f a) (f b)
theorem similarity_B_unit_range : 0 ≤ s f a b ∧ s f a b ≤ 1 := ⟨sub_nonneg.mpr (bound _ _),sub_le_self _ (distance_M_nonnegative _ _)⟩
theorem similarity_B_unit_diagonal : s f a a = 1 := by simp [s,d]
theorem similarity_B_symmetry : s f a b = s f b a := by unfold s; rw [distance_M_symmetry]

#print axioms distance_M_nonnegative
#print axioms distance_M_zero_diagonal
#print axioms distance_M_symmetry
#print axioms distance_M_separation
#print axioms bound
#print axioms distance_M_triangle
#print axioms distance_P_nonnegative
#print axioms distance_P_zero_diagonal
#print axioms distance_P_symmetry
#print axioms distance_P_triangle
#print axioms similarity_B_unit_range
#print axioms similarity_B_unit_diagonal
#print axioms similarity_B_symmetry
end swarmauri_distance_jaccard_index
