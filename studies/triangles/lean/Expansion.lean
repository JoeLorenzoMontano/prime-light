import Std

/-!
Sevenfold enlargement of a shortest triangular-grid edge.
If the parent norms are p and q = p+6d, the enlarged norms at positions
i = 0,…,7 can be calculated directly from p,d. Modulo 13 we test whether
a pair of endpoint residues is compatible with the square constraint,
avoids zero at the parents, and avoids zero at all six interior points.
The screen is necessary for primes above 13, not sufficient.
-/

namespace PrimeLight.Expansion


def pos (p d i : Int) := 49*p+42*i*(d-2)+12*i^2

private theorem reorder (a b x y : Int) : (a*x)*(b*y)=a*(b*(x*y)) := by
  rw [Int.mul_assoc, Int.mul_left_comm x b]

/-- Parameterization by the parent square t². -/
theorem deriv (p d t i : Int) (h : 4*p=t^2+3*(d-2)^2) :
    4*pos p d i = (7*t)^2+3*(7*(d-2)+4*i)^2 := by
  unfold pos
  simp only [Int.pow_succ,Int.pow_zero,Int.one_mul,Int.mul_add,Int.add_mul,reorder,
      Int.mul_comm (d-2) i, Int.mul_assoc 42 i] at *
  omega

/-- Reversing the edge and the index gives the same enlarged norm. -/
theorem rev (p d i : Int) : pos (p+6*d) (-d) (7-i) = pos p d i := by
  unfold pos
  simp only [Int.pow_succ,Int.pow_zero,Int.one_mul,Int.sub_eq_add_neg,
    Int.mul_add,Int.add_mul,Int.neg_mul,Int.mul_neg,Int.mul_assoc,
    Int.mul_comm i 2,Int.mul_comm i 7]
  omega

def norm (x y : Int) := x^2+3*y^2

/-- The formula from the two parent norms and the shortest displacement. -/
theorem grid (a b x y d i : Int) (hw : norm x y = 12)
    (hg : norm (a+x) (b+y) = norm a b + 6*d) :
    norm (7*a+i*x) (7*b+i*y) = pos (norm a b) d i := by
  have dot : a*x+3*(b*y) = 3*(d-2) := by
    unfold norm at *
    simp only [Int.pow_succ,Int.pow_zero,Int.one_mul,Int.mul_add,Int.add_mul,
      Int.mul_comm x a, Int.mul_comm y b] at *
    omega
  have hd := congrArg (fun z : Int => i*z) dot
  have hs := congrArg (fun z : Int => i*(i*z)) hw
  unfold norm pos at *
  simp only [Int.pow_succ,Int.pow_zero,Int.one_mul,Int.mul_add,Int.add_mul,
    reorder,Int.mul_assoc 42 i,Int.mul_comm x a,Int.mul_comm y b,
    Int.mul_left_comm i 3, Int.mul_left_comm i 7,Int.mul_comm i 12,
    Int.mul_left_comm i 12] at *
  omega

def square (x : Int) : Bool := [0,1,3,4,9,10,12].contains (x%13)

/-- Nonzero endpoint norms and a square t² = 4p − 3(d−2)² modulo 13. -/
def parent (p d : Int) : Bool :=
  p%13 != 0 && (p+6*d)%13 != 0 && square (4*p-3*(d-2)^2)

def screen (p d : Int) : Bool :=
  (List.range 6).all fun i => pos p d ((i : Int)+1) % 13 != 0

/-- The two residues come from unordered choices a,b in {1,...,5}.
The corresponding enlarged polynomial factors as −(i+a)(i+b) modulo 13. -/
def small (p q : Int) : Bool :=
  let numbers : List Int := [1,2,3,4,5]
  numbers.any fun a => numbers.any fun b =>
    (3*p)%13 == (a*b)%13 && (3*q)%13 == ((6-a)*(6-b))%13

/-- One row per d modulo 13, listing every possible p modulo 13
that passes the endpoint and six-interior tests. -/
def table : List (List Nat) :=
  (List.range 13).map fun (d : Nat) =>
    (List.range 13).filter fun (p : Nat) => parent p d && screen p d

