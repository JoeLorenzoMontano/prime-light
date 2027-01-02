import Recurrence

/-!
For indices above the target mean, each one-sided shortfall costs at
most the mass at that exact index, multiplied by the target numerator.
Hence the sum of all untested shortfalls costs at most the tail mass.
-/

namespace PrimeLight.Recurrence

def short (xs : List Nat) (a b j : Nat) :=
  a * tail xs j - b * marked xs j

theorem short_le (xs : List Nat) (a b j : Nat) (h : a ≤ b * (j+1)) :
    short xs a b j ≤ a * mass xs j := by
  have m := Nat.le_trans (Nat.mul_le_mul_right (tail xs (j+1)) h)
    (by rw [Nat.mul_assoc]; exact Nat.mul_le_mul_left b (marked_lower xs j) :
      b*(j+1) * tail xs (j+1) ≤ b * marked xs j)
  rw [short, (adjacent xs j).1, Nat.mul_add]
  omega

def after (xs : List Nat) (a b n : Nat) : Nat → Nat
  | 0 => 0
  | m+1 => after xs a b n m + short xs a b (n+m+1)

theorem short_tail (xs : List Nat) (a b n m : Nat) (h : a ≤ b * (n+2)) :
    after xs a b n m + a * tail xs (n+m+1) ≤ a * tail xs (n+1) := by
  induction m with
  | zero => simp [after]
  | succ m ih =>
    have bound := short_le xs a b (n+m+1)
      (Nat.le_trans h (Nat.mul_le_mul_left b (by omega)))
    rw [(adjacent xs (n+m+1)).1, Nat.mul_add] at ih
    rw [after, ← Nat.add_assoc n m 1]
    omega

theorem short_pairs (xs : List Nat) (a b n m : Nat) (h : a ≤ b * (n+2)) :
    ((n+1)*n) * after xs a b n m ≤ a * pairs xs := by
  have small := short_tail xs a b n m h
  have aux : after xs a b n m ≤ a * tail xs (n+1) := by omega
  apply Nat.le_trans (Nat.mul_le_mul_left ((n+1)*n) aux)
  rw [Nat.mul_left_comm]
  exact Nat.mul_le_mul_left a (tail_bound xs n)

#print axioms short_le
#print axioms short_tail
#print axioms short_pairs

end PrimeLight.Recurrence
