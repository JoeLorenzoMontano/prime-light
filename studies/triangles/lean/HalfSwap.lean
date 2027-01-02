import Std

/-!
Finite two-block swap algebra. We count x double successes, l and r
one-sided successes and n failures of both tests. The probability inputs
and the analytic estimates are separate. Integer weights in the first
two lemmas are obtained by clearing a common denominator.
-/
namespace PrimeLight.HalfSwap

/-- At x=0 the split pairs account for the full upward discrepancy. -/
theorem first_balance (w b q h tail : Nat) (positive : 0 < w)
    (weight : w * b * q = w * h * tail) :
    b * q = h * tail := by
  rw [Nat.mul_assoc, Nat.mul_assoc w h] at weight
  exact Nat.eq_of_mul_eq_mul_left positive weight

/-- At x>0, detailed balance and the tail recursion give the downward
    discrepancy. w and v are the masses at x and x-1. b and a are the
    split-pair counts there. d counts aligned pairs at x. m is the
    rescaled mass at zero. -/
theorem next_balance (v w a b d p q m tail : Nat)
    (positive : 0 < w) (adjacent : v * a = w * d)
    (prev : v * a * p = m * (w + tail))
    (curr : w * b * q = m * tail) :
    d * p = b * q + m := by
  apply Nat.eq_of_mul_eq_mul_left positive
  rw [Nat.mul_add, ← Nat.mul_assoc, ← adjacent, prev, ← Nat.mul_assoc,
      curr, Nat.mul_add, Nat.mul_comm m w, Nat.add_comm]

/-- B*C = split pairs + the part involving a double success. -/
theorem cross (l r x : Nat) :
    (x + l) * (x + r) = l * r + x * (x + l + r) := by
  simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm l x]
  omega

/-- Finite correction identity for arbitrary weights u,v.
    In the integral version u=J_x and v=J_{x-1}. -/
theorem correction (l r x n u v : Nat) :
    l*r*u + x*(n+(x+l+r))*v + x*(x+l+r)*u =
    x*n*v + (x+l)*(x+r)*u + x*(x+l+r)*v := by
  rw [cross, Nat.mul_add x n, Nat.add_mul, Nat.add_mul (l*r)]
  omega

#print axioms first_balance
#print axioms next_balance
#print axioms cross
#print axioms correction
end PrimeLight.HalfSwap
