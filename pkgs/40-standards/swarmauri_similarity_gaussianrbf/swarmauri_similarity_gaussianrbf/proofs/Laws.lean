import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
open scoped ENNReal
namespace swarmauri_similarity_gaussianrbf
variable {X : Type*} [MetricSpace X] {γ : ℝ} (hg : 0 < γ)
noncomputable def score (γ : ℝ) (x y : X) := Real.exp (-γ * dist x y ^ 2)
local notation "s" => score γ
variable (x y : X)

include hg in
theorem similarity_S_unit_range : 0 ≤ s x y ∧ s x y ≤ 1 :=
  ⟨(Real.exp_pos _).le, Real.exp_le_one_iff.mpr (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hg.le) (sq_nonneg _))⟩
theorem similarity_S_unit_diagonal : s x x = 1 := by simp [score]
theorem similarity_S_symmetry : s x y = s y x := by unfold score; rw [dist_comm]
include hg in
theorem similarity_S_unit_separation (h : s x y = 1) : x = y := by
  simpa [score, Real.exp_eq_one_iff, hg.ne'] using h
include hg

theorem dissimilarity_D_nonnegative : 0 ≤ 1 - s x y := sub_nonneg.mpr (similarity_S_unit_range hg x y).2
theorem dissimilarity_D_zero_diagonal : 1 - s x x = 0 := by rw [similarity_S_unit_diagonal, sub_self]
theorem dissimilarity_D_symmetry : 1 - s x y = 1 - s y x := by rw [similarity_S_symmetry]

theorem dissimilarity_D_separation (h : 1 - s x y = 0) : x = y :=
  similarity_S_unit_separation hg x y (sub_eq_zero.mp h).symm

#print axioms similarity_S_unit_range
#print axioms similarity_S_unit_diagonal
#print axioms similarity_S_symmetry
#print axioms similarity_S_unit_separation
#print axioms dissimilarity_D_nonnegative
#print axioms dissimilarity_D_zero_diagonal
#print axioms dissimilarity_D_symmetry
#print axioms dissimilarity_D_separation
end swarmauri_similarity_gaussianrbf
