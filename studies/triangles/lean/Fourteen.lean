import AllTen

/-!
Check each listed three-stretch witness in the specified scale range and
annulus. A valid file is nonempty and contains no repeated row. Different
starts at the same scale are allowed. No search-completeness claim.
-/
namespace PrimeLight.Fourteen
open PrimeLight.Eighteen PrimeLight.AllTen

def readings14 (s : Seed) : List Nat :=
  readings s 2 ++ ([-3,-1,1,3] : List Int).map (value s 125)

def bounds (s : Seed) : Prop :=
  box s 663936 ∧ (3360 < s.a.natAbs ∨ 3360 < s.b.natAbs) ∧
  50000 < scaleNorm s ∧ scaleNorm s ≤ 250000 ∧ scaleNorm s % 6 = 1 ∧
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

def rowText (s : Seed) : String :=
  s!"{scaleNorm s} {s.a} {s.b} {s.c} {s.d}"

def inputText : String := include_str "../data/hits14.txt"
def data : List Seed := (inputText.splitOn "\n").filterMap parse
def rowTexts := data.map rowText
def canonical := String.intercalate "\n" rowTexts

/-- Round-trip every input row, including h, so that parsing cannot silently
    drop malformed lines. Allow one optional final newline. -/
theorem input_check :
    0 < data.length ∧ rowTexts.Nodup ∧
    (inputText = canonical ∨ inputText = canonical ++ "\n") := by native_decide

theorem allChecks : data.all checkRow = true := by native_decide

theorem certified_rows (s : Seed) (h : s ∈ data) : valid s := by
  have good := List.all_eq_true.mp allChecks s h
  simp only [checkRow, Bool.and_eq_true, decide_eq_true_eq] at good
  refine ⟨good.1, ?_⟩
  intro n hn
  have ht := List.all_eq_true.mp good.2 n hn
  simp only [test, Bool.and_eq_true, decide_eq_true_eq] at ht
  exact ⟨ht.1, prime_of_fast ht.2⟩

#eval ("rows, distinct scales", data.length, (data.map scaleNorm).eraseDups.length)
#print axioms input_check
#print axioms certified_rows
end PrimeLight.Fourteen
