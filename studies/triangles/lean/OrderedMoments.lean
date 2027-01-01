import Std

/-!
Finite, weighted second-moment estimate over abstract ordered arithmetic.
Uses only the explicit properties in Laws, all valid over the real numbers.
No assumptions about primes, logarithms or asymptotics are formalized here.
-/
namespace PrimeLight.OrderedMoments

variable {R : Type} [Zero R] [Add R] [Mul R] [LE R]

class Laws (R : Type) [Zero R] [Add R] [Mul R] [LE R] : Prop where
  aAssoc : Std.Associative (α := R) (· + ·)
  aComm : Std.Commutative (α := R) (· + ·)
  mAssoc : Std.Associative (α := R) (· * ·)
  mComm : Std.Commutative (α := R) (· * ·)
  add_zero (a : R) : a + 0 = a
  zero_add (a : R) : 0 + a = a
  mul_zero (a : R) : a * 0 = 0
  mul_add (a b c : R) : a * (b+c) = a*b+a*c
  add_mul (a b c : R) : (a+b)*c = a*c+b*c
  reflex (a : R) : a ≤ a
  chain {a b c : R} : a ≤ b → b ≤ c → a ≤ c
  compare (a b : R) : a ≤ b ∨ b ≤ a
  gap {a b d : R} : a+d ≤ b → ∃ t : R, d ≤ t ∧ b = a+t
  plus {a b c d : R} : a ≤ b → c ≤ d → a+c ≤ b+d
  cancel {a b c : R} : a+c ≤ b+c → a ≤ b
  times {a b c : R} : a ≤ b → 0 ≤ c → c*a ≤ c*b
  product {a b : R} : 0 ≤ a → 0 ≤ b → 0 ≤ a*b

open Laws
attribute [local instance] Laws.aAssoc Laws.aComm Laws.mAssoc Laws.mComm
variable [Laws R]

private theorem eq_le {a b : R} (h : a=b) : a ≤ b := h ▸ reflex a

private theorem sq {x y d : R} (hd : 0 ≤ d) (h : x+d ≤ y) :
    d*d + (x+x)*y ≤ x*x + y*y := by
  obtain ⟨t,dt,rfl⟩ := gap h
  have ht := chain hd dt
  have e : d*t = t*d := by ac_rfl
  have hsq : d*d ≤ t*t := chain (times dt hd) (e.symm ▸ times dt ht)
  apply chain (plus hsq (reflex ((x+x)*(x+t))))
  apply eq_le
  simp only [mul_add, add_mul]
  ac_rfl

private theorem either_sq {x y d : R} (hd : 0 ≤ d) (h : x+d ≤ y ∨ y+d ≤ x) :
    d*d + (x+x)*y ≤ x*x + y*y := by
  rcases h with h|h
  · exact sq hd h
  · have e : (x+x)*y = (y+y)*x := by simp only [add_mul]; ac_rfl
    have f : x*x+y*y=y*y+x*x := by ac_rfl
    rw [e,f]
    exact sq hd h

private theorem weighted {x y d w q : R} (hd : 0 ≤ d) (hw : 0 ≤ w)
    (h : x+d ≤ y ∨ y+d ≤ x) (hq : q ≤ w) :
    q*(d*d) + (x+x)*(w*y) ≤ w*y*y+x*x*w := by
  have left : q*(d*d) = d*d*q := by ac_rfl
  rw [left]
  apply chain (plus (times hq (product hd hd)) (reflex ((x+x)*(w*y))))
  have mid : d*d*w + (x+x)*(w*y) = w*(d*d+(x+x)*y) := by
    rw [mul_add]; ac_rfl
  rw [mid]
  apply chain (times (either_sq hd h) hw)
  apply eq_le
  rw [mul_add]
  ac_rfl

structure Entry (R : Type) [Zero R] [LE R] where
  w : R
  y : R
  nonneg : 0 ≤ w

def total (f : Entry R → R) : List (Entry R) → R
  | [] => 0
  | u :: xs => f u + total f xs

def multiple (a : R) : Nat → R
  | 0 => 0
  | n+1 => a + multiple a n

