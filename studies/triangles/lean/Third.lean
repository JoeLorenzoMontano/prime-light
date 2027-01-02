import AllTen
/- Certify the positive examples from the third-stretch search.
   No completeness, stochastic or minimality claim. Native evaluation required. -/
namespace PrimeLight.Third
open PrimeLight.AllTen PrimeLight.Eighteen

def readings14 (s : Seed) : List Nat :=
  readings s 2 ++ ([-3,-1,1,3] : List Int).map (value s 125)

def bounds (s : Seed) : Prop :=
  box s 663936 ∧ (3360 < s.a.natAbs ∨ 3360 < s.b.natAbs) ∧
  scaleNorm s ≤ 50000 ∧ scaleNorm s % 6 = 1 ∧
  (readings14 s).length = 14 ∧ (scaleNorm s :: readings14 s).Nodup

instance (s : Seed) : Decidable (bounds s) := by unfold bounds; infer_instance

def valid (s : Seed) : Prop :=
  bounds s ∧ ∀ n ∈ scaleNorm s :: readings14 s, 7 < n ∧ Prime n

def checkRow (s : Seed) : Bool :=
  decide (bounds s) && (scaleNorm s :: readings14 s).all test

def parse (line : String) : Option Seed := do
  let [h,a,b,c,d] := line.splitOn " " | none
  let s : Seed := ⟨← a.toInt?, ← b.toInt?, ← c.toInt?, ← d.toInt?⟩
  if (← h.toNat?) == scaleNorm s then some s else none

def data : List Seed :=
  ((include_str "../bridge/fives/third.txt").splitOn "\n").filterMap parse

theorem allChecks : data.all checkRow = true := by native_decide

theorem certified_rows (s : Seed) (h : s ∈ data) : valid s := by
  have good := List.all_eq_true.mp allChecks s h
  simp only [checkRow, Bool.and_eq_true, decide_eq_true_eq] at good
  refine ⟨good.1, ?_⟩
  intro n hn
  have ht := List.all_eq_true.mp good.2 n hn
  simp only [test, Bool.and_eq_true, decide_eq_true_eq] at ht
  exact ⟨ht.1, prime_of_fast ht.2⟩

theorem size_check : data.length = 21 ∧ (data.map scaleNorm).eraseDups.length = 21 ∧
    (data.filter (fun s => decide (10000 < scaleNorm s))).length = 16 := by native_decide

#print axioms certified_rows
#print axioms size_check
end PrimeLight.Third
