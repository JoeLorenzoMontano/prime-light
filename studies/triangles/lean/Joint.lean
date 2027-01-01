import Std

/-!
The two parent norms and the interior norms of their fivefold and sevenfold
expansions. These are checks of integer formulas and residue tables.
The coordinates and wave identities used by the model are assumed.
Primality of the example is checked separately in verify_joint.py.
-/
namespace PrimeLight.Joint

/-- The norm at position i has the formula m²p + 6mi(d−2) + 12i². -/
def norm (m i p d : Int) : Int :=
  m^2*p + 6*m*i*(d-2) + 12*i^2

theorem double (p d : Int) : norm 2 1 p d = 4*(p+3*d-3) := by
  unfold norm
  omega

theorem triple (p d : Int) : 3 ∣ norm 3 1 p d := by
  unfold norm
  omega

/-- Horizontal coordinates in scale 5 are negated for the sign convention
A ≡ 1 modulo 3. Interior i of scale 5 pairs with i+1 of scale 7. -/
theorem wave_sum (a u i : Int) :
    -2*(5*a+3*u*i) + 2*(7*a+3*u*(i+1)) = 2*a + 2*(a+3*u) := by
  rw [Int.mul_add (3*u), Int.mul_one]
  omega

/-- Four times the norm in the parameter t. -/
def form (m i t d : Int) : Int := (m*t)^2 + 3*(m*(d-2)+4*i)^2

def positions : List (Int × Int) :=
  [(1,0),(1,1),(5,1),(5,2),(5,3),(5,4),
   (7,1),(7,2),(7,3),(7,4),(7,5),(7,6)]

def passes (p t d : Int) : Bool :=
  positions.all fun (m,i) => form m i t d % p != 0

private theorem sq {x y p : Int} (h : x%p = y%p) : x^2%p = y^2%p := by
  simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
  rw [Int.mul_emod, Int.mul_emod y, h]

private theorem reduce (p m i t d : Int) :
    form m i (t%p) (d%p) % p = form m i t d % p := by
  have ht : (m*(t%p))%p = (m*t)%p := by
    rw [Int.mul_emod, Int.mul_emod m t, Int.emod_emod]
  have hd : (m*(d%p-2)+4*i)%p = (m*(d-2)+4*i)%p := by
    rw [Int.add_emod, Int.add_emod (m*(d-2)), Int.mul_emod,
      Int.mul_emod m (d-2), Int.emod_sub_emod]
  unfold form
  rw [Int.add_emod, Int.add_emod ((m*t)^2), Int.mul_emod 3,
    Int.mul_emod 3 ((m*(d-2)+4*i)^2), sq ht, sq hd]

theorem periodic (p t d : Int) : passes p (t%p) (d%p) = passes p t d := by
  unfold passes
  simp only [reduce]

def counts (p : Nat) : List Nat :=
  (List.range p).map fun (d : Nat) =>
    ((List.range p).filter fun (t : Nat) => passes p t d).length

set_option maxRecDepth 16000
set_option maxHeartbeats 5000000

theorem table7 : counts 7 = [1,0,0,0,0,0,0] := by decide
theorem table13 : counts 13 = [3,0,0,0,2,1,0,0,1,2,0,0,0] := by decide
theorem table19 : counts 19 = [7,1,0,6,2,0,5,3,0,4,4,0,3,5,0,2,6,0,1] := by decide

theorem example_norms :
    (positions.map fun (m,i) => form m i 9724043 5067699) =
    ([42900417729319,42900448135513,
      1072510595263897,1072510747294843,1072510899325813,1072511051356807,
      2102120681579917,2102120894423227,2102121107266561,
      2102121320109919,2102121532953301,2102121745796707] : List Int).map
        (fun n => 4*n) := by decide

#print axioms double
#print axioms triple
#print axioms wave_sum
#print axioms periodic
#print axioms table7
#print axioms table13
#print axioms table19
#print axioms example_norms

end PrimeLight.Joint
