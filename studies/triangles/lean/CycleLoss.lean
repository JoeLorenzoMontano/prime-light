import Std

/-!
Integer exponent bookkeeping for a cycle of length n and collision rank r.
c is the exponent saved per rank, w the weight of one vertex and one edge,
and b the weight of a single vertex. Clear denominators first.
The geometric rank and loss estimates are hypotheses.
-/
namespace PrimeLight.CycleLoss

/-- A sufficient even length, without attempting to minimize it. -/
def lengthFor (w b : Nat) : Nat := 2 * (4 * (w - b) + 2)

theorem length_valid (c w b : Nat) (gap : w < c) :
    4 ≤ lengthFor w b ∧ lengthFor w b % 2 = 0 ∧
    8 * (w - b) < (c - w) * lengthFor w b := by
  have h := Nat.mul_le_mul_right (lengthFor w b) (Nat.sub_pos_of_lt gap)
  rw [Nat.one_mul] at h
  have hn : 4 ≤ lengthFor w b ∧ lengthFor w b % 2 = 0 ∧ 8 * (w - b) < lengthFor w b := by
    unfold lengthFor
    rw [Nat.mul_mod_right, Nat.mul_add, ← Nat.mul_assoc]
    exact ⟨Nat.le_add_left 4 _, rfl, Nat.lt_add_of_pos_right (by decide)⟩
  exact ⟨hn.1,hn.2.1,Nat.lt_of_lt_of_le hn.2.2 h⟩

/-- A cycle with fewer contaminated edges than edges admits a clean cut.
    The list can be in cyclic order starting from any edge. -/
theorem clean_cut {α : Type} (edges : List α) (bad : α → Bool) (r : Nat)
    (bound : (edges.filter bad).length ≤ 8 * r)
    (long : 8 * r < edges.length) :
    ∃ e ∈ edges, bad e = false := by
  by_cases h : ∃ e ∈ edges, bad e = false
  · exact h
  · have all : ∀ e ∈ edges, bad e = true := by
      intro e he
      cases q : bad e with
      | true => rfl
      | false => exact False.elim (h ⟨e, he, q⟩)
    rw [List.filter_eq_self.mpr all] at bound
    omega

/-- In each nonzero rank the collision probability saves a strictly larger
    exponent than the repeated-center weights cost. -/
theorem saving (c w b n r loss : Nat) (gap : w < c) (rank : 0 < r)
    (length : 8 * (w - b) < (c - w) * n)
    (clean : 8 * r < n → loss ≤ w * r)
    (general : loss ≤ w * r + (w - b)) :
    loss < c * r := by
  by_cases h : 8 * r < n
  · exact Nat.lt_of_le_of_lt (clean h) (Nat.mul_lt_mul_of_pos_right gap rank)
  · have m := Nat.mul_le_mul_left (c - w) (Nat.le_of_not_lt h)
    rw [Nat.mul_left_comm (c - w) 8 r, Nat.sub_mul c w r] at m
    omega

/-- The original ten-position radius has cost 10b per rank. -/
theorem original (w b n r loss : Nat) (gap : w < 10 * b) (rank : 0 < r)
    (length : 8 * (w - b) < (10 * b - w) * n)
    (clean : 8 * r < n → loss ≤ w * r)
    (general : loss ≤ w * r + (w - b)) :
    loss < 10 * b * r :=
  saving (10 * b) w b n r loss gap rank length clean general

#print axioms length_valid
#print axioms clean_cut
#print axioms saving
#print axioms original
end PrimeLight.CycleLoss
