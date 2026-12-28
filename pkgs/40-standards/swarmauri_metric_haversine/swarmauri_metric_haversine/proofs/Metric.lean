import Mathlib.Geometry.Euclidean.Angle.Unoriented.TriangleInequality

namespace SwarmauriProofs

structure MetricAxioms {X : Type*} (d : X → X → ℝ) : Prop where
  nonnegative : ∀ x y, 0 ≤ d x y
  separates : ∀ x y, d x y = 0 ↔ x = y
  symmetric : ∀ x y, d x y = d y x
  triangle : ∀ x y z, d x z ≤ d x y + d y z

section Angular

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

abbrev UnitVector (V : Type*) [Norm V] := {v : V // ‖v‖ = 1}

noncomputable def angular (x y : UnitVector V) : ℝ :=
  InnerProductGeometry.angle x.val y.val

theorem angular_axioms : MetricAxioms (angular (V := V)) where
  nonnegative x y := InnerProductGeometry.angle_nonneg x.val y.val
  separates x y := by
    constructor
    · intro h
      exact Subtype.ext
        (InnerProductGeometry.eq_of_angle_eq_zero_of_norm_eq h
          (x.property.trans y.property.symm))
    · rintro rfl
      have hx : x.val ≠ 0 := by
        intro h
        have hn : (0 : ℝ) = 1 := by simpa [h] using x.property
        exact zero_ne_one hn
      exact InnerProductGeometry.angle_self hx
  symmetric x y := InnerProductGeometry.angle_comm x.val y.val
  triangle x y z :=
    InnerProductGeometry.angle_le_angle_add_angle x.val y.val z.val

end Angular


section Haversine

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

noncomputable def sphericalDistance (radius : ℝ) (x y : UnitVector V) : ℝ :=
  radius * angular x y

theorem sphericalDistance_axioms {radius : ℝ} (positive : 0 < radius) :
    MetricAxioms (sphericalDistance (V := V) radius) where
  nonnegative x y := mul_nonneg positive.le (angular_axioms.nonnegative x y)
  separates x y := by
    unfold sphericalDistance
    rw [mul_eq_zero]
    simp only [ne_of_gt positive, false_or]
    exact angular_axioms.separates x y
  symmetric x y := by
    unfold sphericalDistance
    rw [angular_axioms.symmetric x y]
  triangle x y z := by
    unfold sphericalDistance
    rw [← mul_add]
    exact mul_le_mul_of_nonneg_left (angular_axioms.triangle x y z) positive.le

private theorem cos_half_angle (t : ℝ) :
    Real.cos t = 1 - 2 * Real.sin (t / 2) ^ 2 := by
  calc
    Real.cos t = Real.cos (t / 2 + t / 2) := by congr 1; ring
    _ = _ := by
      rw [Real.cos_add]
      nlinarith [Real.sin_sq_add_cos_sq (t / 2)]

noncomputable def haversineTerm (φ₁ lon₁ φ₂ lon₂ : ℝ) : ℝ :=
  Real.sin ((φ₁ - φ₂) / 2) ^ 2 +
    Real.cos φ₁ * Real.cos φ₂ * Real.sin ((lon₁ - lon₂) / 2) ^ 2

theorem haversine_cosine (φ₁ lon₁ φ₂ lon₂ : ℝ) :
    1 - 2 * haversineTerm φ₁ lon₁ φ₂ lon₂ =
      Real.sin φ₁ * Real.sin φ₂ + Real.cos φ₁ * Real.cos φ₂ * Real.cos (lon₁ - lon₂) := by
  unfold haversineTerm
  calc
    _ = Real.cos (φ₁ - φ₂) + Real.cos φ₁ * Real.cos φ₂ * (Real.cos (lon₁ - lon₂) - 1) := by
      rw [cos_half_angle (φ₁ - φ₂), cos_half_angle (lon₁ - lon₂)]
      ring
    _ = _ := by
      rw [Real.cos_sub φ₁ φ₂]
      ring

end Haversine

#print axioms sphericalDistance_axioms
#print axioms haversine_cosine


section CoordinateHaversine

open scoped RealInnerProductSpace

noncomputable def cartesian (φ lon : ℝ) : EuclideanSpace ℝ (Fin 3) :=
  WithLp.toLp 2 ![Real.cos φ * Real.cos lon, Real.cos φ * Real.sin lon, Real.sin φ]

theorem cartesian_unit (φ lon : ℝ) : ‖cartesian φ lon‖ = 1 := by
  apply (sq_eq_sq₀ (norm_nonneg _) zero_le_one).mp
  rw [EuclideanSpace.real_norm_sq_eq, Fin.sum_univ_three]
  change (Real.cos φ * Real.cos lon)^2 + (Real.cos φ * Real.sin lon)^2 +
    (Real.sin φ)^2 = (1 : ℝ)^2
  calc
    _ = Real.cos φ ^ 2 * (Real.sin lon ^ 2 + Real.cos lon ^ 2) + Real.sin φ ^ 2 := by ring
    _ = _ := by
      rw [Real.sin_sq_add_cos_sq lon]
      nlinarith [Real.sin_sq_add_cos_sq φ]

noncomputable def surfacePoint (φ lon : ℝ) :
    UnitVector (EuclideanSpace ℝ (Fin 3)) :=
  ⟨cartesian φ lon, cartesian_unit φ lon⟩

theorem cartesian_inner (φ₁ lon₁ φ₂ lon₂ : ℝ) :
    inner ℝ (cartesian φ₁ lon₁) (cartesian φ₂ lon₂) = 1 - 2 * haversineTerm φ₁ lon₁ φ₂ lon₂ := by
  rw [haversine_cosine, EuclideanSpace.inner_eq_star_dotProduct, dotProduct, Fin.sum_univ_three]
  simp [cartesian, Real.cos_sub]
  ring

theorem coordinates_distance (r φ₁ lon₁ φ₂ lon₂ : ℝ) :
    sphericalDistance r (surfacePoint φ₁ lon₁) (surfacePoint φ₂ lon₂) =
      r * Real.arccos (1 - 2 * haversineTerm φ₁ lon₁ φ₂ lon₂) := by
  unfold sphericalDistance angular InnerProductGeometry.angle
  simp only [surfacePoint, cartesian_unit, mul_one, div_one, cartesian_inner]

theorem half_angle_arcsin (h : ℝ) (nonnegative : 0 ≤ h) (bounded : h ≤ 1) :
    Real.arccos (1 - 2*h) = 2 * Real.arcsin (Real.sqrt h) := by
  let θ := 2 * Real.arcsin (Real.sqrt h)
  have cosθ : Real.cos θ = 1 - 2*h := by
    rw [cos_half_angle]
    dsimp [θ]
    ring_nf
    have hs : Real.sqrt h ≤ 1 := by
      rw [← Real.sqrt_one]
      exact Real.sqrt_le_sqrt bounded
    rw [Real.sin_arcsin (by linarith [Real.sqrt_nonneg h]) hs, Real.sq_sqrt nonnegative]
  rw [← cosθ, Real.arccos_cos]
  · exact mul_nonneg (by norm_num) (Real.arcsin_nonneg.mpr (Real.sqrt_nonneg h))
  · dsimp [θ]
    linarith [Real.arcsin_le_pi_div_two (Real.sqrt h)]

end CoordinateHaversine

#print axioms coordinates_distance

#print axioms half_angle_arcsin

end SwarmauriProofs

-- Per-property exports
namespace swarmauri_metric_haversine
open SwarmauriProofs
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
variable {r : ℝ} (positive : 0 < r)
include positive
variable (x y z : UnitVector V)
theorem distance_M_nonnegative : 0 ≤ sphericalDistance r x y := (sphericalDistance_axioms positive).nonnegative x y
theorem distance_M_zero_diagonal : sphericalDistance r x x = 0 := ((sphericalDistance_axioms positive).separates x x).mpr rfl
theorem distance_M_separation : sphericalDistance r x y = 0 → x = y := ((sphericalDistance_axioms positive).separates x y).mp
theorem distance_M_symmetry : sphericalDistance r x y = sphericalDistance r y x := (sphericalDistance_axioms positive).symmetric x y
theorem distance_M_triangle : sphericalDistance r x z ≤ sphericalDistance r x y + sphericalDistance r y z := (sphericalDistance_axioms positive).triangle x y z
#print axioms distance_M_nonnegative
#print axioms distance_M_zero_diagonal
#print axioms distance_M_separation
#print axioms distance_M_symmetry
#print axioms distance_M_triangle
end swarmauri_metric_haversine
