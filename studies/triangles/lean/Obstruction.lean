import Std

/-!
For H = c + d√(-3) of norm h, any position (m,r) with h ∣ m
has norm divisible by h. When h > 1, this rules out a prime
distinct from h at that position, independently of the midpoint.
-/
namespace PrimeLight.Obstruction

def Prime (n : Nat) : Prop :=
  2 ≤ n ∧ ∀ d : Nat, d ∣ n → d = 1 ∨ d = n

def value (a b c d m r : Int) : Nat :=
  ((m*a - 3*r*d)^2 + 3*(m*b + r*c)^2).toNat

private theorem square (x : Int) : x^2 = x*x := by
  rw [Int.pow_succ, Int.pow_succ, Int.pow_zero, Int.one_mul]

private theorem square_mod (h x y : Int) : (h*x + y)^2 % h = y^2 % h := by
  rw [Int.add_comm, square, square, Int.mul_emod, Int.add_mul_emod_self_left,
      ← Int.mul_emod]

/-- Reducing both coordinates modulo h leaves the norm of r√(-3)H. -/
theorem norm_mod (a b c d m r h : Int) (hm : h ∣ m) :
    ((m*a - 3*r*d)^2 + 3*(m*b + r*c)^2) % h = (3*r^2*(c^2 + 3*d^2)) % h := by
  obtain ⟨t, rfl⟩ := hm
  rw [Int.mul_assoc h t a, Int.mul_assoc h t b, Int.sub_eq_add_neg, Int.add_emod,
      square_mod, Int.mul_emod 3, square_mod, ← Int.mul_emod, ← Int.add_emod]
  rw [square, Int.neg_mul_neg, Int.mul_add]
  simp only [square]
  ac_rfl

theorem scale_dvd_value (a b c d m r : Int) (h : Nat)
    (hn : c^2 + 3*d^2 = (h : Int)) (hm : (h : Int) ∣ m) :
    h ∣ value a b c d m r := by
  have hd := norm_mod a b c d m r h hm
  rw [hn, Int.mul_emod_left] at hd
  apply Int.ofNat_dvd.mp
  unfold value
  rw [Int.ofNat_toNat]
  by_cases hx : 0 ≤ (m*a - 3*r*d)^2 + 3*(m*b + r*c)^2
  · rw [Int.max_eq_left hx]
    exact Int.dvd_iff_emod_eq_zero.mpr hd
  · rw [Int.max_eq_right (by omega)]
    exact Int.dvd_zero _

/-- The scale itself need not be prime. -/
theorem no_distinct_prime (a b c d m r : Int) (h : Nat)
    (hh : 1 < h) (hn : c^2 + 3*d^2 = (h : Int)) (hm : (h : Int) ∣ m) :
    ¬ (Prime (value a b c d m r) ∧ value a b c d m r ≠ h) := by
  rintro ⟨hp, hne⟩
  rcases hp.2 h (scale_dvd_value a b c d m r h hn hm) with h1 | he
  · omega
  · exact hne he.symm

/-- The position (7,1) fails for every signed representation of 7. -/
theorem seven (a b c d : Int) (hn : c^2 + 3*d^2 = 7) :
    ¬ (Prime (value a b c d 7 1) ∧ value a b c d 7 1 ≠ 7) :=
  no_distinct_prime a b c d 7 1 7 (by decide) hn (by decide)

#print axioms no_distinct_prime
#print axioms seven

end PrimeLight.Obstruction
