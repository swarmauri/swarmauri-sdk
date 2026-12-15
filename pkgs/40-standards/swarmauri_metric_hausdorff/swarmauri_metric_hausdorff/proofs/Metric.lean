import Mathlib.Topology.MetricSpace.Closeds

namespace SwarmauriProofs

structure MetricAxioms {X : Type*} (d : X → X → ℝ) : Prop where
  nonnegative : ∀ x y, 0 ≤ d x y
  separates : ∀ x y, d x y = 0 ↔ x = y
  symmetric : ∀ x y, d x y = d y x
  triangle : ∀ x y z, d x z ≤ d x y + d y z

section Hausdorff

variable {X : Type*} [MetricSpace X]

noncomputable def hausdorff (A B : TopologicalSpace.NonemptyCompacts X) : ℝ :=
  Metric.hausdorffDist (A : Set X) (B : Set X)

theorem hausdorff_axioms : MetricAxioms (hausdorff (X := X)) := by
  have eqDist (A B : TopologicalSpace.NonemptyCompacts X) :
      hausdorff A B = dist A B :=
    TopologicalSpace.NonemptyCompacts.dist_eq.symm
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro A B
    rw [eqDist]
    exact dist_nonneg
  · intro A B
    rw [eqDist]
    exact dist_eq_zero
  · intro A B
    simpa only [eqDist] using dist_comm A B
  · intro A B C
    simpa only [eqDist] using dist_triangle A B C

end Hausdorff


section FiniteHausdorff

variable {X : Type*} [MetricSpace X]

-- The maximum of the two directed maximum-of-minima is at most r
-- exactly when each point in either finite set has a match within r.
theorem finite_hausdorff_le_iff (A B : Finset X) (ha : A.Nonempty) (hb : B.Nonempty)
    (r : ℝ) (hr : 0 ≤ r) :
    Metric.hausdorffDist (A : Set X) (B : Set X) ≤ r ↔
      (∀ a ∈ A, ∃ b ∈ B, dist a b ≤ r) ∧
      (∀ b ∈ B, ∃ a ∈ A, dist b a ≤ r) := by
  have ca : IsCompact (A : Set X) := A.finite_toSet.isCompact
  have cb : IsCompact (B : Set X) := B.finite_toSet.isCompact
  constructor
  · intro h
    constructor
    · intro a ha'
      obtain ⟨b, hb', eq⟩ := cb.exists_infDist_eq_dist hb a
      exact ⟨b, hb', eq ▸ (Metric.infDist_le_hausdorffDist_of_mem ha'
        (Metric.hausdorffEDist_ne_top_of_nonempty_of_bounded ha hb ca.isBounded cb.isBounded)).trans h⟩
    · intro b hb'
      obtain ⟨a, ha', eq⟩ := ca.exists_infDist_eq_dist ha b
      rw [Metric.hausdorffDist_comm] at h
      exact ⟨a, ha', eq ▸ (Metric.infDist_le_hausdorffDist_of_mem hb'
        (Metric.hausdorffEDist_ne_top_of_nonempty_of_bounded hb ha cb.isBounded ca.isBounded)).trans h⟩
  · rintro ⟨left, right⟩
    exact Metric.hausdorffDist_le_of_mem_dist hr left right

end FiniteHausdorff

#print axioms hausdorff_axioms
#print axioms finite_hausdorff_le_iff


noncomputable def finiteHausdorffCost {X : Type*} [MetricSpace X]
    (A B : Finset X) (ha : A.Nonempty) (hb : B.Nonempty) : ℝ :=
  max (A.sup' ha (fun a => B.inf' hb (dist a)))
      (B.sup' hb (fun b => A.inf' ha (dist b)))

theorem finiteHausdorffCost_eq {X : Type*} [MetricSpace X]
    (A B : Finset X) (ha : A.Nonempty) (hb : B.Nonempty) :
    finiteHausdorffCost A B ha hb = Metric.hausdorffDist (A : Set X) (B : Set X) := by
  have threshold (r : ℝ) (hr : 0 ≤ r) :
      finiteHausdorffCost A B ha hb ≤ r ↔
        Metric.hausdorffDist (A : Set X) (B : Set X) ≤ r := by
    rw [finite_hausdorff_le_iff A B ha hb r hr]
    simp only [finiteHausdorffCost, max_le_iff, Finset.sup'_le_iff, Finset.inf'_le_iff]
  have cost_nonnegative : 0 ≤ finiteHausdorffCost A B ha hb := by
    unfold finiteHausdorffCost
    refine le_trans ?_ (le_max_left _ _)
    rw [Finset.le_sup'_iff]
    obtain ⟨a, ha'⟩ := ha
    refine ⟨a, ha', ?_⟩
    rw [Finset.le_inf'_iff]
    intro b hb'
    exact dist_nonneg
  exact le_antisymm ((threshold _ Metric.hausdorffDist_nonneg).mpr le_rfl)
    ((threshold _ cost_nonnegative).mp le_rfl)

#print axioms finiteHausdorffCost_eq

end SwarmauriProofs

-- Per-property exports
namespace swarmauri_metric_hausdorff
open SwarmauriProofs
variable {X : Type*} [MetricSpace X]
variable (x y z : TopologicalSpace.NonemptyCompacts X)
theorem distance_M_nonnegative : 0 ≤ hausdorff x y := hausdorff_axioms.nonnegative x y
theorem distance_M_zero_diagonal : hausdorff x x = 0 := (hausdorff_axioms.separates x x).mpr rfl
theorem distance_M_separation : hausdorff x y = 0 → x = y := (hausdorff_axioms.separates x y).mp
theorem distance_M_symmetry : hausdorff x y = hausdorff y x := hausdorff_axioms.symmetric x y
theorem distance_M_triangle : hausdorff x z ≤ hausdorff x y + hausdorff y z := hausdorff_axioms.triangle x y z
abbrev NonemptyList (X : Type*) := X × List X
def image (u : NonemptyList X) : TopologicalSpace.NonemptyCompacts X :=
  ⟨⟨{z | z ∈ u.1 :: u.2}, (List.finite_toSet _).isCompact⟩, ⟨u.1, by simp⟩⟩
variable (u v w : NonemptyList X)
theorem distance_P_nonnegative : 0 ≤ hausdorff (image u) (image v) := hausdorff_axioms.nonnegative _ _
theorem distance_P_zero_diagonal : hausdorff (image u) (image u) = 0 := (hausdorff_axioms.separates _ _).mpr rfl
theorem distance_P_symmetry : hausdorff (image u) (image v) = hausdorff (image v) (image u) := hausdorff_axioms.symmetric _ _
theorem distance_P_triangle : hausdorff (image u) (image w) ≤ hausdorff (image u) (image v) + hausdorff (image v) (image w) := hausdorff_axioms.triangle _ _ _
#print axioms distance_M_nonnegative
#print axioms distance_M_zero_diagonal
#print axioms distance_M_separation
#print axioms distance_M_symmetry
#print axioms distance_M_triangle
#print axioms distance_P_nonnegative
#print axioms distance_P_zero_diagonal
#print axioms distance_P_symmetry
#print axioms distance_P_triangle
end swarmauri_metric_hausdorff
