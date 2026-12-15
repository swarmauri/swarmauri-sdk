import Mathlib.Basic.Real.Basic
namespace swarmauri_pseudometric_zero
variable {X : Type*}
def d (x y : X) : ℝ := 0
theorem distance_P_nonnegative (x y : X) : 0 ≤ d x y := le_refl _
theorem distance_P_zero_diagonal (x : X) : d x x = 0 := rfl
theorem distance_P_symmetry (x y : X) : d x y = d y x := rfl
theorem distance_P_triangle (x y z : X) : d x z ≤ d x y + d y z := by simp [d]
theorem fails_separation : d true false = 0 ∧ true ≠ false := ⟨rfl, by decide⟩
#print axioms distance_P_nonnegative
#print axioms distance_P_zero_diagonal
#print axioms distance_P_symmetry
#print axioms distance_P_triangle
#print axioms fails_separation
end swarmauri_pseudometric_zero
