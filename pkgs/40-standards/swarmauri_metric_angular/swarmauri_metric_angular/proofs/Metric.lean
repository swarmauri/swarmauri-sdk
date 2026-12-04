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


#print axioms angular_axioms

end SwarmauriProofs