set_option maxRecDepth 20000
set_option maxHeartbeats 3500000

theorem table13 : table =
    [[3,6,7],[5],[],[4],[4,12],[1,10],[],[],[1,5],[2,10],[9],[],[11]] := by decide

private theorem finite : ∀ i j : Fin 13,
    ((parent i.val j.val && screen i.val j.val) =
      small i.val (i.val+6*(j.val : Int))) := by decide


private theorem sq13 (a : Int) : a^2 % 13 = (a%13)^2 % 13 := by
  simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
  exact (Int.mul_emod a a 13).trans
    (by rw [Int.mul_emod (a%13) (a%13) 13, Int.emod_emod])

private theorem periodic (p d : Int) :
    parent p d = parent (p%13) (d%13) ∧
    screen p d = screen (p%13) (d%13) ∧
    small p (p+6*d) = small (p%13) (p%13+6*(d%13)) := by
  have hp := Int.emod_emod p 13
  have hq : (p+6*d)%13 = (p%13+6*(d%13))%13 := by omega
  have hs : (d-2)^2 % 13 = (d%13-2)^2 % 13 := by
    rw [sq13 (d-2), sq13 (d%13-2), show (d-2)%13 = (d%13-2)%13 by omega]
  have hsq : (4*p-3*(d-2)^2)%13 = (4*(p%13)-3*(d%13-2)^2)%13 := by omega
  have hi (i : Int) : pos p d i %13 = pos (p%13) (d%13) i %13 := by
    have z : 42*i*(d-2)%13 = 42*i*(d%13-2)%13 := by
      rw [Int.mul_emod (42*i) (d-2), Int.mul_emod (42*i) (d%13-2),
          show (d-2)%13 = (d%13-2)%13 by omega]
    unfold pos
    omega
  have h1 : 3*p%13 = 3*(p%13)%13 := by omega
  have h2 : 3*(p+6*d)%13 = 3*(p%13+6*(d%13))%13 := by omega
  exact ⟨by unfold parent square; rw [hp,hq,hsq], by unfold screen; simp only [hi],
    by unfold small; simp only [h1,h2]⟩

private theorem residue (p : Int) : ∃ i : Fin 13, (i.val : Int) = p%13 := by
  exact ⟨⟨(p%13).toNat, by omega⟩, Int.toNat_of_nonneg (by omega)⟩

theorem criterion (p d : Int) :
    (parent p d && screen p d) = small p (p+6*d) := by
  obtain ⟨i,hi⟩ := residue p
  obtain ⟨j,hj⟩ := residue d
  obtain ⟨hp,hs,ht⟩ := periodic p d
  rw [hp,hs,ht,←hi,←hj]
  exact finite i j

/-- Exact number of square roots of a residue. -/
def roots (x : Int) : Nat :=
  ((List.range 13).filter fun (t : Nat) => (t : Int)^2%13 == x%13).length

theorem multiplicity (x : Int) :
    roots x = if square x then (if x%13 = 0 then 1 else 2) else 0 := by
  have check : ∀ n : Fin 13, roots n.val =
      if square n.val then (if (n.val : Int)%13 = 0 then 1 else 2) else 0 := by decide
  obtain ⟨n,hn⟩ := residue x
  have hx := check n
  unfold square roots at *
  simp only [hn, Int.emod_emod] at hx
  exact hx

/-- Sum over the 13 gap residues. For a nonzero square there are two
choices of t. For zero there is just one. Here we count distinct (p,d)
classes first and then the same classes weighted by their t multiplicity. -/
def count (requireInterior weight : Bool) : Nat :=
  ((List.range 13).map fun (d : Nat) =>
    ((List.range 13).map fun (p : Nat) =>
      if parent p d && (!requireInterior || screen p d) then
        if weight && (4*(p:Int)-3*((d:Int)-2)^2)%13 != 0 then 2 else 1
      else 0).sum).sum

theorem totals : count false false = 66 ∧ count true false = 15 ∧
    count false true = 121 ∧ count true true = 25 := by decide

#print axioms grid
#print axioms deriv
#print axioms rev
#print axioms table13
#print axioms criterion
#print axioms multiplicity
#print axioms totals

end PrimeLight.Expansion
