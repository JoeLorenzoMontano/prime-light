import Std

/-!
Squared distances in a triangular lattice. Integer coordinates (A,B)
represent planar points (A, √3 B). For split prime readings, A is chosen
to be 1 modulo 3 and A+B is odd. We only need these two congruences.

Theorems concern the full planar difference, including both coordinates.
They do not bound an angular difference alone, prove a representation
theorem for primes, or assert any frequency for the allowed distances.
-/

namespace PrimeLight.LatticeShells

def distSq (x y : Int) : Int := x^2 + 3*y^2

def shell (x y : Int) : Int := distSq x y / 12

private theorem sq (x : Int) : x^2 = x*x := by
  rw [Int.pow_succ, Int.pow_succ, Int.pow_zero, Int.one_mul]

private theorem sq_sign (x : Int) : 0 ≤ x^2 ∧ (x ≠ 0 → 0 < x^2) := by
  rw [sq]
  by_cases h : 0 ≤ x
  · exact ⟨Int.mul_nonneg h h, fun hx => Int.mul_pos (by omega) (by omega)⟩
  · rw [← Int.neg_mul_neg x]
    exact ⟨Int.mul_nonneg (by omega) (by omega), fun _ => Int.mul_pos (by omega) (by omega)⟩

private theorem sq4 (x : Int) : x^2 % 4 = x % 2 := by
  rw [sq, Int.mul_emod]
  have h : x % 4 = 0 ∨ x % 4 = 1 ∨ x % 4 = 2 ∨ x % 4 = 3 := by omega
  rcases h with h | h | h | h <;> rw [h] <;> omega

private theorem sq9 {x : Int} (hx : x % 3 = 0) : x^2 % 9 = 0 := by
  rw [sq, Int.mul_emod]
  have h : x % 9 = 0 ∨ x % 9 = 3 ∨ x % 9 = 6 := by omega
  rcases h with h | h | h <;> rw [h] <;> omega

private theorem sq3 (x : Int) : x^2 % 3 = 0 ∨ x^2 % 3 = 1 := by
  rw [sq, Int.mul_emod]
  have h : x % 3 = 0 ∨ x % 3 = 1 ∨ x % 3 = 2 := by omega
  rcases h with h | h | h <;> rw [h] <;> omega

private theorem sq16 (x : Int) :
    x^2 % 16 = 0 ∨ x^2 % 16 = 1 ∨ x^2 % 16 = 4 ∨ x^2 % 16 = 9 := by
  rw [sq, Int.mul_emod]
  have h : x % 16 = 0 ∨ x % 16 = 1 ∨ x % 16 = 2 ∨ x % 16 = 3 ∨
      x % 16 = 4 ∨ x % 16 = 5 ∨ x % 16 = 6 ∨ x % 16 = 7 ∨
      x % 16 = 8 ∨ x % 16 = 9 ∨ x % 16 = 10 ∨ x % 16 = 11 ∨
      x % 16 = 12 ∨ x % 16 = 13 ∨ x % 16 = 14 ∨ x % 16 = 15 := by omega
  rcases h with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h <;>
    rw [h] <;> omega

/-- Any allowed displacement has squared length divisible by twelve.
Its shell index is a square modulo three and cannot be two modulo four. -/
theorem shell_residues {x y : Int} (h3 : x % 3 = 0) (h2 : x % 2 = y % 2) :
    12 ∣ distSq x y ∧ shell x y % 3 = y^2 % 3 ∧ shell x y % 4 ≠ 2 := by
  unfold shell distSq
  have hx := sq4 x
  have hy := sq4 y
  have hd : 12 ∣ x^2 + 3*y^2 := by
    have := sq9 h3
    omega
  refine ⟨hd, ?_, ?_⟩
  · have := sq9 h3
    omega
  · have h16x := sq16 x
    have h16y := sq16 y
    omega

/-- A nonzero displacement is in shell one or in shell three or higher. -/
theorem separation {A B C D : Int}
    (ha : A % 3 = 1) (hc : C % 3 = 1)
    (hab : (A+B) % 2 = 1) (hcd : (C+D) % 2 = 1)
    (hd : C ≠ A ∨ D ≠ B) :
    12 ∣ distSq (C-A) (D-B) ∧
    12 ≤ distSq (C-A) (D-B) ∧
    (distSq (C-A) (D-B) = 12 ∨ 36 ≤ distSq (C-A) (D-B)) ∧
    (shell (C-A) (D-B) % 3 = 0 ∨ shell (C-A) (D-B) % 3 = 1) ∧
    shell (C-A) (D-B) % 4 ≠ 2 := by
  obtain ⟨h, h3, h4⟩ := shell_residues (x := C-A) (y := D-B) (by omega) (by omega)
  have hs := sq3 (D-B)
  have hp : 0 < distSq (C-A) (D-B) := by
    unfold distSq
    obtain ⟨hx, hx'⟩ := sq_sign (C-A)
    obtain ⟨hy, hy'⟩ := sq_sign (D-B)
    omega
  refine ⟨h, by omega, ?_, by omega, h4⟩
  unfold shell at h3
  omega

private theorem small_of_sq {x n : Int} (hn : 0 ≤ n) (h : x^2 < (n+1)*(n+1)) :
    -n ≤ x ∧ x ≤ n := by
  rw [sq] at h
  have aux (z : Int) (hz : z*z < (n+1)*(n+1)) : z ≤ n := by
    by_cases hz' : z ≤ n
    · exact hz'
    · have := Int.mul_le_mul (a := n+1) (c := z) (b := n+1) (d := z)
        (by omega) (by omega) (by omega) (by omega)
      omega
  have hp := aux x h
  have hn' := aux (-x) (by rw [Int.neg_mul_neg]; exact h)
  omega

