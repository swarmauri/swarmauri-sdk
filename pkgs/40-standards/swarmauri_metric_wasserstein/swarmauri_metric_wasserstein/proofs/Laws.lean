import Mathlib.Analysis.Normed.Lp.PiLp
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
open scoped ENNReal
namespace swarmauri_metric_wasserstein
-- CDF steps on one common finite sorted grid, encoded by their interval-width
-- weighted heights. The L1 distance is the area between step functions.
variable {n : ℕ}
abbrev CDF (n : ℕ) := PiLp 1 (fun _ : Fin n => ℝ)
variable (x y z : CDF n)
theorem distance_M_nonnegative : 0 ≤ dist x y := dist_nonneg
theorem distance_M_zero_diagonal : dist x x = 0 := dist_self _
theorem distance_M_separation : dist x y = 0 → x = y := dist_eq_zero.mp
theorem distance_M_symmetry : dist x y = dist y x := dist_comm _ _
theorem distance_M_triangle : dist x z ≤ dist x y + dist y z := dist_triangle _ _ _
#print axioms distance_M_nonnegative
#print axioms distance_M_zero_diagonal
#print axioms distance_M_separation
#print axioms distance_M_symmetry
#print axioms distance_M_triangle
end swarmauri_metric_wasserstein
