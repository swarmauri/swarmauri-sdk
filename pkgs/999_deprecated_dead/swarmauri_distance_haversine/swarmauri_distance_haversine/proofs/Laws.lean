import Mathlib.Geometry.Euclidean.Angle.Unoriented.TriangleInequality
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
open scoped ENNReal
namespace swarmauri_distance_haversine
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
abbrev Point (V : Type*) [Norm V] := {v : V // ‖v‖ = 1}
variable (x y z : Point V)
noncomputable def a := InnerProductGeometry.angle x.val y.val
theorem diag : a x x = 0 := by
  have hx : x.val ≠ 0 := by
    intro h
    have he : (0 : ℝ) = 1 := by simpa [h] using x.property
    exact zero_ne_one he
  exact InnerProductGeometry.angle_self hx

noncomputable def d := (6371 : ℝ) * a x y
theorem distance_M_nonnegative : 0 ≤ d x y := mul_nonneg (by norm_num) (InnerProductGeometry.angle_nonneg _ _)
theorem distance_M_triangle : d x z ≤ d x y + d y z := by
  unfold d
  rw [← mul_add]
  exact mul_le_mul_of_nonneg_left (InnerProductGeometry.angle_le_angle_add_angle _ _ _) (by norm_num)
theorem d_zero : d x y = 0 ↔ a x y = 0 := by unfold d; simp

theorem distance_M_zero_diagonal : d x x = 0 := (d_zero x x).mpr (diag x)
theorem distance_M_separation (e : d x y = 0) : x = y :=
  Subtype.ext (InnerProductGeometry.eq_of_angle_eq_zero_of_norm_eq ((d_zero x y).mp e) (x.property.trans y.property.symm))
theorem distance_M_symmetry : d x y = d y x := by
  have h : a x y = a y x := InnerProductGeometry.angle_comm _ _
  unfold d; rw [h]
variable {R : Type*} (f : R → Point V) (u v w : R)
theorem distance_P_nonnegative : 0 ≤ d (f u) (f v) := distance_M_nonnegative _ _
theorem distance_P_zero_diagonal : d (f u) (f u) = 0 := distance_M_zero_diagonal _
theorem distance_P_symmetry : d (f u) (f v) = d (f v) (f u) := distance_M_symmetry _ _
theorem distance_P_triangle : d (f u) (f w) ≤ d (f u) (f v) + d (f v) (f w) := distance_M_triangle _ _ _

#print axioms diag
#print axioms distance_M_nonnegative
#print axioms distance_M_triangle
#print axioms d_zero
#print axioms distance_M_zero_diagonal
#print axioms distance_M_separation
#print axioms distance_M_symmetry
#print axioms distance_P_nonnegative
#print axioms distance_P_zero_diagonal
#print axioms distance_P_symmetry
#print axioms distance_P_triangle
end swarmauri_distance_haversine
