import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
open scoped ENNReal
namespace swarmauri_distance_canberra
noncomputable def q (x y : ℝ) := |x-y| / (|x|+|y|)
theorem pos (x y : ℝ) : 0 ≤ q x y := by unfold q; positivity
theorem sym (x y : ℝ) : q x y = q y x := by unfold q; rw [abs_sub_comm,add_comm]
theorem bound (x y : ℝ) : q x y ≤ 1 := div_le_one_of_le₀ (abs_sub _ _) (by positivity)
theorem ordered (a b c : ℝ) (ha : 0 ≤ a) (hab : a ≤ b) (hbc : b ≤ c) :
    q a c ≤ q a b + q b c ∧ q a b ≤ q a c ∧ q b c ≤ q a c := by
  have hb := ha.trans hab
  have hc := hb.trans hbc
  by_cases e : b = 0
  · have : a = 0 := by linarith
    subst a; subst b; simp [q]; positivity
  have bp := lt_of_le_of_ne hb (Ne.symm e)
  have cp := bp.trans_le hbc
  unfold q
  rw [abs_of_nonneg ha,abs_of_nonneg hb,abs_of_nonneg hc, abs_of_nonpos (sub_nonpos.mpr hab),
    abs_of_nonpos (sub_nonpos.mpr hbc), abs_of_nonpos (sub_nonpos.mpr (hab.trans hbc))]
  refine ⟨?_,?_,?_⟩
  · rw [div_add_div _ _ (by positivity) (by positivity)]
    apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
    nlinarith only [mul_nonneg (mul_nonneg (sub_nonneg.mpr (hab.trans hbc)) (sub_nonneg.mpr hab)) (sub_nonneg.mpr hbc)]
  · apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
    nlinarith
  · apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
    nlinarith
theorem same (x y z : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z) :
    q x z ≤ q x y + q y z := by
  have aux (a b : ℝ) (ha : 0 ≤ a) (h : a ≤ b) : q a b ≤ q a y + q y b := by
    rcases le_total y a with l|l
    · exact le_add_of_nonneg_of_le (pos _ _) (ordered y a b hy l h).2.2
    rcases le_total b y with r|r
    · exact le_add_of_le_of_nonneg (ordered a b y ha h r).2.1 (pos _ _)
    exact (ordered a y b ha l r).1
  rcases le_total x z with h|h
  · exact aux x z hx h
  rw [sym x z,sym x y,sym y z,add_comm]
  exact aux z x hz h
theorem cross (x y : ℝ) (hx : 0 ≤ x) (hy : y < 0) : q x y = 1 := by
  unfold q
  rw [abs_of_nonneg hx,abs_of_neg hy,abs_of_pos (by linarith : 0 < x-y),← sub_eq_add_neg,div_self (by linarith)]
theorem tri (x y z : ℝ) : q x z ≤ q x y + q y z := by
  by_cases h : q x y = 1
  · rw [h]; exact le_add_of_le_of_nonneg (bound _ _) (pos _ _)
  by_cases k : q y z = 1
  · rw [k]; exact le_add_of_nonneg_of_le (pos _ _) (bound _ _)
  rcases le_or_gt 0 y with hy|hy
  · exact same _ _ _ (Classical.byContradiction fun e => h ((sym x y).trans (cross _ _ hy (lt_of_not_ge e)))) hy
      (Classical.byContradiction fun e => k (cross _ _ hy (lt_of_not_ge e)))
  have hx : x < 0 := lt_of_not_ge fun e => h (cross _ _ e hy)
  have hz : z < 0 := lt_of_not_ge fun e => k ((sym y z).trans (cross _ _ e hy))
  have neg (a b : ℝ) : q (-a) (-b) = q a b := by unfold q; rw [abs_neg,abs_neg,show -a - -b = -(a-b) by ring,abs_neg]
  simpa only [neg] using same (-x) (-y) (-z) (by linarith) (by linarith) (by linarith)
variable {n : ℕ} (x y z : Fin n → ℝ)
noncomputable def d := ∑ i, q (x i) (y i)
theorem distance_M_nonnegative : 0 ≤ d x y := Finset.sum_nonneg fun _ _ => pos _ _
theorem distance_M_zero_diagonal : d x x = 0 := by simp [d,q]
theorem distance_M_symmetry : d x y = d y x := Finset.sum_congr rfl fun _ _ => sym _ _
theorem distance_M_triangle : d x z ≤ d x y + d y z := by
  unfold d; rw [← Finset.sum_add_distrib]; exact Finset.sum_le_sum fun _ _ => tri _ _ _
theorem distance_M_separation (h : d x y = 0) : x = y := by
  funext i
  have e := (Finset.sum_eq_zero_iff_of_nonneg (fun j _ => pos (x j) (y j))).mp h i (Finset.mem_univ i)
  by_contra hn
  have hp := abs_pos.mpr (sub_ne_zero.mpr hn)
  have hq : 0 < |x i| + |y i| := hp.trans_le (abs_sub _ _)
  exact (div_pos hp hq).ne' e
noncomputable def s := Real.exp (-d x y)
theorem similarity_S_unit_range : 0 ≤ s x y ∧ s x y ≤ 1 :=
  ⟨(Real.exp_pos _).le,Real.exp_le_one_iff.mpr (neg_nonpos.mpr (distance_M_nonnegative _ _))⟩
theorem similarity_S_unit_diagonal : s x x = 1 := by simp [s,distance_M_zero_diagonal]
theorem similarity_S_unit_separation (h : s x y = 1) : x = y :=
  distance_M_separation _ _ (neg_eq_zero.mp (Real.exp_injective (h.trans Real.exp_zero.symm)))
theorem similarity_S_symmetry : s x y = s y x := by unfold s; rw [distance_M_symmetry]

#print axioms pos
#print axioms sym
#print axioms bound
#print axioms ordered
#print axioms same
#print axioms cross
#print axioms tri
#print axioms distance_M_nonnegative
#print axioms distance_M_zero_diagonal
#print axioms distance_M_symmetry
#print axioms distance_M_triangle
#print axioms distance_M_separation
#print axioms similarity_S_unit_range
#print axioms similarity_S_unit_diagonal
#print axioms similarity_S_unit_separation
#print axioms similarity_S_symmetry
end swarmauri_distance_canberra
