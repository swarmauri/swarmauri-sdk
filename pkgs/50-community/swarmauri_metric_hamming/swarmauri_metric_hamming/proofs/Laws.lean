import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
open scoped ENNReal
namespace swarmauri_metric_hamming
open Finset
variable {n : ℕ} {A : Type*} [DecidableEq A]
def h (x y : Fin n → A) : ℝ := ∑ i, if x i = y i then (0 : ℝ) else 1
variable (x y z : Fin n → A)
theorem distance_M_nonnegative : 0 ≤ h x y := by
  apply sum_nonneg
  intro i _
  split <;> simp
theorem distance_M_zero_diagonal : h x x = 0 := by simp [h]
theorem distance_M_separation (he : h x y = 0) : x = y := by
  have eq := (sum_eq_zero_iff_of_nonneg (s:=univ)
    (f:=fun i => if x i = y i then (0 : ℝ) else 1) (by intros; split <;> simp)).mp he
  funext i
  by_contra hn
  simpa [hn] using eq i (mem_univ _)
theorem distance_M_symmetry : h x y = h y x := by
  unfold h
  apply sum_congr rfl
  intro i _
  by_cases e : x i = y i
  · simp [e]
  · simp [e,Ne.symm e]
theorem distance_M_triangle : h x z ≤ h x y + h y z := by
  unfold h
  rw [← sum_add_distrib]
  apply sum_le_sum
  intro i _
  by_cases a : x i = y i
  · simp [a]
  · by_cases b : y i = z i
    · simp [b]
    · simp only [if_neg a,if_neg b]; split <;> norm_num
variable {R : Type*} (f : R → Fin n → A) (u v w : R)
theorem distance_P_nonnegative : 0 ≤ h (f u) (f v) := distance_M_nonnegative _ _
theorem distance_P_zero_diagonal : h (f u) (f u) = 0 := distance_M_zero_diagonal _
theorem distance_P_symmetry : h (f u) (f v) = h (f v) (f u) := distance_M_symmetry _ _
theorem distance_P_triangle : h (f u) (f w) ≤ h (f u) (f v) + h (f v) (f w) := distance_M_triangle _ _ _
#print axioms distance_M_nonnegative
#print axioms distance_M_zero_diagonal
#print axioms distance_M_separation
#print axioms distance_M_symmetry
#print axioms distance_M_triangle
#print axioms distance_P_nonnegative
#print axioms distance_P_zero_diagonal
#print axioms distance_P_symmetry
#print axioms distance_P_triangle
end swarmauri_metric_hamming
