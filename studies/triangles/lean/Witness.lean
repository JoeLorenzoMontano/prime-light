import Std

/-!
Arithmetic of a straight six-point run. The candidate norm p at index j
satisfies 4p = s² + 3(g−2+4j)². All coordinates are integers.

The general fingerprint assumes g ≡ 6 and s ≡ 0 modulo 7, the necessary
conditions for six consecutive positions to avoid 7. The separate
Occupancy.lean checks those conditions. This file verifies the arithmetic
of explicit candidate values. It does not certify their primality or
exclude intervening primes.
-/

namespace PrimeLight.Witness

abbrev position (s g j p : Int) : Prop :=
  4*p = s^2 + 3*(g-2+4*j)^2

abbrev six (s g a b c d e f : Int) : Prop :=
  position s g 0 a ∧ position s g 1 b ∧ position s g 2 c ∧
  position s g 3 d ∧ position s g 4 e ∧ position s g 5 f

abbrev differences (g a b c d e f : Int) : Prop :=
  b-a = 6*g ∧ c-b = b-a+24 ∧ d-c = c-b+24 ∧
  e-d = d-c+24 ∧ f-e = e-d+24

abbrev classes (a b c d e f : Int) : Prop :=
  a%42 = 19 ∧ b%42 = 13 ∧ c%42 = 31 ∧
  d%42 = 31 ∧ e%42 = 13 ∧ f%42 = 19

private theorem one_gap {s p q t u : Int}
    (hp : 4*p = s^2 + 3*t^2) (hq : 4*q = s^2 + 3*u^2) (h : u = t+4) :
    q-p = 6*t+12 := by
  rw [h] at hq
  simp only [Int.pow_succ, Int.pow_zero, Int.one_mul,
    Int.add_mul, Int.mul_add, Int.mul_comm 4 t] at hp hq
  omega

/-- The next gap grows by 24 at every step. -/
theorem gaps {s g a b c d e f : Int} (h : six s g a b c d e f) :
    differences g a b c d e f := by
  obtain ⟨ha,hb,hc,hd,he,hf⟩ := h
  have ab := one_gap ha hb (by omega)
  have bc := one_gap hb hc (by omega)
  have cd := one_gap hc hd (by omega)
  have de := one_gap hd he (by omega)
  have ef := one_gap he hf (by omega)
  unfold differences
  omega

private theorem sq_mod (n m : Int) :
    n^2 % m = (n%m)^2 % m := by
  simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
  exact (Int.mul_emod n n m).trans
    (by rw [Int.mul_emod (n%m) (n%m) m, Int.emod_emod])

private theorem first {s g a : Int} (hs : s%7 = 0) (hg : g%7 = 6)
    (h : position s g 0 a) (ha : a%6 = 1) : a%42 = 19 := by
  have eq := congrArg (fun n : Int => n%7) h
  change 4*a % 7 = (s^2 + 3*(g-2+4*0)^2) % 7 at eq
  have aux : (g-2+4*0)%7 = 4 := by omega
  rw [Int.add_emod, Int.mul_emod 3, sq_mod s, sq_mod (g-2+4*0), hs, aux] at eq
  omega

/-- The first class modulo 6 and the two coordinate congruences force
the entire list of classes modulo 42. -/
theorem fingerprint {s g a b c d e f : Int}
    (hs : s%7 = 0) (hg : g%7 = 6) (ha : a%6 = 1)
    (h : six s g a b c d e f) : classes a b c d e f := by
  have h₀ := first hs hg h.1 ha
  have h₁ := gaps h
  unfold differences at h₁
  unfold classes
  omega

private theorem square49 {n : Int} (h : n%7 = 0) : n^2 % 49 = 0 := by
  rw [sq_mod n 49]
  have hr : n%49 = 0 ∨ n%49 = 7 ∨ n%49 = 14 ∨ n%49 = 21 ∨
    n%49 = 28 ∨ n%49 = 35 ∨ n%49 = 42 := by omega
  rcases hr with h|h|h|h|h|h|h <;> rw [h] <;> decide

/-- If the straight line is continued in either direction, both flanking
norms are divisible by 49. -/
theorem flanks {s g l r : Int} (hs : s%7 = 0) (hg : g%7 = 6)
    (hl : position s g (-1) l) (hr : position s g 6 r) : 49 ∣ l ∧ 49 ∣ r := by
  have h₀ := square49 hs
  have h₁ := square49 (n := g-2+4*(-1)) (by omega)
  have h₂ := square49 (n := g-2+4*6) (by omega)
  unfold position at hl hr
  omega

/-- A positive g congruent to 6 modulo 7 gives minimum span 420,
with equality exactly when g is 6. -/
theorem span {s g p q : Int} (hpos : g > 0) (hg : 7 ∣ (g-6))
    (hp : 4*p = s^2 + 3*(g-2)^2)
    (hq : 4*q = s^2 + 3*(g+18)^2) :
    q-p = 30*g+240 ∧ q-p ≥ 420 ∧ (q-p = 420 ↔ g = 6) := by
  simp only [Int.sub_eq_add_neg, Int.pow_succ, Int.pow_zero, Int.one_mul,
    Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg,
    Int.mul_comm 2 g, Int.mul_comm 18 g] at hp hq
  omega

abbrev checks (x l a b c d e f r : Int) : Prop :=
  x%7 = 0 ∧ position (2*x) 6 (-1) l ∧
  six (2*x) 6 a b c d e f ∧ position (2*x) 6 6 r ∧
  differences 6 a b c d e f ∧ classes a b c d e f ∧
  l > 49 ∧ l%49 = 0 ∧ r > 49 ∧ r%49 = 0

theorem example_one : checks 2424536933
    5878379339481046489
    5878379339481046501 5878379339481046537 5878379339481046597
    5878379339481046681 5878379339481046789 5878379339481046921
    5878379339481047077 := by decide

theorem example_two : checks 1035591569467
    1072449898751124286664089
    1072449898751124286664101 1072449898751124286664137 1072449898751124286664197
    1072449898751124286664281 1072449898751124286664389 1072449898751124286664521
    1072449898751124286664677 := by decide

#print axioms span
#print axioms gaps
#print axioms fingerprint
#print axioms flanks
#print axioms example_one
#print axioms example_two

end PrimeLight.Witness
