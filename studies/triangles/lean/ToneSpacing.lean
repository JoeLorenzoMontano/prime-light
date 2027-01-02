import AllTen

/-!
Arithmetic implications of the signed coefficient formulas.
The analytic identification of a wave coefficient with either formula
remains a separate input. The concrete ten-prime example uses native_decide.
-/
namespace PrimeLight.ToneSpacing
open PrimeLight.Eighteen PrimeLight.AllTen

/-- Twice the choice of the first coordinate congruent to 1 mod 3. -/
def predicted (x : Int) := if x % 3 = 1 then 2*x else -2*x

def direction (x : Int) := if x % 3 = 1 then (1 : Int) else -1

theorem anchor {x : Int} (h : x % 3 ≠ 0) : predicted x % 3 = 2 := by
  unfold predicted
  split <;> omega

/-- Adjacent positions increase r by two, which reduces x by 6d. -/
theorem adjacent (x d : Int) :
    predicted (x-6*d) - predicted x = -12 * direction x * d := by
  unfold predicted direction
  by_cases h : x % 3 = 1
  · rw [if_pos (show (x-6*d)%3 = 1 by omega), if_pos h, if_pos h]
    simp
    omega
  · rw [if_neg (show (x-6*d)%3 ≠ 1 by omega), if_neg h, if_neg h]
    simp
    omega

/-- A mirror pair is centered on the predicted value at its midpoint. -/
theorem balanced (x u : Int) :
    predicted (x-3*u) + predicted (x+3*u) = 2*predicted x := by
  unfold predicted
  split <;> split <;> split <;> omega

theorem stretch {x : Int} (h : x % 3 ≠ 0) :
    direction (5*x) = -direction x ∧ predicted (5*x) = -5*predicted x := by
  unfold direction predicted
  constructor <;> split <;> split <;> omega

/-- N0 - 2 N3 and N0 + N3 always agree modulo three. -/
theorem congruent (z t : Int) : (z-2*t)%3 = (z+t)%3 := by omega

/-- Divisor sum formulas supplied in the three respective cases.
The primes and the divisor-sum identities are external inputs. -/
inductive Shape (n total : Int) : Prop where
  | one : total = 1+n → Shape n total
  | two (p q : Int) : n = p*q → total = (1+p)*(1+q) → Shape n total
  | square (p : Int) : n = p*p → total = 1+p+p*p → Shape n total

theorem two_residue (p q : Int) (h : (p*q)%3 = 1) :
    ((1+p)*(1+q))%3 ≠ 2 := by
  rw [Int.mul_emod] at h ⊢
  have a : p%3=0 ∨ p%3=1 ∨ p%3=2 := by omega
  have b : q%3=0 ∨ q%3=1 ∨ q%3=2 := by omega
  rw [Int.add_emod 1 p, Int.add_emod 1 q]
  rcases a with a|a|a <;> rcases b with b|b|b <;>
    rw [a,b] at h ⊢ <;> revert h <;> decide

theorem residue {n z t : Int} (h : n%3 = 1) (shape : Shape n (z+t)) :
    (z-2*t)%3 = 2 ↔ z+t = 1+n := by
  rw [congruent]
  refine ⟨?_, fun _ => by omega⟩
  intro ok
  cases shape with
  | one ht => exact ht
  | two p q hn ht =>
    rw [hn] at h
    rw [ht] at ok
    exact False.elim (two_residue p q h ok)
  | square p hn ht =>
    rw [hn] at h
    have a : p%3≠0 := by
      intro hz
      rw [Int.mul_emod, hz] at h
      omega
    omega

def atThirteen : Seed := ⟨2464,-16408,1,2⟩

theorem example_hit : scaleNorm atThirteen = 13 ∧ Success atThirteen 16408 2 := by
  exact ⟨by decide, of_attest (by native_decide)⟩

#print axioms adjacent
#print axioms balanced
#print axioms stretch
#print axioms residue
#print axioms example_hit
end PrimeLight.ToneSpacing
