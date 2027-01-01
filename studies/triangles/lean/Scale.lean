import Std

/-!
A segment of seven shortest steps. The two endpoints are scaled by 7
in coordinates, hence by 49 in squared norms. At 13, the endpoint norms
before and after scaling have the same divisibility. This file checks the
joint residue test for the smaller pair and all six intermediate norms.
It also checks contraction of coordinates given the two projections.
-/

namespace PrimeLight.Scale

/-- A shortest displacement (3u,v) in integer grid coordinates. -/
def step (u v : Int) : Prop :=
  (u = 0 ∧ (v = 2 ∨ v = -2)) ∨
  ((u = 1 ∨ u = -1) ∧ (v = 1 ∨ v = -1))

theorem contract {x y u v : Int} (hw : step u v)
    (ha : (x*u + y*v)%7 = 0) (hb : (x*v - 3*y*u)%7 = 0) :
    7 ∣ x ∧ 7 ∣ y := by
  rcases hw with ⟨rfl, rfl | rfl⟩ | ⟨rfl | rfl, rfl | rfl⟩ <;>
    simp only [Int.mul_zero, Int.mul_one, Int.mul_neg] at ha hb <;> omega

def numerator (t c : Int) : Int := 49*t^2 + 3*c^2

def joint (t d : Int) : Bool :=
  (List.range 8).all fun i =>
    numerator t (7*(d-2) + 4*(i:Int)) % 13 != 0

private theorem sq (s : Int) :
    s^2 % 13 = (s % 13)^2 % 13 := by
  simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
  exact (Int.mul_emod s s 13).trans
    (by rw [Int.mul_emod (s%13) (s%13) 13, Int.emod_emod])

private theorem reduce (t c : Int) :
    numerator t c % 13 = numerator (t%13) (c%13) % 13 := by
  unfold numerator
  rw [Int.add_emod, Int.add_emod (49*(t%13)^2), Int.mul_emod 49,
    Int.mul_emod 49 ((t%13)^2), Int.mul_emod 3, Int.mul_emod 3 ((c%13)^2),
    sq t, sq c]

theorem periodic (t d : Int) : joint t d = joint (t%13) (d%13) := by
  have aux (i : Int) :
      numerator t (7*(d-2) + 4*i) % 13 =
      numerator (t%13) (7*(d%13-2) + 4*i) % 13 := by
    rw [reduce t, reduce (t%13) (7*(d%13-2) + 4*i), Int.emod_emod,
      show (7*(d-2)+4*i)%13 = (7*(d%13-2)+4*i)%13 by omega]
  unfold joint
  simp only [aux]

def counts : List Nat :=
  (List.range 13).map fun (d : Nat) =>
    ((List.range 13).filter fun (t : Nat) => joint t d).length

set_option maxRecDepth 16000
set_option maxHeartbeats 2500000

theorem table13 : counts = [5,2,0,1,4,3,0,0,3,4,1,0,2] := by decide

#print axioms contract
#print axioms periodic
#print axioms table13

end PrimeLight.Scale
