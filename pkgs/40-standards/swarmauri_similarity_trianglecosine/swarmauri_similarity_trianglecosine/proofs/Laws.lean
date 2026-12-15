import Mathlib.Geometry.Euclidean.Angle.Unoriented.TriangleInequality
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
open scoped ENNReal
namespace swarmauri_similarity_trianglecosine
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

noncomputable def d := a x y / Real.pi
theorem dissimilarity_M_nonnegative : 0 ≤ d x y := div_nonneg (InnerProductGeometry.angle_nonneg _ _) Real.pi_pos.le
theorem dissimilarity_M_triangle : d x z ≤ d x y + d y z := by
  unfold d
  rw [← add_div]
  exact div_le_div_of_nonneg_right (InnerProductGeometry.angle_le_angle_add_angle _ _ _) Real.pi_pos.le
theorem d_zero : d x y = 0 ↔ a x y = 0 := by simp [d,Real.pi_ne_zero]
noncomputable def s := 1 - d x y
theorem similarity_B_unit_range : 0 ≤ s x y ∧ s x y ≤ 1 :=
  ⟨sub_nonneg.mpr ((div_le_one Real.pi_pos).mpr (InnerProductGeometry.angle_le_pi _ _)),
    sub_le_self _ (dissimilarity_M_nonnegative _ _)⟩

theorem dissimilarity_M_zero_diagonal : d x x = 0 := (d_zero x x).mpr (diag x)
theorem dissimilarity_M_separation (e : d x y = 0) : x = y :=
  Subtype.ext (InnerProductGeometry.eq_of_angle_eq_zero_of_norm_eq ((d_zero x y).mp e) (x.property.trans y.property.symm))
theorem dissimilarity_M_symmetry : d x y = d y x := by
  have h : a x y = a y x := InnerProductGeometry.angle_comm _ _
  unfold d; rw [h]
variable {R : Type*} (f : R → Point V) (u v w : R)
theorem dissimilarity_P_nonnegative : 0 ≤ d (f u) (f v) := dissimilarity_M_nonnegative _ _
theorem dissimilarity_P_zero_diagonal : d (f u) (f u) = 0 := dissimilarity_M_zero_diagonal _
theorem dissimilarity_P_symmetry : d (f u) (f v) = d (f v) (f u) := dissimilarity_M_symmetry _ _
theorem dissimilarity_P_triangle : d (f u) (f w) ≤ d (f u) (f v) + d (f v) (f w) := dissimilarity_M_triangle _ _ _

theorem similarity_B_symmetry : s x y = s y x := by unfold s; rw [dissimilarity_M_symmetry]
theorem similarity_B_unit_diagonal : s x x = 1 := by simp [s,dissimilarity_M_zero_diagonal]

#print axioms diag
#print axioms dissimilarity_M_nonnegative
#print axioms dissimilarity_M_triangle
#print axioms d_zero
#print axioms similarity_B_unit_range
#print axioms dissimilarity_M_zero_diagonal
#print axioms dissimilarity_M_separation
#print axioms dissimilarity_M_symmetry
#print axioms dissimilarity_P_nonnegative
#print axioms dissimilarity_P_zero_diagonal
#print axioms dissimilarity_P_symmetry
#print axioms dissimilarity_P_triangle
#print axioms similarity_B_symmetry
#print axioms similarity_B_unit_diagonal
end swarmauri_similarity_trianglecosine
