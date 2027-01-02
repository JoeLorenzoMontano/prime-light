import AllTen

namespace PrimeLight.Extension
open PrimeLight.Eighteen PrimeLight.AllTen

def parseSeed (line : String) : Option Seed := do
  let [h,a,b,c,d] := line.splitOn " " | none
  let s : Seed := ⟨← a.toInt?, ← b.toInt?, ← c.toInt?, ← d.toInt?⟩
  if (← h.toNat?) == scaleNorm s then some s else none

def decode (text : String) : List Seed :=
  (text.splitOn "\n").filterMap parseSeed

def testTen (s : Seed) : Bool :=
  decide ((readings s 2).length = 10 ∧ (scaleNorm s :: readings s 2).Nodup) &&
  (readings s 2).all test

theorem ten_ok (s : Seed) (chk : testTen s) :
    (readings s 2).length = 10 ∧ (scaleNorm s :: readings s 2).Nodup ∧
    ∀ n ∈ readings s 2, 7 < n ∧ Prime n := by
  simp only [testTen, Bool.and_eq_true, decide_eq_true_eq] at chk
  refine ⟨chk.1.1, chk.1.2, ?_⟩
  intro n hn
  have ht := List.all_eq_true.mp chk.2 n hn
  simp only [test, Bool.and_eq_true, decide_eq_true_eq] at ht
  exact ⟨ht.1, prime_of_fast ht.2⟩

end PrimeLight.Extension
