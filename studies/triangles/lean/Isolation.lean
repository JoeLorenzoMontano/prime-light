import Std

/-! Exponent inequalities for two doubled offsets at four prime positions.
    The incidence geometry, residue estimates and density inputs are separate.
    Here a/b is the exponent of the intermediate cutoff. -/
namespace PrimeLight.Isolation

theorem generic_neighbor (b : Nat) (pos : 0 < b) : 10*b < 12*b := by
  omega

theorem rank_savings (a b : Nat) (cut : 4*a < b) :
    7*b + 12*a < 10*b ∧ 14*b + 24*a < 20*b ∧ 16*b + 24*a < 30*b := by
  omega

theorem diagonal_growth (a b : Nat) (pos : 0 < b) :
    4*b + 2*(12*b + 24*a) = (16*b + 24*a) + 10*b + (2*b + 24*a) ∧
    0 < 2*b + 24*a := by
  omega

/-- A single nonzero summand makes the triangle inequality an equality. -/
theorem abs_sum (xs : List Int)
    (only : (xs.filter (fun z => z != 0)).length ≤ 1) :
    xs.sum.natAbs = (xs.map Int.natAbs).sum := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    by_cases hx : x = 0
    · subst x
      simp at only
      simpa using ih only
    · have empty : xs.filter (fun z => z != 0) = [] := by
        simpa [hx] using only
      have vanish : xs.sum = 0 := by
        have h : ∀ ys : List Int, ys.filter (fun z => z != 0) = [] → ys.sum = 0 := by
          intro ys
          induction ys with
          | nil => simp
          | cons y ys hys =>
            by_cases e : y = 0
            · simpa [e] using hys
            · simp [e]
        exact h xs empty
      have rest := ih (by simp [empty])
      rw [vanish] at rest
      simp [vanish, ← rest]

#print axioms generic_neighbor
#print axioms rank_savings
#print axioms diagonal_growth
#print axioms abs_sum
end PrimeLight.Isolation
