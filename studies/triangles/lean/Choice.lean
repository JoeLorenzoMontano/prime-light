import Std

/-!
Which adjacent pair can continue a complete row? Work with signed
integer coordinates and squared norm x²+3y². The next stretch starts
at position i, with the next point at i+1. The 7-divisibility hypotheses
for a complete fivefold stretch are supplied by Five.lean, force7.
This file is standalone and needs only Std.
-/
namespace PrimeLight.Choice

def norm (x y : Int) := x^2+3*y^2

def nextD (m d i : Int) := m*d+4*i+2-2*m

private theorem gap (a b x y : Int) (hw : norm x y = 12) :
    norm (a+x) (b+y) - norm a b = 2*(a*x+3*(b*y))+12 := by
  unfold norm at *
  simp only [Int.pow_succ,Int.pow_zero,Int.one_mul,Int.add_mul,Int.mul_add,
    Int.mul_comm x a,Int.mul_comm y b] at *
  omega

/-- Taking any edge at i in a stretched row preserves the step, and
the gap divided by six changes to nextD. -/
theorem updateD (a b x y d m i : Int) (hw : norm x y = 12)
    (hg : norm (a+x) (b+y) - norm a b = 6*d) :
    norm (m*a+i*x+x) (m*b+i*y+y) - norm (m*a+i*x) (m*b+i*y) =
      6*nextD m d i := by
  have dot : a*x+3*(b*y) = 3*(d-2) := by
    rw [gap a b x y hw] at hg
    omega
  have hd := congrArg (fun z : Int => m*z) dot
  have hs := congrArg (fun z : Int => i*z) hw
  rw [gap _ _ _ _ hw]
  unfold nextD
  unfold norm at hs
  simp only [Int.pow_succ,Int.pow_zero,Int.one_mul,Int.add_mul,Int.mul_add,
    Int.mul_sub,Int.mul_assoc,Int.mul_left_comm m 3,Int.mul_left_comm i 3,
    Int.mul_comm i 12,Int.mul_comm m 2] at hd hs ⊢
  omega

/-- The signed transverse parameter t = a*y-b*x scales by m regardless
of i. For positive m this gives the same scaling for its absolute value. -/
theorem updateT (a b x y t m i : Int) (h : a*y-b*x=t) :
    (m*a+i*x)*y-(m*b+i*y)*x = m*t := by
  rw [← h, Int.mul_sub, Int.add_mul, Int.add_mul]
  simp only [Int.mul_assoc, Int.mul_comm y x]
  omega

/-- After a 5 or 7, among adjacent interior pairs precisely the
middle one passes the 7-divisibility test for the next fivefold step. -/
theorem onlyMiddle (m d i : Int) (hm : m = 5 ∨ m = 7)
    (h5 : m = 5 → 7 ∣ d) (left : 1 ≤ i) (right : i+1 < m) :
    7 ∣ nextD m d i ↔ 2*i+1 = m := by
  unfold nextD
  rcases hm with rfl|rfl
  · have hd := h5 rfl
    omega
  · omega

/-- At the second stretch, the old index i becomes 7*i. -/
theorem compose (a x i j : Int) :
    7*(5*a+i*x)+j*x = 35*a+(7*i+j)*x := by
  rw [Int.mul_add,Int.add_mul,Int.mul_assoc 7 i,← Int.mul_assoc 7 5]
  rw [Int.add_assoc,show (7:Int)*5=35 by decide]

/-- At every old index one of the first five new indices cancels it
modulo 5. The six-point interior always includes that index. -/
theorem index (i : Int) : ∃ j : Int, 1 ≤ j ∧ j ≤ 5 ∧ 5 ∣ 7*i+j := by
  exact ⟨5-(7*i)%5,by omega⟩

private theorem square5 (x : Int) (h : 5 ∣ x) : 25 ∣ x^2 := by
  obtain ⟨y,rfl⟩ := h
  rw [Int.pow_succ,Int.pow_succ,Int.pow_zero,Int.one_mul,Int.mul_assoc,
    Int.mul_left_comm y 5,← Int.mul_assoc]
  exact Int.dvd_mul_right 25 _

theorem divides25 (a b x y i j : Int) (h : 5 ∣ 7*i+j) :
    25 ∣ norm (35*a+(7*i+j)*x) (35*b+(7*i+j)*y) := by
  have coordinate (u v : Int) : 5 ∣ 35*u+(7*i+j)*v :=
    Int.dvd_add (by omega) (Int.dvd_trans h (Int.dvd_mul_right _ _))
  exact Int.dvd_add (square5 _ (coordinate a x))
    (Int.dvd_trans (square5 _ (coordinate b y)) (Int.dvd_mul_left _ _))

/-- After any fivefold row, a sevenfold continuation from ANY of its
edges produces a multiple of 25 in the interior. -/
theorem blocked (a b x y i : Int) :
    ∃ j : Int, 1 ≤ j ∧ j ≤ 6 ∧ 5 ∣ 7*i+j ∧
    25 ∣ norm (7*(5*a+i*x)+j*x) (7*(5*b+i*y)+j*y) := by
  obtain ⟨j,hj,hk,h⟩ := index i
  refine ⟨j,hj,by omega,h,?_⟩
  rw [compose,compose]
  exact divides25 a b x y i j h

theorem indices :
    5 ∣ 7*(1:Int)+3 ∧ 5 ∣ 7*(2:Int)+1 ∧ 5 ∣ 7*(2:Int)+6 ∧
    5 ∣ 7*(3:Int)+4 := by decide

#print axioms updateD
#print axioms updateT
#print axioms onlyMiddle
#print axioms blocked
#print axioms indices
end PrimeLight.Choice
