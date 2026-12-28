import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Order.ConditionallyCompleteLattice.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Topology.EMetricSpace.BoundedVariation
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds

namespace SwarmauriWGS84

-- Axis lengths in metres. This is the surface, with its ambient Euclidean chord metric.
abbrev Point := EuclideanSpace ℝ (Fin 3)

def semiMajor : ℝ := 6378137

noncomputable def semiMinor : ℝ := semiMajor * (1 - 1 / 298.257223563)

abbrev Surface :=
  {p : Point // (p 0 / semiMajor)^2 + (p 1 / semiMajor)^2 + (p 2 / semiMinor)^2 = 1}

-- Abstract the admissible lengths of rectifiable on-surface paths. Chord dominance
-- follows from the endpoint partition, and gluing and reversal preserve admissibility.
structure SurfacePaths where
  lengths : Surface → Surface → Set ℝ
  exists_path : ∀ x y, (lengths x y).Nonempty
  constant : ∀ x, 0 ∈ lengths x x
  reverse : ∀ x y, lengths x y = lengths y x
  glue : ∀ {x y z u v}, u ∈ lengths x y → v ∈ lengths y z → u + v ∈ lengths x z
  chord_le : ∀ {x y r}, r ∈ lengths x y → dist x y ≤ r

noncomputable def intrinsic (paths : SurfacePaths) (x y : Surface) : ℝ :=
  sInf (paths.lengths x y)

private theorem lower (paths : SurfacePaths) (x y : Surface) :
    BddBelow (paths.lengths x y) :=
  ⟨dist x y, fun _ hr => paths.chord_le hr⟩

theorem chord_le_intrinsic (paths : SurfacePaths) (x y : Surface) :
    dist x y ≤ intrinsic paths x y :=
  le_csInf (paths.exists_path x y) (fun _ hr => paths.chord_le hr)

theorem intrinsic_nonnegative (paths : SurfacePaths) (x y : Surface) :
    0 ≤ intrinsic paths x y :=
  dist_nonneg.trans (chord_le_intrinsic paths x y)

theorem intrinsic_eq_zero (paths : SurfacePaths) (x y : Surface) :
    intrinsic paths x y = 0 ↔ x = y := by
  constructor
  · intro h
    exact dist_eq_zero.mp (le_antisymm (h ▸ chord_le_intrinsic paths x y) dist_nonneg)
  · rintro rfl
    exact le_antisymm (csInf_le (lower paths x x) (paths.constant x))
      (intrinsic_nonnegative paths x x)

theorem intrinsic_symmetric (paths : SurfacePaths) (x y : Surface) :
    intrinsic paths x y = intrinsic paths y x := by
  unfold intrinsic
  rw [paths.reverse x y]

theorem intrinsic_triangle (paths : SurfacePaths) (x y z : Surface) :
    intrinsic paths x z ≤ intrinsic paths x y + intrinsic paths y z := by
  by_contra! failure
  let ε := (intrinsic paths x z - (intrinsic paths x y + intrinsic paths y z)) / 2
  have positive : 0 < ε := by dsimp [ε]; linarith
  obtain ⟨u, hu, hu'⟩ := exists_lt_of_csInf_lt (paths.exists_path x y)
    (show intrinsic paths x y < intrinsic paths x y + ε / 2 by linarith)
  obtain ⟨v, hv, hv'⟩ := exists_lt_of_csInf_lt (paths.exists_path y z)
    (show intrinsic paths y z < intrinsic paths y z + ε / 2 by linarith)
  change u < intrinsic paths x y + ε / 2 at hu'
  change v < intrinsic paths y z + ε / 2 at hv'
  have bound : intrinsic paths x z ≤ u + v := csInf_le (lower paths x z) (paths.glue hu hv)
  dsimp [ε] at hu' hv'
  linarith

#print axioms intrinsic_nonnegative
#print axioms intrinsic_eq_zero
#print axioms intrinsic_symmetric
#print axioms intrinsic_triangle

section ConcretePaths

open Set
open scoped ENNReal

/-- A finite, oriented chain of rectifiable continuous arcs on the ellipsoid. -/
inductive RectifiableLength : Surface → Surface → ℝ → Prop
  | constant (x : Surface) : RectifiableLength x x 0
  | arc (f : ℝ → Surface) (a b : ℝ) (hc : ContinuousOn f (uIcc a b))
      (hf : eVariationOn f (uIcc a b) ≠ ∞) :
      RectifiableLength (f a) (f b) (eVariationOn f (uIcc a b)).toReal
  | append {x y z : Surface} {u v : ℝ} :
      RectifiableLength x y u → RectifiableLength y z v → RectifiableLength x z (u + v)

theorem RectifiableLength.reverse {x y : Surface} {u : ℝ}
    (h : RectifiableLength x y u) : RectifiableLength y x u := by
  induction h with
  | constant x => exact .constant x
  | arc f a b hc hf =>
    simpa only [uIcc_comm b a] using
      RectifiableLength.arc f b a (by rwa [uIcc_comm]) (by rwa [uIcc_comm])
  | @append x y z u v _ _ ih₁ ih₂ =>
    simpa only [add_comm v u] using ih₂.append ih₁

theorem RectifiableLength.chord_le {x y : Surface} {u : ℝ}
    (h : RectifiableLength x y u) : dist x y ≤ u := by
  induction h with
  | constant x => simp
  | arc f a b hc hf =>
    rw [dist_edist]
    exact ENNReal.toReal_mono hf (eVariationOn.edist_le f left_mem_uIcc right_mem_uIcc)
  | @append x y z u v _ _ ih₁ ih₂ =>
    exact (dist_triangle x y z).trans (add_le_add ih₁ ih₂)

private noncomputable def ellipsoid (β lon : ℝ) : Surface :=
  ⟨WithLp.toLp 2 ![semiMajor * Real.cos β * Real.cos lon,
      semiMajor * Real.cos β * Real.sin lon, semiMinor * Real.sin β], by
    change (semiMajor * Real.cos β * Real.cos lon / semiMajor)^2 +
      (semiMajor * Real.cos β * Real.sin lon / semiMajor)^2 +
      (semiMinor * Real.sin β / semiMinor)^2 = 1
    have ha : semiMajor ≠ 0 := by norm_num [semiMajor]
    have hb : semiMinor ≠ 0 := by norm_num [semiMinor, semiMajor]
    rw [mul_assoc semiMajor, mul_assoc semiMajor, mul_div_cancel_left₀ _ ha,
      mul_div_cancel_left₀ _ ha, mul_div_cancel_left₀ _ hb]
    calc
      _ = (Real.cos β)^2 * ((Real.cos lon)^2 + (Real.sin lon)^2) +
          (Real.sin β)^2 := by ring
      _ = 1 := by rw [Real.cos_sq_add_sin_sq, mul_one, Real.cos_sq_add_sin_sq]⟩

private theorem ellipsoid_surjective (p : Surface) : ∃ β lon, ellipsoid β lon = p := by
  let x := p.val 0 / semiMajor
  let y := p.val 1 / semiMajor
  let z := p.val 2 / semiMinor
  have h : x^2 + y^2 + z^2 = 1 := p.property
  have hs : Real.sin (Real.arcsin z) = z :=
    Real.sin_arcsin (by nlinarith [sq_nonneg x, sq_nonneg y])
      (by nlinarith [sq_nonneg x, sq_nonneg y])
  let β := Real.arcsin z
  let r := Real.cos β
  have hr : 0 ≤ r := Real.cos_arcsin_nonneg z
  have hxy : x^2 + y^2 = r^2 := by
    have trig := Real.cos_sq_add_sin_sq β
    change Real.sin β = z at hs
    rw [hs] at trig
    change _ = (Real.cos β)^2
    nlinarith
  obtain ⟨lon, h₁, h₂⟩ : ∃ lon : ℝ, r * Real.cos lon = x ∧ r * Real.sin lon = y := by
    by_cases hr0 : r = 0
    · refine ⟨0, ?_, ?_⟩ <;> simp only [hr0, zero_mul] <;>
        nlinarith [sq_nonneg x, sq_nonneg y]
    have hp : 0 < r := lt_of_le_of_ne hr (Ne.symm hr0)
    have hxr : -r ≤ x ∧ x ≤ r := by
      constructor <;> nlinarith [sq_nonneg y]
    let t := x / r
    have hc : Real.cos (Real.arccos t) = t :=
      Real.cos_arccos
        ((le_div_iff₀ hp).2 (by simpa using hxr.1))
        ((div_le_iff₀ hp).2 (by simpa using hxr.2))
    have hcos : r * Real.cos (Real.arccos t) = x := by rw [hc]; exact mul_div_cancel₀ _ hr0
    have hsin : (r * Real.sin (Real.arccos t))^2 = y^2 := by
      have trig := Real.cos_sq_add_sin_sq (Real.arccos t)
      calc
        _ = r^2 - (r * Real.cos (Real.arccos t))^2 := by
          have htrig : Real.sin (Real.arccos t)^2 = 1 - Real.cos (Real.arccos t)^2 := by linarith
          rw [mul_pow, htrig, mul_sub, mul_one, ← mul_pow]
        _ = _ := by rw [hcos]; linarith
    have hpos : 0 ≤ r * Real.sin (Real.arccos t) := by
      rw [Real.sin_arccos]
      exact mul_nonneg hr (Real.sqrt_nonneg _)
    by_cases hy : 0 ≤ y
    · exact ⟨Real.arccos t, hcos, (sq_eq_sq₀ hpos hy).1 hsin⟩
    · have heq := (sq_eq_sq₀ hpos (neg_nonneg.mpr (le_of_not_ge hy))).1
          (show (r * Real.sin (Real.arccos t))^2 = (-y)^2 by rw [neg_sq, hsin])
      exact ⟨-Real.arccos t, by simpa using hcos, by simp [heq]⟩
  use β, lon
  apply Subtype.ext
  apply PiLp.ext
  intro i
  fin_cases i
  · change semiMajor * Real.cos β * Real.cos lon = p.val 0
    rw [mul_assoc, show Real.cos β * Real.cos lon = x from h₁]
    exact mul_div_cancel₀ _ (by norm_num [semiMajor])
  · change semiMajor * Real.cos β * Real.sin lon = p.val 1
    rw [mul_assoc, show Real.cos β * Real.sin lon = y from h₂]
    exact mul_div_cancel₀ _ (by norm_num [semiMajor])
  · change semiMinor * Real.sin β = p.val 2
    rw [show Real.sin β = z from hs]
    exact mul_div_cancel₀ _ (by norm_num [semiMinor, semiMajor])

private theorem lipschitz_vector (f₀ f₁ f₂ : ℝ → ℝ)
    (h : ∀ i : Fin 3, ∃ K, LipschitzWith K (fun t => ![f₀ t, f₁ t, f₂ t] i)) :
    ∃ K, LipschitzWith K (fun t => WithLp.toLp 2 ![f₀ t, f₁ t, f₂ t]) := by
  choose K hK using h
  have hpi : LipschitzWith (Finset.univ.sup K) (fun t => ![f₀ t, f₁ t, f₂ t]) :=
    fun a b => edist_pi_le_iff.mpr fun i => (hK i).weaken (Finset.le_sup (f := K) (Finset.mem_univ i)) a b
  exact ⟨_, (PiLp.lipschitzWith_toLp 2 (fun _ : Fin 3 => ℝ)).comp hpi⟩

private theorem lipschitz_meridian (lon : ℝ) :
    ∃ K, LipschitzWith K (fun β => ellipsoid β lon) := by
  obtain ⟨K, h⟩ := lipschitz_vector
    (fun β => semiMajor * Real.cos β * Real.cos lon)
    (fun β => semiMajor * Real.cos β * Real.sin lon)
    (fun β => semiMinor * Real.sin β) (by
      intro i
      fin_cases i
      · exact ⟨_, by simpa [Function.comp_def, smul_eq_mul, mul_comm (Real.cos lon)] using (lipschitzWith_smul (β := ℝ) (Real.cos lon)).comp ((lipschitzWith_smul (β := ℝ) semiMajor).comp Real.lipschitzWith_cos)⟩
      · exact ⟨_, by simpa [Function.comp_def, smul_eq_mul, mul_comm (Real.sin lon)] using (lipschitzWith_smul (β := ℝ) (Real.sin lon)).comp ((lipschitzWith_smul (β := ℝ) semiMajor).comp Real.lipschitzWith_cos)⟩
      · exact ⟨_, (lipschitzWith_smul (β := ℝ) semiMinor).comp Real.lipschitzWith_sin⟩)
  exact ⟨K, fun a b => h a b⟩

private theorem lipschitz_parallel (β : ℝ) :
    ∃ K, LipschitzWith K (fun lon => ellipsoid β lon) := by
  obtain ⟨K, h⟩ := lipschitz_vector
    (fun lon => semiMajor * Real.cos β * Real.cos lon)
    (fun lon => semiMajor * Real.cos β * Real.sin lon)
    (fun _ => semiMinor * Real.sin β) (by
      intro i
      fin_cases i
      · exact ⟨_, (lipschitzWith_smul (β := ℝ) (semiMajor * Real.cos β)).comp Real.lipschitzWith_cos⟩
      · exact ⟨_, (lipschitzWith_smul (β := ℝ) (semiMajor * Real.cos β)).comp Real.lipschitzWith_sin⟩
      · exact ⟨_, LipschitzWith.const _⟩)
  exact ⟨K, fun a b => h a b⟩

private theorem lipschitz_arc {K : NNReal} {f : ℝ → Surface} (hf : LipschitzWith K f)
    (a b : ℝ) : ∃ r, RectifiableLength (f a) (f b) r := by
  refine ⟨_, .arc f a b hf.continuous.continuousOn ?_⟩
  simpa [uIcc, BoundedVariationOn] using (hf.locallyBoundedVariationOn univ (min a b) (max a b)
    (mem_univ _) (mem_univ _))

def wgs84Paths : SurfacePaths where
  lengths x y := {r | RectifiableLength x y r}
  exists_path x y := by
    obtain ⟨β₁, lon₁, rfl⟩ := ellipsoid_surjective x
    obtain ⟨β₂, lon₂, rfl⟩ := ellipsoid_surjective y
    obtain ⟨_, hm⟩ := lipschitz_meridian lon₁
    obtain ⟨_, hp⟩ := lipschitz_parallel β₂
    obtain ⟨u, hu⟩ := lipschitz_arc hm β₁ β₂
    obtain ⟨v, hv⟩ := lipschitz_arc hp lon₁ lon₂
    exact ⟨u + v, hu.append hv⟩
  constant := RectifiableLength.constant
  reverse _ _ := Set.ext fun _ => ⟨RectifiableLength.reverse, RectifiableLength.reverse⟩
  glue := RectifiableLength.append
  chord_le := RectifiableLength.chord_le

noncomputable def geodesic : Surface → Surface → ℝ := intrinsic wgs84Paths

theorem geodesic_axioms :
    (∀ x y, 0 ≤ geodesic x y) ∧
    (∀ x y, geodesic x y = 0 ↔ x = y) ∧
    (∀ x y, geodesic x y = geodesic y x) ∧
    (∀ x y z, geodesic x z ≤ geodesic x y + geodesic y z) :=
  ⟨intrinsic_nonnegative wgs84Paths, intrinsic_eq_zero wgs84Paths,
    intrinsic_symmetric wgs84Paths, intrinsic_triangle wgs84Paths⟩

#print axioms geodesic_axioms

end ConcretePaths




end SwarmauriWGS84

-- Per-property exports
namespace swarmauri_metric_wgs84
open SwarmauriWGS84
variable (x y z : Surface)
theorem distance_M_nonnegative : 0 ≤ geodesic x y := geodesic_axioms.1 x y
theorem distance_M_zero_diagonal : geodesic x x = 0 := (geodesic_axioms.2.1 x x).mpr rfl
theorem distance_M_separation : geodesic x y = 0 → x = y := (geodesic_axioms.2.1 x y).mp
theorem distance_M_symmetry : geodesic x y = geodesic y x := geodesic_axioms.2.2.1 x y
theorem distance_M_triangle : geodesic x z ≤ geodesic x y + geodesic y z := geodesic_axioms.2.2.2 x y z
#print axioms distance_M_nonnegative
#print axioms distance_M_zero_diagonal
#print axioms distance_M_separation
#print axioms distance_M_symmetry
#print axioms distance_M_triangle
end swarmauri_metric_wgs84