/-- The six nearest nonzero displacements, with both signs independent. -/
theorem first_shell (x y : Int) :
    distSq x y = 12 ↔
      (x = 0 ∧ (y = 2 ∨ y = -2)) ∨
      ((x = 3 ∨ x = -3) ∧ (y = 1 ∨ y = -1)) := by
  unfold distSq
  constructor
  · intro h
    have hx := (sq_sign x).1
    have hy := (sq_sign y).1
    have h1 := small_of_sq (x := x) (n := 3) (by decide) (by omega)
    have h2 := small_of_sq (x := y) (n := 2) (by decide) (by omega)
    have h9 : x % 3 = 0 := by
      have hs : x^2 % 3 = 0 := by omega
      rw [sq, Int.mul_emod] at hs
      have ht : x % 3 = 0 ∨ x % 3 = 1 ∨ x % 3 = 2 := by omega
      rcases ht with ht | ht | ht <;> rw [ht] at hs <;> omega
    have hx' : x = -3 ∨ x = 0 ∨ x = 3 := by omega
    have hy' : y = -2 ∨ y = -1 ∨ y = 0 ∨ y = 1 ∨ y = 2 := by omega
    rcases hx' with rfl | rfl | rfl <;>
      rcases hy' with rfl | rfl | rfl | rfl | rfl <;> revert h <;> decide
  · intro h
    rcases h with ⟨rfl, rfl | rfl⟩ | ⟨rfl | rfl, rfl | rfl⟩ <;> decide

#print axioms shell_residues
#print axioms separation
#print axioms first_shell

/-- First-shell displacements separate into two types according to the
norm difference modulo twelve. A reading is twice the horizontal coordinate. -/
theorem first_shell_gap {A B C D : Int} (hab : (A+B) % 2 = 1)
    (h : distSq (C-A) (D-B) = 12) :
    ((distSq C D - distSq A B) % 12 = 0 ∧ 2*C - 2*A = 0) ∨
    ((distSq C D - distSq A B) % 12 = 6 ∧ (2*C - 2*A = 6 ∨ 2*C - 2*A = -6)) := by
  have H := (first_shell (C-A) (D-B)).mp h
  let x := C-A
  let y := D-B
  have hx : C = A+x := by unfold x; omega
  have hy : D = B+y := by unfold y; omega
  change distSq x y = 12 at h
  change (x = 0 ∧ (y = 2 ∨ y = -2)) ∨
    ((x = 3 ∨ x = -3) ∧ (y = 1 ∨ y = -1)) at H
  have hid : distSq C D - distSq A B = 2*(A*x) + 6*(B*y) + 12 := by
    rw [hx, hy, ← h]
    unfold distSq
    simp only [sq, Int.add_mul, Int.mul_add, Int.mul_comm x A, Int.mul_comm y B]
    omega
  rcases H with ⟨hx', hy' | hy'⟩ | ⟨hx' | hx', hy' | hy'⟩ <;>
    rw [hx', hy'] at hid <;>
    simp only [Int.mul_zero, Int.mul_one, Int.mul_neg, Int.mul_comm A (3:Int),
      Int.mul_comm B (2:Int)] at hid <;> omega

#print axioms first_shell_gap

/-- Repeating the same shortest displacement increments the norm gap by 24. -/
theorem consecutive_gaps (A B x y : Int) (hs : distSq x y = 12) :
    distSq (A+x+x) (B+y+y) - distSq (A+x) (B+y) =
      distSq (A+x) (B+y) - distSq A B + 24 := by
  unfold distSq at *
  simp only [sq, Int.add_mul, Int.mul_add] at *
  omega

private theorem norm7 (A B : Int) (h : (A-2*B)%7 = 0) : distSq A B % 7 = 0 := by
  have h1 : A%7=(2*B)%7 := by omega
  have h2 : A^2%7=(2*B)^2%7 := by
    rw [sq, sq, Int.mul_emod A A, h1, ← Int.mul_emod]
  have h3 : (2*B)^2 = 4*(B*B) := by
    rw [sq, Int.mul_assoc, Int.mul_left_comm B 2, ← Int.mul_assoc]
    rfl
  rw [h3] at h2
  unfold distSq
  rw [sq B]
  omega

/-- Every run of seven points separated by the same shortest displacement
includes a point of norm divisible by 7. The six steps have invertible
slopes x−2y modulo 7. Choose the negative inverse separately in each case. -/
theorem seven_points (A B x y : Int) (hs : distSq x y = 12) :
    ∃ i : Int, 0 ≤ i ∧ i < 7 ∧ distSq (A+i*x) (B+i*y) % 7 = 0 := by
  have pick : ∃ i : Int, 0 ≤ i ∧ i < 7 ∧ (A+i*x-2*(B+i*y))%7 = 0 := by
    rcases (first_shell x y).mp hs with ⟨rfl, rfl | rfl⟩ | ⟨rfl | rfl, rfl | rfl⟩
    · exact ⟨(2*(A-2*B))%7, by omega⟩
    · exact ⟨(-2*(A-2*B))%7, by omega⟩
    · exact ⟨(-(A-2*B))%7, by omega⟩
    · exact ⟨(-3*(A-2*B))%7, by omega⟩
    · exact ⟨(3*(A-2*B))%7, by omega⟩
    · exact ⟨(A-2*B)%7, by omega⟩
  obtain ⟨i, hl, hu, hit⟩ := pick
  exact ⟨i, hl, hu, norm7 _ _ hit⟩

#print axioms consecutive_gaps
#print axioms seven_points

end PrimeLight.LatticeShells
