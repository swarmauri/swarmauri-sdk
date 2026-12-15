import Mathlib.Analysis.Normed.Lp.PiLp
open scoped ENNReal
namespace swarmauri_pseudometric_functiondifference
variable {X Y : Type*} [MetricSpace Y] (encode : X → Y) (x y z : X)
theorem distance_P_nonnegative : 0 ≤ dist (encode x) (encode y) := dist_nonneg
theorem distance_P_zero_diagonal : dist (encode x) (encode x) = 0 := dist_self _
theorem distance_P_symmetry : dist (encode x) (encode y) = dist (encode y) (encode x) := dist_comm _ _
theorem distance_P_triangle : dist (encode x) (encode z) ≤ dist (encode x) (encode y) + dist (encode y) (encode z) := dist_triangle _ _ _

#print axioms distance_P_nonnegative
#print axioms distance_P_zero_diagonal
#print axioms distance_P_symmetry
#print axioms distance_P_triangle
end swarmauri_pseudometric_functiondifference
