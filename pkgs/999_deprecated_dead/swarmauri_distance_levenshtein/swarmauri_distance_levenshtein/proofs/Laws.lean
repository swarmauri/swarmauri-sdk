import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
open scoped ENNReal
namespace swarmauri_distance_levenshtein
-- Minimum number of unit-cost edits in a connected symmetric edit graph.
variable {X : Type*} (step : X → X → Prop)
inductive Walk : X → X → ℕ → Prop
| nil (x : X) : Walk x x 0
| edge {x y : X} : step x y → Walk x y 1
| join {x y z : X} {m n : ℕ} : Walk x y m → Walk y z n → Walk x z (m+n)
variable (rev : ∀ a b, step a b → step b a)
include rev in
theorem reverseWalk {a b : X} {k : ℕ} (w : Walk step a b k) : Walk step b a k := by
  induction w with
  | nil x => exact .nil x
  | edge h => exact .edge (rev _ _ h)
  | join _ _ l r => rw [Nat.add_comm]; exact .join r l
theorem zeroWalk {a b : X} {k : ℕ} (w : Walk step a b k) (h : k = 0) : a = b := by
  induction w with
  | nil x => rfl
  | edge _ => contradiction
  | join _ _ l r => exact (l (by omega)).trans (r (by omega))
open Classical in
noncomputable def d (conn : ∀ a b, ∃ k, Walk step a b k) (x y : X) := Nat.find (conn x y)
variable (conn : ∀ a b, ∃ k, Walk step a b k) (x y z : X)
theorem best : Walk step x y (d step conn x y) := by
  classical
  exact Nat.find_spec (conn x y)
theorem least {k : ℕ} (w : Walk step x y k) : d step conn x y ≤ k := by
  classical
  exact Nat.find_min' (conn x y) w
theorem distance_M_nonnegative : 0 ≤ d step conn x y := Nat.zero_le _
theorem distance_M_zero_diagonal : d step conn x x = 0 := Nat.eq_zero_of_le_zero (least step conn x x (.nil x))
theorem distance_M_separation (h : d step conn x y = 0) : x = y := zeroWalk step (best step conn x y) h
include rev in
theorem distance_M_symmetry : d step conn x y = d step conn y x :=
  le_antisymm (least _ _ _ _ (reverseWalk step rev (best step conn y x))) (least _ _ _ _ (reverseWalk step rev (best step conn x y)))
theorem distance_M_triangle : d step conn x z ≤ d step conn x y + d step conn y z :=
  least _ _ _ _ (.join (best step conn x y) (best step conn y z))

variable {R : Type*} (f : R → X) (u v w : R)
theorem distance_P_nonnegative : 0 ≤ d step conn (f u) (f v) := Nat.zero_le _
theorem distance_P_zero_diagonal : d step conn (f u) (f u) = 0 := distance_M_zero_diagonal _ _ _
include rev in
theorem distance_P_symmetry : d step conn (f u) (f v) = d step conn (f v) (f u) := distance_M_symmetry step rev conn _ _
theorem distance_P_triangle : d step conn (f u) (f w) ≤ d step conn (f u) (f v) + d step conn (f v) (f w) := distance_M_triangle _ _ _ _ _
variable (size : X → ℕ)
noncomputable def s (a b : X) : ℝ := 1 - (d step conn a b : ℝ) / (max (size a) (size b) : ℕ)
theorem similarity_B_unit_range (budget : d step conn x y ≤ max (size x) (size y)) :
    0 ≤ s step conn size x y ∧ s step conn size x y ≤ 1 := by
  unfold s
  exact ⟨sub_nonneg.mpr (div_le_one_of_le₀ (by exact_mod_cast budget) (by positivity)),sub_le_self _ (by positivity)⟩
theorem similarity_B_unit_diagonal : s step conn size x x = 1 := by simp [s,distance_M_zero_diagonal]
include rev in
theorem similarity_B_symmetry : s step conn size x y = s step conn size y x := by
  unfold s; rw [distance_M_symmetry step rev conn x y, max_comm]

#print axioms reverseWalk
#print axioms zeroWalk
#print axioms best
#print axioms least
#print axioms distance_M_nonnegative
#print axioms distance_M_zero_diagonal
#print axioms distance_M_separation
#print axioms distance_M_symmetry
#print axioms distance_M_triangle
#print axioms distance_P_nonnegative
#print axioms distance_P_zero_diagonal
#print axioms distance_P_symmetry
#print axioms distance_P_triangle
#print axioms similarity_B_unit_range
#print axioms similarity_B_unit_diagonal
#print axioms similarity_B_symmetry
end swarmauri_distance_levenshtein
