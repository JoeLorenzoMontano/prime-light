import AllTen

/-! Opposite signs cancel every term linear in the grid coordinates.
This file checks integer identities for the original ten readings.
The analytic bound for cosine mixtures is separate. -/

namespace PrimeLight.Mirror
open PrimeLight.Eighteen PrimeLight.AllTen

def mainPart (s : Seed) (k : Int) := (3*k*s.d)^2 + 3*(k*s.c)^2
def shiftPart (s : Seed) (m : Int) := (m*s.a)^2 + 3*(m*s.b)^2

private theorem squares (x y : Int) :
    (x-y)^2 + (x+y)^2 = 2*(x^2+y^2) := by
  simp only [Int.pow_succ, Int.pow_zero, Int.one_mul, Int.sub_eq_add_neg,
    Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg]
  omega

private theorem restore (x y : Int) :
    ((x^2 + 3*y^2).toNat : Int) = x^2 + 3*y^2 := by
  have sq (a : Int) : 0 ≤ a^2 := by
    simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
    by_cases h : 0 ≤ a
    · exact Int.mul_nonneg h h
    · rw [← Int.neg_mul_neg a]
      exact Int.mul_nonneg (by omega) (by omega)
  have := sq x
  have := sq y
  omega

theorem mirror (s : Seed) (m k : Int) :
    (value s m (-k) : Int) + value s m k =
      2*(mainPart s k + shiftPart s m) := by
  unfold value mainPart shiftPart
  rw [restore, restore]
  simp only [Int.mul_neg, Int.neg_mul, Int.sub_neg, ← Int.sub_eq_add_neg]
  have a := squares (m*s.a) (3*k*s.d)
  have b := squares (m*s.b) (k*s.c)
  omega

theorem ten_sum (s : Seed) :
    (((readings s 2).sum : Nat) : Int) =
      6*mainPart s 1 + 4*mainPart s 3 +
      2*shiftPart s 1 + 4*shiftPart s 5 + 4*shiftPart s 25 := by
  have a := mirror s 1 1
  have b := mirror s 5 1
  have c := mirror s 5 3
  have d := mirror s 25 1
  have e := mirror s 25 3
  simp [readings, List.sum_cons]
  omega

#print axioms mirror
#print axioms ten_sum
end PrimeLight.Mirror
