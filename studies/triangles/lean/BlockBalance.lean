import Std

/-!
Finite exchange estimates for integer-scaled weights.
The distribution of labels and the hypotheses on the weights are inputs.
-/
namespace PrimeLight.BlockBalance

/-- At two adjacent feasible overlaps i and i+1, let n count the blank
    rows at i, and l,r count the two types of singletons at i+1. -/
theorem rates (i n l r : Nat) :
    (l+1)*(r+1) + (i+1)*(n+1) = (i+n+l+r+2) + i*n + l*r := by
  simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
  omega

/-- Subtract adjacent balances where the weight q is maximal.
    M is the scaled reference expectation and cap bounds the local drop. -/
theorem at_maximum (A up down up' down' prev q next M f g cap : Nat)
    (delta : up + down' = A + down + up')
    (left : up*q + M = down*prev + f)
    (right : up'*next + M = down'*q + g)
    (p : prev ≤ q) (s : next ≤ q) (drop : f ≤ g + cap) :
    A*q ≤ cap := by
  have h := congrArg (fun v => v*q) delta
  simp only [Nat.add_mul] at h
  have h₁ := Nat.mul_le_mul_left down p
  have h₂ := Nat.mul_le_mul_left up' s
  omega

/-- Uniform control of the swap score for an avoidance probability
    indexed by j opposite successes. F clears all denominators. -/
theorem avoidance (A j q cap F : Nat)
    (slope : A*q ≤ cap) (lip : A*cap ≤ j*F) :
    A*A*q ≤ j*F := by
  rw [Nat.mul_assoc]
  exact Nat.le_trans (Nat.mul_le_mul_left A slope) lip

/-- The three signed differences telescope in the specified order. -/
theorem decomposition (observed two three four : Int) :
    observed - four = (observed - two) + (two - three) + (three - four) := by
  omega

#print axioms rates
#print axioms at_maximum
#print axioms avoidance
#print axioms decomposition
end PrimeLight.BlockBalance
