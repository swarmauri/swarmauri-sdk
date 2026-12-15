import Mathlib.Analysis.Normed.Lp.PiLp
open scoped ENNReal
namespace swarmauri_semimetric_squared_euclidean
variable {n : ℕ} (x y : PiLp 2 (fun _ : Fin n => ℝ))
theorem distance_D_nonnegative : 0 ≤ dist x y ^ 2 := sq_nonneg _
theorem distance_D_zero_diagonal : dist x x ^ 2 = 0 := by simp
theorem distance_D_separation : dist x y ^ 2 = 0 → x = y := by simp
theorem distance_D_symmetry : dist x y ^ 2 = dist y x ^ 2 := by rw [dist_comm]
theorem fails_triangle : (2 : ℝ)^2 > 1^2 + 1^2 := by norm_num
#print axioms distance_D_nonnegative
#print axioms distance_D_zero_diagonal
#print axioms distance_D_separation
#print axioms distance_D_symmetry
#print axioms fails_triangle
end swarmauri_semimetric_squared_euclidean
