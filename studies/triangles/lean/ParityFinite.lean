import Std

/-!
A separate finite test. Compute both grid statistics by listing coordinates in
a square, and compare with the divisor definition of prime. The calculation
uses native_decide. No representation-theorem input is assumed for this test.
-/
namespace PrimeLight.ParityFinite

abbrev Point := Nat × Nat
def norm (p : Point) : Nat := p.1^2 + 3*p.2^2

def points : List Point :=
  (List.range 101).flatMap fun x => (List.range 101).map fun y => (x,y)

def canonical (x : Nat) : Int := if x%3=1 then (x : Int) else -(x : Int)

def passes (p : Point) : Bool :=
  let shell := points.filter fun q => norm q == norm p
  let primitive := shell.filter fun q => q.1>0 && q.2>0 && Nat.gcd q.1 q.2 == 1
  let signed := (shell.map fun q => (if q.2==0 then 1 else 2)*canonical q.1).sum
  primitive.length % 2 == 1 && signed == 2*canonical p.1

def prime (n : Nat) : Prop := 2 ≤ n ∧ ∀ d : Nat, d ∣ n → d=1 ∨ d=n

def test (n : Nat) : Bool :=
  decide (2 ≤ n) && (List.range (n+1)).all fun d =>
    decide (d ∣ n → d=1 ∨ d=n)

theorem test_iff (n : Nat) : test n = true ↔ prime n := by
  simp only [test, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true,
    List.mem_range, prime]
  constructor
  · rintro ⟨lo,h⟩
    exact ⟨lo, fun d hd => h d (Nat.lt_succ_of_le (Nat.le_of_dvd (by omega) hd)) hd⟩
  · rintro ⟨lo,h⟩
    exact ⟨lo, fun d _ => h d⟩

def eligible (n : Nat) : Bool := decide (1<n ∧ n≤10000 ∧ n%6=1)

theorem check : (points.all fun p => !(eligible (norm p)) ||
    (passes p == test (norm p))) = true := by native_decide

theorem in_square (p : Point) (hi : norm p ≤ 10000) : p ∈ points := by
  obtain ⟨x,y⟩ := p
  simp only [norm, Nat.pow_two] at hi
  have bound (v : Nat) (h : v*v ≤ 10000) : v < 101 := by
    by_cases hv : 101 ≤ v
    · have := Nat.mul_le_mul hv hv
      omega
    · omega
  refine List.mem_flatMap.mpr ⟨x,List.mem_range.mpr (bound x (by omega)),?_⟩
  exact List.mem_map.mpr ⟨y,List.mem_range.mpr (bound y (by omega)),rfl⟩

theorem through_10000 (p : Point) (lo : 1 < norm p)
    (hi : norm p ≤ 10000) (md : norm p % 6 = 1) :
    passes p = true ↔ prime (norm p) := by
  have seen := List.all_eq_true.mp check p (in_square p hi)
  have yes : eligible (norm p) = true := decide_eq_true ⟨lo,hi,md⟩
  simp only [yes, Bool.not_true, Bool.false_or, beq_iff_eq] at seen
  rw [seen, test_iff]

#print axioms test_iff
#print axioms through_10000
end PrimeLight.ParityFinite
