import Mathlib.Basic.Real.Basic
namespace swarmauri_pseudometric_projectionpseudometricr2
variable {X : Type*}
abbrev Plane := ℝ × ℝ
variable (axis : Plane → ℝ)
def d (a : Plane → ℝ) (x y : Plane) := |a x - a y|
theorem distance_P_nonnegative (x y : Plane) : 0 ≤ d axis x y := abs_nonneg _
theorem distance_P_zero_diagonal (x : Plane) : d axis x x = 0 := by simp [d]
theorem distance_P_symmetry (x y : Plane) : d axis x y = d axis y x := abs_sub_comm _ _
theorem distance_P_triangle (x y z : Plane) : d axis x z ≤ d axis x y + d axis y z := abs_sub_le _ _ _
theorem fails_separation : d Prod.fst (0,0) (0,1) = 0 ∧ ((0,0) : Plane) ≠ (0,1) := by simp [d]
#print axioms distance_P_nonnegative
#print axioms distance_P_zero_diagonal
#print axioms distance_P_symmetry
#print axioms distance_P_triangle
#print axioms fails_separation
end swarmauri_pseudometric_projectionpseudometricr2
