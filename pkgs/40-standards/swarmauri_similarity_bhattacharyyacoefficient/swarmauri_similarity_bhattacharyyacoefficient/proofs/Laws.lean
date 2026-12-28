import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
open scoped ENNReal
namespace swarmauri_similarity_bhattacharyyacoefficient
open scoped RealInnerProductSpace
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
structure Cone (V : Type*) [NormedAddCommGroup V] [InnerProductSpace ℝ V] where
  carrier : Set V
  positive : ∀ x ∈ carrier, ∀ y ∈ carrier, 0 ≤ ⟪x,y⟫
variable {K : Cone V}
abbrev Root (K : Cone V) := {x : V // x ∈ K.carrier ∧ ‖x‖ = 1}
noncomputable def s (x y : Root K) : ℝ := ⟪x.val, y.val⟫
variable (x y : Root K)
theorem raw_bound : |s x y| ≤ 1 := by
  simpa [s, x.property.2, y.property.2] using abs_real_inner_le_norm x.val y.val


theorem similarity_S_symmetry : s x y = s y x := real_inner_comm _ _
theorem similarity_S_unit_diagonal : s x x = 1 := by
  simp [s, real_inner_self_eq_norm_sq, x.property.2]

theorem similarity_S_unit_range : 0 ≤ s x y ∧ s x y ≤ 1 :=
  ⟨K.positive _ x.property.1 _ y.property.1, (abs_le.mp (raw_bound x y)).2⟩
theorem similarity_S_unit_separation (h : s x y = 1) : x = y := by
  apply Subtype.ext
  apply sub_eq_zero.mp
  apply norm_eq_zero.mp
  have q := norm_sub_sq_real x.val y.val
  unfold s at h
  rw [x.property.2, y.property.2, h] at q
  nlinarith

theorem dissimilarity_D_nonnegative : 0 ≤ 1 - s x y := sub_nonneg.mpr (similarity_S_unit_range x y).2
theorem dissimilarity_D_zero_diagonal : 1 - s x x = 0 := by rw [similarity_S_unit_diagonal, sub_self]
theorem dissimilarity_D_symmetry : 1 - s x y = 1 - s y x := by rw [similarity_S_symmetry]

theorem dissimilarity_D_separation (h : 1 - s x y = 0) : x = y :=
  similarity_S_unit_separation x y (sub_eq_zero.mp h).symm

#print axioms raw_bound
#print axioms similarity_S_symmetry
#print axioms similarity_S_unit_diagonal
#print axioms similarity_S_unit_range
#print axioms similarity_S_unit_separation
#print axioms dissimilarity_D_nonnegative
#print axioms dissimilarity_D_zero_diagonal
#print axioms dissimilarity_D_symmetry
#print axioms dissimilarity_D_separation
end swarmauri_similarity_bhattacharyyacoefficient
