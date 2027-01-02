import Std

/-!
A signed coefficient identity for a fixed cofactor forces the other
factor onto a single line. Prime norms force primitive coordinates.
Only the integer implications of the coefficient identity are proved here.
-/

namespace PrimeLight.AngleLock

def norm (a b : Int) : Nat := a.natAbs * a.natAbs + 3 * (b.natAbs * b.natAbs)

def Prime (p : Nat) : Prop := 2 ≤ p ∧ ∀ m : Nat, m ∣ p → m = 1 ∨ m = p

def Primitive (a b : Int) : Prop := Nat.gcd a.natAbs b.natAbs = 1

def Fits (u v t a b : Int) : Prop := 2*a*t = 2*(a*u-3*b*v)

theorem cast_norm (a b : Int) : (norm a b : Int) = a*a + 3*(b*b) := by
  unfold norm
  rw [Int.natCast_add, Int.natCast_mul 3, Int.natAbs_mul_self, Int.natAbs_mul_self]
  rfl

private theorem slope {a b u v t : Int} (h : Fits u v t a b) :
    a*(u-t) = b*(3*v) := by
  unfold Fits at h
  rw [Int.mul_assoc] at h
  rw [Int.mul_sub, Int.mul_left_comm b 3 v, ← Int.mul_assoc 3 b v]
  omega

theorem collinear {a b c d u v t : Int} (hv : v ≠ 0)
    (h : Fits u v t a b) (k : Fits u v t c d) : a*d = b*c := by
  apply Int.eq_of_mul_eq_mul_right (Int.mul_ne_zero (by decide : (3 : Int) ≠ 0) hv)
  rw [Int.mul_assoc, ← slope k, Int.mul_left_comm a c, slope h, ← Int.mul_assoc,
      Int.mul_comm c b]

theorem primitive_of_prime {a b : Int} (h : Prime (norm a b)) : Primitive a b := by
  let g := Nat.gcd a.natAbs b.natAbs
  have da : g ∣ a.natAbs := Nat.gcd_dvd_left _ _
  have db : g ∣ b.natAbs := Nat.gcd_dvd_right _ _
  have ds : g*g ∣ norm a b :=
    Nat.dvd_add (Nat.mul_dvd_mul da da) (Nat.dvd_trans
      (Nat.mul_dvd_mul db db) (Nat.dvd_mul_left _ _))
  have dg : g ∣ norm a b := Nat.dvd_trans (Nat.dvd_mul_right g g) ds
  rcases h.2 g dg with one | eq
  · exact one
  · have hg := h.1
    rw [← eq] at ds hg
    have pos := Nat.lt_of_lt_of_le (by decide : 0 < 2) hg
    have lo := Nat.mul_lt_mul_of_pos_right (Nat.lt_of_succ_le hg) pos
    rw [Nat.one_mul] at lo
    exact False.elim ((Nat.not_le_of_lt lo) (Nat.le_of_dvd pos ds))

private theorem abs_first {a b c d : Int} (p : Primitive a b) (q : Primitive c d)
    (h : a*d = b*c) : a.natAbs = c.natAbs := by
  unfold Primitive at p q
  have ha := congrArg Int.natAbs h
  rw [Int.natAbs_mul, Int.natAbs_mul] at ha
  calc
    a.natAbs = Nat.gcd (a.natAbs*c.natAbs) (a.natAbs*d.natAbs) := by
      rw [Nat.gcd_mul_left, q, Nat.mul_one]
    _ = c.natAbs := by rw [ha, Nat.gcd_mul_right, p, Nat.one_mul]

theorem same_norm {a b c d u v t : Int} (hv : v ≠ 0)
    (h : Fits u v t a b) (k : Fits u v t c d)
    (p : Prime (norm a b)) (q : Prime (norm c d)) : norm a b = norm c d := by
  have first := primitive_of_prime p
  have second := primitive_of_prime q
  have det := collinear hv h k
  have fst := abs_first first second det
  have snd := abs_first (a:=b) (b:=a) (c:=d) (d:=c)
    (by unfold Primitive; rw [Nat.gcd_comm]; exact first)
    (by unfold Primitive; rw [Nat.gcd_comm]; exact second) det.symm
  unfold norm
  rw [fst, snd]

theorem unique {a b c d u v t : Int} (hv : v ≠ 0)
    (h : Fits u v t a b) (k : Fits u v t c d)
    (p : Primitive a b) (q : Primitive c d) (ha : a%3 = 1) (hc : c%3 = 1) :
    a = c ∧ b = d := by
  have det := collinear hv h k
  have fst := abs_first p q det
  have eq : a = c := by
    rcases Int.natAbs_eq a with h₁|h₁ <;> rcases Int.natAbs_eq c with h₂|h₂ <;> omega
  subst c
  rw [Int.mul_comm b a] at det
  exact ⟨rfl, Int.eq_of_mul_eq_mul_left (by omega : a ≠ 0) det.symm⟩

theorem unique_of_prime {a b c d u v t : Int} (hv : v ≠ 0)
    (h : Fits u v t a b) (k : Fits u v t c d)
    (p : Prime (norm a b)) (q : Prime (norm c d)) (ha : a%3 = 1) (hc : c%3 = 1) :
    a = c ∧ b = d :=
  unique hv h k (primitive_of_prime p) (primitive_of_prime q) ha hc


/-- A nonunit cofactor of a primitive product cannot lie on the real axis. -/
theorem off_axis {a b u v : Int}
    (hp : Primitive (a*u-3*b*v) (a*v+b*u)) (hn : 1 < norm u v) : v ≠ 0 := by
  intro axis
  subst v
  unfold Primitive at hp
  simp only [Int.mul_zero, Int.sub_zero, Int.zero_add, Int.natAbs_mul,
    Nat.gcd_mul_right] at hp
  have unit := Nat.eq_one_of_dvd_one (hp ▸ Nat.dvd_mul_left u.natAbs
    (Nat.gcd a.natAbs b.natAbs) : u.natAbs ∣ 1)
  simp [norm, unit] at hn

#print axioms off_axis
#print axioms collinear
#print axioms same_norm
#print axioms unique
#print axioms unique_of_prime
end PrimeLight.AngleLock
