import Mathlib.Analysis.Normed.Lp.PiLp
open scoped ENNReal
namespace swarmauri_distance_minkowski
variable {p : ℝ≥0∞} [Fact (1 ≤ p)]
variable {n : ℕ}
variable (x y z : PiLp p (fun _ : Fin n => ℝ))
theorem distance_M_nonnegative : 0 ≤ dist x y := dist_nonneg
theorem distance_M_zero_diagonal : dist x x = 0 := dist_self _
theorem distance_M_separation : dist x y = 0 → x = y := dist_eq_zero.mp
theorem distance_M_symmetry : dist x y = dist y x := dist_comm _ _
theorem distance_M_triangle : dist x z ≤ dist x y + dist y z := dist_triangle _ _ _
theorem similarity_S_unit_range : 0 ≤ 1 / (1 + dist x y) ∧ 1 / (1 + dist x y) ≤ 1 :=
  ⟨div_nonneg zero_le_one (add_nonneg zero_le_one dist_nonneg),
   div_le_one_of_le₀ (le_add_of_nonneg_right dist_nonneg) (add_nonneg zero_le_one dist_nonneg)⟩
theorem similarity_S_unit_diagonal : 1 / (1 + dist x x) = 1 := by simp
theorem similarity_S_unit_separation (h : 1 / (1 + dist x y) = 1) : x = y := by
  have he := (div_eq_one_iff_eq (ne_of_gt (add_pos_of_pos_of_nonneg zero_lt_one dist_nonneg))).mp h
  exact dist_eq_zero.mp (add_left_cancel (show 1 + dist x y = 1 + 0 by rw [← he, add_zero]))
theorem similarity_S_symmetry : 1 / (1 + dist x y) = 1 / (1 + dist y x) := by rw [dist_comm]
#print axioms distance_M_nonnegative
#print axioms distance_M_zero_diagonal
#print axioms distance_M_separation
#print axioms distance_M_symmetry
#print axioms distance_M_triangle
#print axioms similarity_S_unit_range
#print axioms similarity_S_unit_diagonal
#print axioms similarity_S_unit_separation
#print axioms similarity_S_symmetry
end swarmauri_distance_minkowski
