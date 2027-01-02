import Probe

/-!
Compare a single stage with independent random permutation of its columns.
All quantities are natural numbers. The displayed bounds clear denominators.
-/

namespace PrimeLight.Successive

open PrimeLight.Probe

/-- Product of the numbers of unflagged entries in the columns. -/
def good (n : Nat) : List Nat → Nat
  | [] => 1
  | f :: fs => (n - f) * good n fs

/-- Sum of products of flag counts over unordered pairs of columns. -/
def cross : List Nat → Nat
  | [] => 0
  | f :: fs => f * fs.sum + cross fs

/-- Two terms of inclusion-exclusion for the independent column experiment. -/
theorem independent (n : Nat) (fs : List Nat) (ok : ∀ f ∈ fs, f ≤ n) :
    let D := n ^ fs.length
    let P := good n fs
    P ≤ D ∧
    n * D ≤ n * P + D * fs.sum ∧
    n * (n * P + D * fs.sum) ≤ n * (n * D) + D * cross fs := by
  induction fs with
  | nil => simp [good, cross]
  | cons f fs ih =>
    have hf := ok f (by simp)
    obtain ⟨p, lo, hi⟩ := ih (fun a ha => ok a (by simp [ha]))
    have e : (n - f) * good n fs + f * good n fs = n * good n fs := by
      rw [← Nat.add_mul, Nat.sub_add_cancel hf]
    simp only [List.length_cons, List.sum_cons, Nat.pow_succ, good, cross]
    refine ⟨?_, ?_, ?_⟩
    · rw [Nat.mul_comm (n ^ fs.length)]
      exact Nat.mul_le_mul (Nat.sub_le n f) p
    · have a := Nat.mul_le_mul_left n lo
      have b := Nat.mul_le_mul_left (n * f) p
      have c := congrArg (n * ·) e
      simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, Nat.mul_left_comm,
        Nat.mul_comm] at a b c ⊢
      omega
    · have a := Nat.mul_le_mul_left n hi
      have b := Nat.mul_le_mul_left (n * f) lo
      have c := congrArg ((n * n) * ·) e
      simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, Nat.mul_left_comm,
        Nat.mul_comm] at a b c ⊢
      omega

/-- Both one-sided estimates. The actual excess is controlled by the row
pairs and the shuffled excess by products of different column counts. -/
theorem directions (bs fs : List Nat)
    (total : fs.sum = bs.sum) (ok : ∀ f ∈ fs, f ≤ bs.length) :
    let n := bs.length
    let D := n ^ fs.length
    let P := good n fs
    2 * (D * live bs) ≤ 2 * (n * P) + D * pairs bs ∧
    n * (n * P) ≤ n * (D * live bs) + D * cross fs := by
  obtain ⟨lo, hi⟩ := sandwich bs
  obtain ⟨_, lower, upper⟩ := independent bs.length fs ok
  dsimp only
  constructor
  · have a := Nat.mul_le_mul_left (bs.length ^ fs.length) hi
    have b := Nat.mul_le_mul_left 2 lower
    simp only [total, Nat.mul_add, Nat.add_mul, Nat.mul_assoc,
      Nat.mul_left_comm, Nat.mul_comm] at a b ⊢
    omega
  · have a := Nat.mul_le_mul_left (bs.length * bs.length ^ fs.length) lo
    simp only [total, Nat.mul_add, Nat.add_mul, Nat.mul_assoc,
      Nat.mul_left_comm, Nat.mul_comm] at a upper ⊢
    omega

/-- For n positive divide by 2 n D. The left side becomes the absolute
difference between the live count and n times the product of the individual
column survival rates. The bound uses the larger of the two corrections. -/
theorem shuffle (bs fs : List Nat)
    (total : fs.sum = bs.sum) (ok : ∀ f ∈ fs, f ≤ bs.length) :
    let n := bs.length
    let D := n ^ fs.length
    let A := 2 * n * (D * live bs)
    let B := 2 * n * (n * good n fs)
    (A - B) + (B - A) ≤ max (n * D * pairs bs) (2 * D * cross fs) := by
  obtain ⟨left, right⟩ := directions bs fs total ok
  have a := Nat.mul_le_mul_left bs.length left
  have b := Nat.mul_le_mul_left 2 right
  dsimp only
  simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, Nat.mul_left_comm,
    Nat.mul_comm] at a b ⊢
  omega

#print axioms independent
#print axioms directions
#print axioms shuffle

end PrimeLight.Successive
