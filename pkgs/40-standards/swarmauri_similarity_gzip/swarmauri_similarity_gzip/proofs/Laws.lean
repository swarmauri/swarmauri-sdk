import Mathlib.Analysis.Normed.Lp.PiLp
open scoped ENNReal
namespace swarmauri_similarity_gzip
variable {X : Type*} [DecidableEq X]
noncomputable def score (cost : X → X → ℝ) (x y : X) : ℝ :=
  if x = y then 1 else max 0 (min 1 (1 - cost x y))
variable (cost : X → X → ℝ) (x y : X)
theorem similarity_B_unit_range : 0 ≤ score cost x y ∧ score cost x y ≤ 1 := by
  unfold score
  split
  · simp
  · exact ⟨le_max_left _ _, max_le zero_le_one (min_le_left _ _)⟩
theorem similarity_B_unit_diagonal : score cost x x = 1 := by simp [score]
theorem similarity_B_symmetry (h : ∀ a b, cost a b = cost b a) :
    score cost x y = score cost y x := by
  by_cases e : x = y
  · subst y; rfl
  · simp only [score, if_neg e, if_neg (Ne.symm e), h x y]
#print axioms similarity_B_unit_range
#print axioms similarity_B_unit_diagonal
#print axioms similarity_B_symmetry
end swarmauri_similarity_gzip
