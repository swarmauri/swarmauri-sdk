import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
open scoped ENNReal
namespace swarmauri_similarity_overlapcoefficient
variable {X : Type*} [DecidableEq X]
abbrev Sample (X : Type*) := {s : Finset X // s.Nonempty}
variable (x y : Sample X)
noncomputable def s := ((x.val ∩ y.val).card : ℝ) / min (x.val.card : ℝ) (y.val.card : ℝ)
theorem similarity_B_unit_range : 0 ≤ s x y ∧ s x y ≤ 1 := by
  unfold s
  constructor
  · positivity
  · apply div_le_one_of_le₀ _ (by positivity)
    apply le_min
    · exact_mod_cast Finset.card_le_card (Finset.inter_subset_left (s₁:=x.val) (s₂:=y.val))
    · exact_mod_cast Finset.card_le_card (Finset.inter_subset_right (s₁:=x.val) (s₂:=y.val))
theorem similarity_B_unit_diagonal : s x x = 1 := by
  have h := Finset.card_pos.mpr x.property
  simp [s,ne_of_gt h]
theorem similarity_B_symmetry : s x y = s y x := by unfold s; rw [Finset.inter_comm,min_comm]
theorem dissimilarity_U_nonnegative : 0 ≤ 1 - s x y := sub_nonneg.mpr (similarity_B_unit_range x y).2
theorem dissimilarity_U_zero_diagonal : 1 - s x x = 0 := by rw [similarity_B_unit_diagonal, sub_self]
theorem dissimilarity_U_symmetry : 1 - s x y = 1 - s y x := by rw [similarity_B_symmetry]
#print axioms similarity_B_unit_range
#print axioms similarity_B_unit_diagonal
#print axioms similarity_B_symmetry
#print axioms dissimilarity_U_nonnegative
#print axioms dissimilarity_U_zero_diagonal
#print axioms dissimilarity_U_symmetry

-- Explicit two-bin witness for the complement on indicator vectors.
theorem triangle_counterexample :
    let cost := fun (a b : ℝ × ℝ) => 1 - (min a.1 b.1 + min a.2 b.2) / (min (a.1+a.2) (b.1+b.2))
    let a : ℝ × ℝ := (1,0)
    let b : ℝ × ℝ := (1,1)
    let c : ℝ × ℝ := (0,1)
    cost a c > cost a b + cost b c := by norm_num [min_def]

#print axioms triangle_counterexample
end swarmauri_similarity_overlapcoefficient
