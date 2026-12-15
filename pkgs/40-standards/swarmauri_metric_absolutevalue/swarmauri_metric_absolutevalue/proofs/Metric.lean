import Mathlib.Basic.Real.Basic
namespace swarmauri_metric_absolutevalue
def d (x y : ℝ) := |x - y|
theorem distance_M_nonnegative (x y : ℝ) : 0 ≤ d x y := abs_nonneg _
theorem distance_M_zero_diagonal (x : ℝ) : d x x = 0 := by simp [d]
theorem distance_M_separation (x y : ℝ) : d x y = 0 → x = y := by simp [d, sub_eq_zero]
theorem distance_M_symmetry (x y : ℝ) : d x y = d y x := abs_sub_comm _ _
theorem distance_M_triangle (x y z : ℝ) : d x z ≤ d x y + d y z := abs_sub_le _ _ _
#print axioms distance_M_nonnegative
#print axioms distance_M_zero_diagonal
#print axioms distance_M_separation
#print axioms distance_M_symmetry
#print axioms distance_M_triangle
end swarmauri_metric_absolutevalue

