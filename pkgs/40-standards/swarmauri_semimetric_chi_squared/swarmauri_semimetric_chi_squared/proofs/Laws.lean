import Mathlib.Analysis.Normed.Lp.PiLp
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
open scoped ENNReal
namespace swarmauri_semimetric_chi_squared
variable {n : ℕ}
abbrev Hist (n : ℕ) := Fin n → {u : ℝ // 0 ≤ u}
variable (x y : Hist n)
noncomputable def term (i : Fin n) := ((x i).val - (y i).val)^2 / ((x i).val + (y i).val)
noncomputable def d := (∑ i, term x y i) / 2
theorem pos (i : Fin n) : 0 ≤ term x y i :=
  div_nonneg (sq_nonneg _) (add_nonneg (x i).property (y i).property)
theorem distance_D_nonnegative : 0 ≤ d x y := div_nonneg (Finset.sum_nonneg fun i _ => pos _ _ i) (by norm_num)
theorem distance_D_zero_diagonal : d x x = 0 := by simp [d,term]
theorem distance_D_separation (h : d x y = 0) : x = y := by
  have e : ∑ i, term x y i = 0 := by simpa [d] using h
  funext i
  apply Subtype.ext
  have q := (Finset.sum_eq_zero_iff_of_nonneg (fun j _ => pos x y j)).mp e i (Finset.mem_univ _)
  simp [term, div_eq_zero_iff, sub_eq_zero] at q
  rcases q with q|q
  · exact q
  · linarith [(x i).property,(y i).property]
theorem distance_D_symmetry : d x y = d y x := by
  unfold d
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  unfold term
  rw [sub_sq_comm,add_comm]
theorem similarity_S_unit_range : 0 ≤ 1 / (1 + d x y) ∧ 1 / (1 + d x y) ≤ 1 :=
  ⟨div_nonneg zero_le_one (add_nonneg zero_le_one (distance_D_nonnegative x y)),
   div_le_one_of_le₀ (le_add_of_nonneg_right (distance_D_nonnegative x y)) (add_nonneg zero_le_one (distance_D_nonnegative x y))⟩
theorem similarity_S_unit_diagonal : 1 / (1 + d x x) = 1 := by simp [distance_D_zero_diagonal]
theorem similarity_S_unit_separation (h : 1 / (1 + d x y) = 1) : x = y := by
  have he := (div_eq_one_iff_eq (ne_of_gt (add_pos_of_pos_of_nonneg zero_lt_one (distance_D_nonnegative x y)))).mp h
  exact distance_D_separation x y (by linarith)
theorem similarity_S_symmetry : 1 / (1 + d x y) = 1 / (1 + d y x) := by rw [distance_D_symmetry]
#print axioms pos
#print axioms distance_D_nonnegative
#print axioms distance_D_zero_diagonal
#print axioms distance_D_separation
#print axioms distance_D_symmetry
#print axioms similarity_S_unit_range
#print axioms similarity_S_unit_diagonal
#print axioms similarity_S_unit_separation
#print axioms similarity_S_symmetry
end swarmauri_semimetric_chi_squared
