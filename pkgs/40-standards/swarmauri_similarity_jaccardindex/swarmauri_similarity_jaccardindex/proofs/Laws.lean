import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
open scoped ENNReal
namespace swarmauri_similarity_jaccardindex
-- Steinhaus transform. For finite-set indicators under L1 the numerator
-- is twice the symmetric difference size and the denominator twice the union size.
variable {X : Type*} [NormedAddCommGroup X]
noncomputable def d (x y : X) := 2 * ‖x-y‖ / (‖x‖+‖y‖+‖x-y‖)
variable (x y z : X)
theorem dissimilarity_M_nonnegative : 0 ≤ d x y := by unfold d; positivity
theorem dissimilarity_M_zero_diagonal : d x x = 0 := by simp [d]
theorem dissimilarity_M_symmetry : d x y = d y x := by unfold d; rw [norm_sub_rev,add_comm ‖x‖]
theorem dissimilarity_M_separation (h : d x y = 0) : x = y := by
  by_contra hn
  have hp : 0 < ‖x-y‖ := norm_pos_iff.mpr (sub_ne_zero.mpr hn)
  have : 0 < d x y := by unfold d; positivity
  exact this.ne' h
theorem bound : d x y ≤ 1 := by
  apply div_le_one_of_le₀ _ (by positivity)
  linarith [norm_sub_le x y]
theorem dissimilarity_M_triangle : d x z ≤ d x y + d y z := by
  by_cases e : x = z
  · subst z; rw [dissimilarity_M_zero_diagonal]; exact add_nonneg (dissimilarity_M_nonnegative _ _) (dissimilarity_M_nonnegative _ _)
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

noncomputable def s := 1 - d x y
theorem similarity_S_unit_range : 0 ≤ s x y ∧ s x y ≤ 1 := ⟨sub_nonneg.mpr (bound x y), sub_le_self _ (dissimilarity_M_nonnegative x y)⟩
theorem similarity_S_unit_diagonal : s x x = 1 := by simp [s,d]
theorem similarity_S_unit_separation (h : s x y = 1) : x = y := dissimilarity_M_separation x y (by simpa [s] using h)
theorem similarity_S_symmetry : s x y = s y x := by unfold s; rw [dissimilarity_M_symmetry]

#print axioms dissimilarity_M_nonnegative
#print axioms dissimilarity_M_zero_diagonal
#print axioms dissimilarity_M_symmetry
#print axioms dissimilarity_M_separation
#print axioms bound
#print axioms dissimilarity_M_triangle
#print axioms similarity_S_unit_range
#print axioms similarity_S_unit_diagonal
#print axioms similarity_S_unit_separation
#print axioms similarity_S_symmetry
end swarmauri_similarity_jaccardindex
