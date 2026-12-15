import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
open scoped ENNReal
namespace swarmauri_similarity_braycurtis
variable {X : Type*} [NormedAddCommGroup X]
noncomputable def d (x y : X) := ‖x-y‖ / (‖x‖+‖y‖)
variable (x y : X)
theorem dissimilarity_D_nonnegative : 0 ≤ d x y := div_nonneg (norm_nonneg _) (add_nonneg (norm_nonneg _) (norm_nonneg _))
theorem bound : d x y ≤ 1 := div_le_one_of_le₀ (norm_sub_le x y) (add_nonneg (norm_nonneg _) (norm_nonneg _))
theorem dissimilarity_D_zero_diagonal : d x x = 0 := by simp [d]
theorem dissimilarity_D_symmetry : d x y = d y x := by unfold d; rw [norm_sub_rev,add_comm]
theorem dissimilarity_D_separation (h : d x y = 0) : x = y := by
  by_cases hx : x = 0
  · subst x; simp [d] at h; exact h.symm
  have hn := add_pos_of_pos_of_nonneg (norm_pos_iff.mpr hx) (norm_nonneg y)
  simpa [d, hn.ne', sub_eq_zero] using h

noncomputable def s (x y : X) := 1 - d x y
theorem similarity_S_unit_range : 0 ≤ s x y ∧ s x y ≤ 1 :=
  ⟨sub_nonneg.mpr (bound x y), sub_le_self _ (dissimilarity_D_nonnegative x y)⟩
theorem similarity_S_unit_diagonal : s x x = 1 := by simp [s,d]
theorem similarity_S_unit_separation (h : s x y = 1) : x = y :=
  dissimilarity_D_separation x y (by simpa [s] using h)
theorem similarity_S_symmetry : s x y = s y x := by unfold s; rw [dissimilarity_D_symmetry]
theorem coordinate_identity (a b : ℝ) :
    a + b - |a - b| = 2 * min a b := by
  rcases le_total a b with h | h
  · rw [min_eq_left h,abs_of_nonpos (sub_nonpos.mpr h)]; ring
  · rw [min_eq_right h,abs_of_nonneg (sub_nonneg.mpr h)]; ring

#print axioms dissimilarity_D_nonnegative
#print axioms bound
#print axioms dissimilarity_D_zero_diagonal
#print axioms dissimilarity_D_symmetry
#print axioms dissimilarity_D_separation
#print axioms similarity_S_unit_range
#print axioms similarity_S_unit_diagonal
#print axioms similarity_S_unit_separation
#print axioms similarity_S_symmetry
#print axioms coordinate_identity

-- Explicit two-bin witness for the complement on indicator vectors.
theorem triangle_counterexample :
    let cost := fun (a b : ℝ × ℝ) => 1 - (2 * min a.1 b.1 + 2 * min a.2 b.2) / (a.1 + a.2 + b.1 + b.2)
    let a : ℝ × ℝ := (1,0)
    let b : ℝ × ℝ := (1,1)
    let c : ℝ × ℝ := (0,1)
    cost a c > cost a b + cost b c := by norm_num [min_def]

#print axioms triangle_counterexample
end swarmauri_similarity_braycurtis
