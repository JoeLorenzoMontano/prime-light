import Std

/-! Exponent comparison for an averaged trace of order m+1.
b clears denominators. Requires the matrix and sieve estimates as input. -/
namespace PrimeLight.TraceLimit

theorem growth (b w v m : Nat) (weight : 10*b ≤ w) (vertex : v < 10*b) :
    (m+1)*(10*b) + (w+v) < 20*b + (m+1)*w := by
  have step := Nat.mul_le_mul_left m weight
  rw [Nat.succ_mul m (10*b), Nat.succ_mul m w]
  omega

theorem two (b a m : Nat) (pos : 0 < b) (bound : 7*b ≤ 16*a) :
    (m+1)*(10*b) + ((3*b + 16*a)+2*b) < 20*b + (m+1)*(3*b + 16*a) :=
  growth b (3*b + 16*a) (2*b) m (by omega) (by omega)

theorem three (b a m : Nat) (pos : 0 < b) (bound : b ≤ 14*a) :
    (m+1)*(10*b) + ((8*b + 28*a)+4*b) < 20*b + (m+1)*(8*b + 28*a) :=
  growth b (8*b + 28*a) (4*b) m (by omega) (by omega)

theorem four (b a m : Nat) (pos : 0 < b) :
    (m+1)*(10*b) + ((20*b + 48*a)+8*b) < 20*b + (m+1)*(20*b + 48*a) :=
  growth b (20*b + 48*a) (8*b) m (by omega) (by omega)

#print axioms growth
#print axioms two
#print axioms three
#print axioms four
end PrimeLight.TraceLimit
