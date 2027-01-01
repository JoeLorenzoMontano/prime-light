import Std

/-!
Which triangular-wave quartets have balanced period-3 and period-81 signs?
This file verifies the arithmetic of each contributing quartet only.
-/

namespace PrimeLight.ThreeModes

def tri (k : Nat) : Nat := k * (k + 1) / 2

/-- Indicator of divisibility of the odd coordinate by three. -/
def marked (k : Nat) : Nat := if (2*k+1) % 3 = 0 then 1 else 0

def count (a b c d : Nat) : Nat := marked a + marked b + marked c + marked d

def Quartet (a b c d j m : Nat) : Prop :=
  tri a + tri b + tri c + tri d = j ∧ m = 2*j+1

theorem twice_tri (k : Nat) : 2*tri k = k*(k+1) := by
  have h := Nat.mul_mod k (k+1) 2
  have hadd := Nat.add_mod k 1 2
  have cases : k%2 = 0 ∨ k%2 = 1 := by omega
  unfold tri
  rcases cases with e | e <;> rw [e] at h hadd <;> rw [hadd] at h <;>
    change k*(k+1)%2 = 0 at h <;> omega

theorem tri_mod (k : Nat) : tri k % 3 = marked k := by
  have h := Nat.mul_mod k (k+1) 3
  have hadd := Nat.add_mod k 1 3
  have cases : k%3 = 0 ∨ k%3 = 1 ∨ k%3 = 2 := by omega
  have he := twice_tri k
  unfold tri at he
  unfold tri marked
  rcases cases with e | e | e <;> rw [e] at h hadd <;> rw [hadd] at h
  · change k*(k+1)%3 = 0 at h
    split <;> omega
  · change k*(k+1)%3 = 2 at h
    split <;> omega
  · change k*(k+1)%3 = 0 at h
    split <;> omega

theorem mark_bound (k : Nat) : marked k ≤ 1 := by
  unfold marked
  split <;> omega

theorem two_marks {a b c d j m : Nat} (h : Quartet a b c d j m) (hm : m%3 = 2) :
    count a b c d = 2 := by
  obtain ⟨hs, ht⟩ := h
  unfold count
  rw [← tri_mod, ← tri_mod, ← tri_mod, ← tri_mod]
  have ha := mark_bound a
  have hb := mark_bound b
  have hc := mark_bound c
  have hd := mark_bound d
  rw [← tri_mod] at ha hb hc hd
  omega

theorem zero_or_three_marks {a b c d j m : Nat} (h : Quartet a b c d j m) (hm : m%3 = 1) :
    count a b c d = 0 ∨ count a b c d = 3 := by
  obtain ⟨hs, ht⟩ := h
  unfold count
  rw [← tri_mod, ← tri_mod, ← tri_mod, ← tri_mod]
  have ha := mark_bound a
  have hb := mark_bound b
  have hc := mark_bound c
  have hd := mark_bound d
  rw [← tri_mod] at ha hb hc hd
  omega

theorem odd_square (k : Nat) : (2*k+1)^2 = 8*tri k + 1 := by
  have h := twice_tri k
  rw [Nat.mul_add, Nat.mul_one] at h
  rw [Nat.pow_two, Nat.add_mul, Nat.one_mul, Nat.mul_add, Nat.mul_one]
  have e : 2*k*(2*k) = 4*(k*k) := by
    rw [Nat.mul_mul_mul_comm]
  omega

/-- This natural-number subtraction is exact on every contributing mode. -/
def residual (m k : Nat) : Nat := 4*m - (2*k+1)^2

def sign3 (m k : Nat) : Int :=
  if residual m k % 3 = 1 then 1 else -1

def sign81 (m k : Nat) : Int :=
  if residual m k % 3 = 1 ∨ residual m k % 27 = 18 ∨ residual m k % 81 = 0
  then 1 else -1

theorem residual_cases {m k : Nat} (bound : 2*tri k + 1 ≤ m) (hm : m%3 = 2) :
    residual m k % 3 = 1 + marked k := by
  unfold residual
  rw [odd_square]
  have h := tri_mod k
  have b := mark_bound k
  omega

theorem sign3_value {m k : Nat} (bound : 2*tri k + 1 ≤ m) (hm : m%3 = 2) :
    sign3 m k = 1 - 2*(marked k : Int) := by
  have h := residual_cases bound hm
  have b := mark_bound k
  unfold sign3
  split <;> omega

theorem sign81_eq_sign3 {m k : Nat} (bound : 2*tri k + 1 ≤ m) (hm : m%3 = 2) :
    sign81 m k = sign3 m k := by
  have h := residual_cases bound hm
  have hne : residual m k % 3 ≠ 0 := by omega
  have h27 : residual m k % 27 ≠ 18 := by
    intro e
    apply hne
    rw [← Nat.mod_mod_of_dvd (residual m k) (by decide : 3 ∣ 27), e]
  have h81 : residual m k % 81 ≠ 0 := by
    intro e
    apply hne
    rw [← Nat.mod_mod_of_dvd (residual m k) (by decide : 3 ∣ 81), e]
  simp [sign81, sign3, h27, h81]

def sumSigns (s : Nat → Nat → Int) (m a b c d : Nat) : Int :=
  s m a + s m b + s m c + s m d

theorem mode_bounds {a b c d j m : Nat} (h : Quartet a b c d j m) :
    2*tri a + 1 ≤ m ∧ 2*tri b + 1 ≤ m ∧ 2*tri c + 1 ≤ m ∧ 2*tri d + 1 ≤ m := by
  obtain ⟨hs, ht⟩ := h
  omega

theorem balanced_arithmetic (a b c d : Nat) (h : a+b+c+d = 2) :
    (1-2*(a : Int)) + (1-2*(b : Int)) + (1-2*(c : Int)) + (1-2*(d : Int)) = 0 := by
  omega

theorem balanced3 {a b c d j m : Nat} (h : Quartet a b c d j m) (hm : m%3 = 2) :
    sumSigns sign3 m a b c d = 0 := by
  obtain ⟨ha, hb, hc, hd⟩ := mode_bounds h
  unfold sumSigns
  rw [sign3_value ha hm, sign3_value hb hm, sign3_value hc hm, sign3_value hd hm]
  exact balanced_arithmetic _ _ _ _ (two_marks h hm)

theorem balanced81 {a b c d j m : Nat} (h : Quartet a b c d j m) (hm : m%3 = 2) :
    sumSigns sign81 m a b c d = 0 := by
  obtain ⟨ha, hb, hc, hd⟩ := mode_bounds h
  unfold sumSigns
  rw [sign81_eq_sign3 ha hm, sign81_eq_sign3 hb hm,
      sign81_eq_sign3 hc hm, sign81_eq_sign3 hd hm]
  exact balanced3 h hm

#print axioms two_marks
#print axioms zero_or_three_marks
#print axioms balanced3
#print axioms balanced81

end PrimeLight.ThreeModes
