import Mathlib.Analysis.Normed.Lp.PiLp
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
open scoped ENNReal
namespace swarmauri_pseudometric_wasserstein
-- CDF steps on one common finite sorted grid, encoded by their interval-width
-- weighted heights. The L1 distance is the area between step functions.
variable {n : ℕ}
abbrev CDF (n : ℕ) := PiLp 1 (fun _ : Fin n => ℝ)
variable {R : Type*} (cdf : R → CDF n) (u v w : R)
theorem distance_P_nonnegative : 0 ≤ dist (cdf u) (cdf v) := dist_nonneg
theorem distance_P_zero_diagonal : dist (cdf u) (cdf u) = 0 := dist_self _
theorem distance_P_symmetry : dist (cdf u) (cdf v) = dist (cdf v) (cdf u) := dist_comm _ _
theorem distance_P_triangle : dist (cdf u) (cdf w) ≤ dist (cdf u) (cdf v) + dist (cdf v) (cdf w) := dist_triangle _ _ _
variable (x y : CDF n)
theorem similarity_B_unit_range : 0 ≤ 1 / (1 + dist x y) ∧ 1 / (1 + dist x y) ≤ 1 :=
  ⟨div_nonneg zero_le_one (add_nonneg zero_le_one dist_nonneg),
   div_le_one_of_le₀ (le_add_of_nonneg_right dist_nonneg) (add_nonneg zero_le_one dist_nonneg)⟩
theorem similarity_B_unit_diagonal : 1 / (1 + dist x x) = 1 := by simp
theorem similarity_B_symmetry : 1 / (1 + dist x y) = 1 / (1 + dist y x) := by rw [dist_comm]
#print axioms distance_P_nonnegative
#print axioms distance_P_zero_diagonal
#print axioms distance_P_symmetry
#print axioms distance_P_triangle
#print axioms similarity_B_unit_range
#print axioms similarity_B_unit_diagonal
#print axioms similarity_B_symmetry
end swarmauri_pseudometric_wasserstein