def mass := total (R:=R) Entry.w
def first := total (R:=R) (fun u => u.w*u.y)
def second := total (R:=R) (fun u => u.w*u.y*u.y)

variable [DecidableRel (α := R) (· ≤ ·)]
def exceptional (m q d : R) (u : Entry R) : Bool :=
  decide (q ≤ u.w ∧ (m+d ≤ u.y ∨ u.y+d ≤ m))

theorem lower (xs : List (Entry R)) (m q d : R) (hd : 0 ≤ d) :
    multiple (q*(d*d)) (xs.filter (exceptional m q d)).length +
       (m+m)*first xs ≤ second xs + (m*m)*mass xs := by
  induction xs with
  | nil => simp [multiple, mass, first, second, total, mul_zero, add_zero, reflex]
  | cons u xs ih =>
    have aux (v : R) (hv : v + (m+m)*(u.w*u.y) ≤ u.w*u.y*u.y + m*m*u.w) :
        v + multiple (q*(d*d)) (xs.filter (exceptional m q d)).length +
           (m+m)*first (u::xs) ≤ second (u::xs) + m*m*mass (u::xs) := by
      have hh := plus hv ih
      simp only [mass, first, second, total, mul_add] at hh ⊢
      exact chain (eq_le (by ac_rfl)) (chain hh (eq_le (by ac_rfl)))
    rw [List.filter_cons]
    split
    · rename_i h
      simp only [exceptional, decide_eq_true_eq] at h
      exact aux _ (weighted hd u.nonneg h.2 h.1)
    · have ho : m+0 ≤ u.y ∨ u.y+0 ≤ m := by
        rw [add_zero,add_zero]; exact compare _ _
      have hw := weighted (reflex 0) u.nonneg ho u.nonneg
      rw [mul_zero,mul_zero] at hw
      have hh := aux _ hw
      rwa [zero_add] at hh

/-- For a finite list of nonnegative weights and arbitrary scores, assume
the one-sided moment bounds with common main terms A, A*m and A*m*m.
Each entry of weight at least q with score at distance at least d from m
contributes q*d*d to the left. The count includes multiplicities. -/
theorem exceptional_bound (xs : List (Entry R)) (A m e₀ e₁ e₂ q d : R)
    (hm : 0 ≤ m) (hd : 0 ≤ d)
    (h₀ : mass xs ≤ A + e₀)
    (h₁ : A * m ≤ first xs + e₁)
    (h₂ : second xs ≤ A * m * m + e₂) :
    multiple (q*(d*d)) (xs.filter (exceptional m q d)).length ≤
       e₂ + (m+m)*e₁ + (m*m)*e₀ := by
  have up := plus h₂ (times h₀ (product hm hm))
  have hp := chain (lower xs m q d hd) up
  have nn : 0 ≤ m+m := by
    have tmp := plus hm hm
    rwa [add_zero] at tmp
  have lo := times h₁ nn
  rw [mul_add] at lo
  apply cancel (c := (m+m)*(A*m))
  apply chain (plus (reflex _) lo)
  have hc := plus hp (reflex ((m+m)*e₁))
  apply chain (eq_le (by ac_rfl)) (chain hc (eq_le ?_))
  simp only [mul_add, add_mul]
  ac_rfl

#print axioms exceptional_bound

end PrimeLight.OrderedMoments

open PrimeLight.OrderedMoments

example : Laws Int where
  aAssoc := ⟨Int.add_assoc⟩
  aComm := ⟨Int.add_comm⟩
  mAssoc := ⟨Int.mul_assoc⟩
  mComm := ⟨Int.mul_comm⟩
  add_zero := Int.add_zero
  zero_add := Int.zero_add
  mul_zero := Int.mul_zero
  mul_add := Int.mul_add
  add_mul := Int.add_mul
  reflex := Int.le_refl
  chain := Int.le_trans
  compare := Int.le_total
  gap := by
    intro a b d h
    exact ⟨b-a, by omega, by omega⟩
  plus := Int.add_le_add
  cancel := Int.le_of_add_le_add_right
  times := Int.mul_le_mul_of_nonneg_left
  product := Int.mul_nonneg
