import Std

/-!
At one interval take the list of flag counts per surviving tuple.
A tuple survives if its count is zero. Repeating observations gives
integer weights. This file uses no distributional assumptions.
-/

namespace PrimeLight.Probe

def live (bs : List Nat) := (bs.filter (fun b => b == 0)).length
def pairs (bs : List Nat) := (bs.map fun b => b * (b-1)).sum

theorem sandwich (bs : List Nat) :
    bs.length ≤ live bs + bs.sum ∧
    2 * (live bs + bs.sum) ≤ 2 * bs.length + pairs bs := by
  induction bs with
  | nil => simp [live, pairs]
  | cons b bs ih =>
    by_cases hb : b = 0
    · subst b
      simp [live, pairs] at ih ⊢
      omega
    · have aux : 2 * (b-1) ≤ b*(b-1) := by
        by_cases he : b = 1
        · simp [he]
        · exact Nat.mul_le_mul_right (b-1) (by omega)
      simp [live, pairs, hb] at ih ⊢
      omega

theorem one_step (bs : List Nat) :
    bs.length - bs.sum ≤ live bs ∧
    2 * live bs ≤ 2 * (bs.length - bs.sum) + pairs bs := by
  have := sandwich bs
  omega

/-- Carry an underestimate c/d with upper error u/d to the next interval.
The updated prediction multiplies by the clipped retention rate. -/
theorem advance (bs : List Nat) (c d u : Nat)
    (lo : c ≤ d * bs.length) (hi : d * bs.length ≤ c + u) :
    let keep := bs.length - bs.sum
    c * keep ≤ (d * bs.length) * live bs ∧
    2 * ((d * bs.length) * live bs) ≤
      2 * (c * keep + u * keep) + (d * bs.length) * pairs bs := by
  dsimp only
  obtain ⟨lower, upper⟩ := one_step bs
  constructor
  · exact Nat.mul_le_mul lo lower
  · have L := Nat.mul_le_mul_left (d * bs.length) upper
    have H := Nat.mul_le_mul_right (bs.length - bs.sum) hi
    rw [Nat.add_mul] at H
    rw [Nat.mul_add, Nat.mul_left_comm _ 2, Nat.mul_left_comm (d * bs.length) 2] at L
    omega

#print axioms sandwich
#print axioms one_step
#print axioms advance
end PrimeLight.Probe
