import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
open scoped ENNReal
namespace swarmauri_similarity_cosine
open scoped RealInnerProductSpace
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
abbrev UnitDir (V : Type*) [Norm V] := {x : V // ‖x‖ = 1}
noncomputable def s (x y : UnitDir V) : ℝ := ⟪x.val, y.val⟫
variable (x y : UnitDir V)
theorem raw_bound : |s x y| ≤ 1 := by
  simpa [s, x.property, y.property] using abs_real_inner_le_norm x.val y.val


theorem similarity_C_symmetry : s x y = s y x := real_inner_comm _ _
theorem similarity_C_unit_diagonal : s x x = 1 := by
  simp [s, real_inner_self_eq_norm_sq, x.property]

theorem similarity_C_signed_range : -1 ≤ s x y ∧ s x y ≤ 1 := abs_le.mp (raw_bound x y)

theorem dissimilarity_U_nonnegative : 0 ≤ 1 - s x y := sub_nonneg.mpr (similarity_C_signed_range x y).2
theorem dissimilarity_U_zero_diagonal : 1 - s x x = 0 := by rw [similarity_C_unit_diagonal, sub_self]
theorem dissimilarity_U_symmetry : 1 - s x y = 1 - s y x := by rw [similarity_C_symmetry]

#print axioms raw_bound
#print axioms similarity_C_symmetry
#print axioms similarity_C_unit_diagonal
#print axioms similarity_C_signed_range
#print axioms dissimilarity_U_nonnegative
#print axioms dissimilarity_U_zero_diagonal
#print axioms dissimilarity_U_symmetry

-- Unit vectors (1,0), (3/5,4/5), (0,1) in the Euclidean plane.
theorem triangle_counterexample :
    let dot := fun (a b : ℝ × ℝ) => a.1*b.1 + a.2*b.2
    let a : ℝ × ℝ := (1,0)
    let b : ℝ × ℝ := (3/5,4/5)
    let c : ℝ × ℝ := (0,1)
    dot a a = 1 ∧ dot b b = 1 ∧ dot c c = 1 ∧
      1-dot a c > (1-dot a b) + (1-dot b c) := by norm_num

#print axioms triangle_counterexample
end swarmauri_similarity_cosine
