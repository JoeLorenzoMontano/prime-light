import Std

/-!
The finite residue checks for the two signed grid channels. A direction and
its reverse describe the same parent edge, so we choose three representatives.
All coordinates below are integer residues. The tests concern eligibility and
local obstructions only. They do not assert any primality or spectral result.
-/
namespace PrimeLight.Channel

set_option maxRecDepth 10000
set_option maxHeartbeats 3500000

def steps : List (Int × Int) := [(0,2),(3,1),(3,-1)]

def norm (a b : Int) := a*a + 3*(b*b)

/-- Number of pairs (step, interior index) that could have produced (a,b). -/
def hits (m : Nat) (a b : Int) : Nat :=
  (steps.map fun (x,y) =>
    ((List.range (m-1)).filter fun j : Nat =>
      (a-(j+1 : Int)*x)%m == 0 && (b-(j+1 : Int)*y)%m == 0).length).sum

def mark5 (n : Int) : Bool := [2,3].contains (n%5)
def mark7 (n : Int) : Bool := [3,5,6].contains (n%7)

/-- Both implications of the norm criterion, including uniqueness. -/
theorem five : ∀ a b : Fin 5,
    hits 5 a.val b.val = if mark5 (norm a.val b.val) then 1 else 0 := by decide

theorem seven : ∀ a b : Fin 7,
    hits 7 a.val b.val = if mark7 (norm a.val b.val) then 1 else 0 := by decide

/-- Interior positions in order, reduced modulo q. -/
def row (m : Nat) (q a b x y : Int) : List Int :=
  (List.range (m-1)).map fun j : Nat =>
    norm (m*a+(j+1 : Int)*x) (m*b+(j+1 : Int)*y) % q

/-- Avoid q at both parents and throughout the interior. -/
def clear (m : Nat) (q a b x y : Int) : Bool :=
  norm a b % q != 0 && norm (a+x) (b+y) % q != 0 &&
    !(row m q a b x y).contains 0

theorem ownFive : ∀ a b : Fin 5,
    (steps.all fun (x,y) => row 5 5 a.val b.val x y == [2,3,3,2]) = true := by decide

theorem ownSeven : ∀ a b : Fin 7,
    (steps.all fun (x,y) =>
      row 7 7 a.val b.val x y == [5,6,3,3,6,5]) = true := by decide

/-- Passing the seven-screen is equivalent to centering, and fixes the
four residues, each of which passes the sevenfold dot test. -/
def testFive (a b x y : Int) : Bool :=
  let ok := clear 5 7 a b x y
  let centered := (2*a+x)%7 == 0 && (2*b+y)%7 == 0
  (ok == centered) && (!ok || row 5 7 a b x y == [6,3,3,6])

theorem fiveAtSeven : ∀ a b : Fin 7,
    (steps.all fun (x,y) => testFive a.val b.val x y) = true := by decide

/-- Combine the 5 and 7 residues with the norm restriction modulo 6. -/
theorem combine (n : Int) (h : n%6 = 1) :
    ((n%5 = 2 ∧ n%7 = 6) ↔ n%210 = 97) ∧
    ((n%5 = 3 ∧ n%7 = 3) ↔ n%210 = 73) := by omega

/-- Passing the five-screen is equivalent to nonzero determinant modulo 5.
Among the first five positions exactly two pass the fivefold dot test, and
the sixth repeats the first. -/
def testSeven (a b x y : Int) : Bool :=
  let ok := clear 7 5 a b x y
  let r := row 7 5 a b x y
  (ok == ((a*y-b*x)%5 != 0)) && (!ok ||
    (((r.take 5).filter mark5).length == 2 && r[0]? == r[5]? &&
      [2,3].contains (r.filter mark5).length))

theorem sevenAtFive : ∀ a b : Fin 5,
    (steps.all fun (x,y) => testSeven a.val b.val x y) = true := by decide

/-- From any consecutive pair of interior indices i,i+1 in a fivefold
row, some sevenfold interior coefficient 7i+j vanishes modulo 5.
The actual point is then 35X+(7i+j)W with both coordinates divisible by 5. -/
theorem follow :
    ([1,2,3].all fun i : Nat =>
      [1,2,3,4,5,6].any fun j : Nat => (7*i+j)%5 == 0) = true := by decide

#print axioms five
#print axioms seven
#print axioms ownFive
#print axioms ownSeven
#print axioms fiveAtSeven
#print axioms combine
#print axioms sevenAtFive
#print axioms follow

end PrimeLight.Channel
