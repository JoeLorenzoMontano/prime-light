import Std

/-!
Only factors 5 and 7 can have all interior norms prime and greater than 7.
This is a necessary condition for an integer dilation of a shortest step.
The parent pair need not be prime. The exceptional factors need separate
examples to establish existence.
-/

namespace PrimeLight.ScaleLimit

def norm (x y : Int) := x^2 + 3*y^2

def interior (x y a b m i : Int) := norm (m*x+i*a) (m*y+i*b)

private theorem sq (x : Int) : x^2 = x*x := by
  rw [Int.pow_succ, Int.pow_succ, Int.pow_zero, Int.one_mul]

/-- The first point always has the same residue as the squared step
length modulo the dilation factor. This handles 2, 3, 4 and 6 uniformly. -/
theorem first (x y a b m : Int) (hs : norm a b = 12) :
    interior x y a b m 1 % m = 12 % m := by
  have aux (u v : Int) : (m*u+v)^2 % m = v^2 % m := by
    have h : (m*u+v)%m = v%m := by
      rw [Int.add_comm, Int.add_mul_emod_self_left]
    rw [sq, sq, Int.mul_emod, h, ← Int.mul_emod]
  rw [← hs]
  unfold interior norm
  simp only [Int.one_mul]
  rw [Int.add_emod, Int.mul_emod 3, aux x a, aux y b, ← Int.mul_emod, ← Int.add_emod]

-- The factor x − 2y of the norm modulo 7, as in LatticeShells.lean.
private theorem norm7 (x y : Int) (h : (x-2*y)%7 = 0) : norm x y % 7 = 0 := by
  have h1 : x%7=(2*y)%7 := by omega
  have h2 : x^2%7=(2*y)^2%7 := by
    rw [sq, sq, Int.mul_emod x x, h1, ← Int.mul_emod]
  have h3 : (2*y)^2 = 4*(y*y) := by
    rw [sq, Int.mul_assoc, Int.mul_left_comm y 2, ← Int.mul_assoc]
    rfl
  rw [h3] at h2
  unfold norm
  rw [sq y]
  omega

private theorem residue (x : Int) : ∃ i : Fin 7, (i.val : Int) = x%7 := by
  exact ⟨⟨(x%7).toNat, by omega⟩, Int.toNat_of_nonneg (by omega)⟩

private theorem pick (x a : Int) (ha : a%7 ≠ 0) :
    ∃ i : Int, 1 ≤ i ∧ i ≤ 7 ∧ (x+i*a)%7 = 0 := by
  have check : ∀ u v : Fin 7, v.val ≠ 0 →
      ((List.range 7).any fun (j : Nat) =>
        ((u.val : Int)+((j : Int)+1)*v.val)%7 == 0) = true := by decide
  obtain ⟨u,hu⟩ := residue x
  obtain ⟨v,hv⟩ := residue a
  obtain ⟨j,hj,h⟩ := List.any_eq_true.mp (check u v (by omega))
  rw [List.mem_range] at hj
  rw [beq_iff_eq, hu, hv] at h
  refine ⟨(j : Int)+1, by omega, by omega, ?_⟩
  rw [Int.add_emod, Int.mul_emod]
  rw [Int.add_emod, Int.emod_emod, Int.mul_emod, Int.emod_emod] at h
  exact h

/-- One of positions 1 through 7 is a multiple of 7 on every line. -/
theorem seven (x y a b m : Int) (hs : norm a b = 12) :
    ∃ i : Int, 1 ≤ i ∧ i ≤ 7 ∧ 7 ∣ interior x y a b m i := by
  have ha : (a-2*b)%7 ≠ 0 := by
    intro h
    have := norm7 a b h
    omega
  obtain ⟨i,lo,hi,h⟩ := pick (m*x-2*(m*y)) (a-2*b) ha
  rw [Int.mul_sub, Int.mul_left_comm i 2] at h
  refine ⟨i,lo,hi,Int.dvd_of_emod_eq_zero (norm7 _ _ ?_)⟩
  omega

/-- At any other integer scale at least two, some strictly interior norm
has a divisor among 2, 3 and 7. -/
theorem limit (x y a b m : Int) (hs : norm a b = 12)
    (hm : 2 ≤ m) (h5 : m ≠ 5) (h7 : m ≠ 7) :
    ∃ i : Int, 1 ≤ i ∧ i < m ∧
      (2 ∣ interior x y a b m i ∨ 3 ∣ interior x y a b m i ∨
       7 ∣ interior x y a b m i) := by
  by_cases large : 8 ≤ m
  · obtain ⟨i,lo,hi,h⟩ := seven x y a b m hs
    exact ⟨i,lo,by omega,Or.inr (Or.inr h)⟩
  refine ⟨1,by omega,by omega,?_⟩
  have h := first x y a b m hs
  have cases : m=2 ∨ m=3 ∨ m=4 ∨ m=6 := by omega
  rcases cases with rfl | rfl | rfl | rfl <;> omega

#print axioms first
#print axioms seven
#print axioms limit

end PrimeLight.ScaleLimit
