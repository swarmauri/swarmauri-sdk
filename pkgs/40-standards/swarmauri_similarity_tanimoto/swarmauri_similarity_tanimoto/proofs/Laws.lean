import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
open scoped ENNReal
namespace swarmauri_similarity_tanimoto
open scoped RealInnerProductSpace
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
structure Cone (V : Type*) [NormedAddCommGroup V] [InnerProductSpace ℝ V] where
  carrier : Set V
  positive : ∀ x ∈ carrier, ∀ y ∈ carrier, 0 ≤ ⟪x,y⟫
variable {K : Cone V}
abbrev Point (K : Cone V) := {x : V // x ∈ K.carrier ∧ x ≠ 0}
variable (x y : Point K)
noncomputable def den := ‖x.val‖^2 + ‖y.val‖^2 - ⟪x.val,y.val⟫
noncomputable def s := ⟪x.val,y.val⟫ / den x y
theorem positive : 0 < den x y := by
  unfold den
  nlinarith [norm_sub_sq_real x.val y.val, sq_nonneg ‖x.val - y.val‖,
    sq_pos_of_pos (norm_pos_iff.mpr x.property.2),sq_nonneg ‖y.val‖]
theorem similarity_S_unit_range : 0 ≤ s x y ∧ s x y ≤ 1 := by
  refine ⟨div_nonneg (K.positive _ x.property.1 _ y.property.1) (positive x y).le,
    (div_le_one (positive x y)).mpr ?_⟩
  unfold den
  nlinarith [norm_sub_sq_real x.val y.val, sq_nonneg ‖x.val - y.val‖]
theorem similarity_S_unit_diagonal : s x x = 1 := by
  apply (div_eq_one_iff_eq (positive x x).ne').mpr
  simp [den,real_inner_self_eq_norm_sq]
theorem similarity_S_unit_separation (he : s x y = 1) : x = y := by
  have e := (div_eq_one_iff_eq (positive x y).ne').mp he
  unfold den at e
  apply Subtype.ext
  apply sub_eq_zero.mp
  apply norm_eq_zero.mp
  nlinarith [norm_sub_sq_real x.val y.val]
theorem similarity_S_symmetry : s x y = s y x := by
  unfold s den
  rw [real_inner_comm y.val x.val,add_comm]
theorem dissimilarity_D_nonnegative : 0 ≤ 1 - s x y := sub_nonneg.mpr (similarity_S_unit_range x y).2
theorem dissimilarity_D_zero_diagonal : 1 - s x x = 0 := by rw [similarity_S_unit_diagonal, sub_self]
theorem dissimilarity_D_symmetry : 1 - s x y = 1 - s y x := by rw [similarity_S_symmetry]
theorem dissimilarity_D_separation (h : 1 - s x y = 0) : x = y :=
  similarity_S_unit_separation x y (sub_eq_zero.mp h).symm
#print axioms positive
#print axioms similarity_S_unit_range
#print axioms similarity_S_unit_diagonal
#print axioms similarity_S_unit_separation
#print axioms similarity_S_symmetry
#print axioms dissimilarity_D_nonnegative
#print axioms dissimilarity_D_zero_diagonal
#print axioms dissimilarity_D_symmetry
#print axioms dissimilarity_D_separation
end swarmauri_similarity_tanimoto
