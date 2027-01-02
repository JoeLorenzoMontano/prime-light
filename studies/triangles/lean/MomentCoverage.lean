import Std

/-! Integer-valued two-moment lower bounds for nonempty lists.
No prime theorem or probabilistic independence is assumed. -/
namespace PrimeLight.MomentCoverage

def hits : List Nat → Int
  | [] => 0
  | x :: xs => (x : Int) + hits xs

def pairs : List Nat → Int
  | [] => 0
  | x :: xs => (x : Int) * ((x : Int) - 1) + pairs xs

def covered : List Nat → Int
  | [] => 0
  | x :: xs => (if x = 0 then 0 else 1) + covered xs

theorem point (x : Nat) (j : Int) :
    2*j*(x : Int) - (x : Int)*((x : Int)-1) ≤
      j*(j+1)*(if x = 0 then 0 else 1) := by
  by_cases hz : x = 0
  · subst x
    simp
  · have ha : 0 ≤ ((x : Int)-j)*((x : Int)-j-1) := by
      by_cases h : (x : Int) ≤ j
      · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
      · exact Int.mul_nonneg (by omega) (by omega)
    rw [if_neg hz, Int.mul_one]
    have e : ((x : Int)-j)*((x : Int)-j-1) =
        (x : Int)*((x : Int)-1) - 2*j*(x : Int) + j*(j+1) := by
      simp only [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.add_mul, Int.mul_one,
        Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
      rw [show j * ((x : Int) * 2) = j * (x : Int) + j * (x : Int) from by
        rw [show (2 : Int) = 1 + 1 by decide, Int.mul_add, Int.mul_one, Int.mul_add]]
      omega
    omega

/-- Divide by j(j+1) and the number of scales to get the coverage
lower bound (2j E X - E[X(X-1)]) / (j(j+1)). -/
theorem coverage_bound (xs : List Nat) (j : Int) :
    2*j*hits xs - pairs xs ≤ j*(j+1)*covered xs := by
  induction xs with
  | nil => simp [hits, pairs, covered]
  | cons x xs ih =>
    have h := point x j
    simp only [hits, pairs, covered]
    rw [Int.mul_add, Int.mul_add]
    omega

#print axioms point
#print axioms coverage_bound
end PrimeLight.MomentCoverage
