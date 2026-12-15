import Mathlib.Basic.Real.Basic

namespace Swarmauri
variable {X Y : Type*}
structure PseudoLaws (d : X → X → ℝ) : Prop where
  nonnegative : ∀ x y, 0 ≤ d x y
  zeroDiagonal : ∀ x, d x x = 0
  symmetric : ∀ x y, d x y = d y x
  triangle : ∀ x y z, d x z ≤ d x y + d y z

structure MetricLaws (d : X → X → ℝ) : Prop extends PseudoLaws d where
  separation : ∀ x y, d x y = 0 → x = y

theorem pullback {d : Y → Y → ℝ} (h : PseudoLaws d) (f : X → Y) :
    PseudoLaws (fun x y => d (f x) (f y)) where
  nonnegative x y := h.nonnegative _ _
  zeroDiagonal x := h.zeroDiagonal _
  symmetric x y := h.symmetric _ _
  triangle x y z := h.triangle _ _ _

#print axioms pullback
end Swarmauri
