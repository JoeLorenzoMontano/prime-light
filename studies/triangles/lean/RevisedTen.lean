import AllTen

/- Corrected witnesses for the full range. No minimum assertion.
   Native evaluation checks all data against the formula, independent of the search. -/
namespace PrimeLight.Revised
open PrimeLight.Eighteen PrimeLight.AllTen

def radius : Nat := 390866

def SuccessAt (s : Seed) (h : Nat) : Prop :=
  scaleNorm s = h ∧ box s radius ∧ (readings s 2).length = 10 ∧
  (h :: readings s 2).Nodup ∧ ∀ n ∈ readings s 2, 7 < n ∧ Prime n

def parseSeed (line : String) : Option Seed := do
  let [h,a,b,c,d] := line.splitOn " " | none
  let s : Seed := ⟨← a.toInt?, ← b.toInt?, ← c.toInt?, ← d.toInt?⟩
  if (← h.toNat?) == scaleNorm s then some s else none

def data : List Seed :=
  seven :: (((include_str "../bridge/fives/revised/base.txt") ++ "\n" ++
    (include_str "../bridge/fives/revised/fresh.txt")).splitOn "\n").filterMap parseSeed

def checkSeed (s : Seed) : Bool :=
  decide (box s radius ∧ (readings s 2).length = 10 ∧
    (scaleNorm s :: readings s 2).Nodup) && (readings s 2).all test

theorem valid {s : Seed} (ok : checkSeed s) : SuccessAt s (scaleNorm s) := by
  simp only [checkSeed, Bool.and_eq_true, decide_eq_true_eq] at ok
  obtain ⟨⟨b,l,nd⟩,hp⟩ := ok
  refine ⟨rfl,b,l,nd,?_⟩
  intro n hn
  have chk := List.all_eq_true.mp hp n hn
  simp only [test, Bool.and_eq_true, decide_eq_true_eq] at chk
  exact ⟨chk.1,prime_of_fast chk.2⟩

def targets : List Nat :=
  (List.range 50001).filter fun h =>
    decide (2 ≤ h ∧ h % 6 = 1) &&
    !((List.range 225).any fun d => decide (2 ≤ d ∧ d < h ∧ h % d = 0))

theorem included {h : Nat} (lo : 2 ≤ h) (hi : h ≤ 50000)
    (mod6 : h % 6 = 1) (pr : Prime h) : h ∈ targets := by
  apply List.mem_filter.mpr
  refine ⟨List.mem_range.mpr (by omega), ?_⟩
  simp only [Bool.and_eq_true, decide_eq_true_eq, Bool.not_eq_true']
  refine ⟨⟨lo, mod6⟩, ?_⟩
  apply Bool.eq_false_iff.mpr
  intro hbad
  obtain ⟨d, _, hd⟩ := List.any_eq_true.mp hbad
  obtain ⟨hd1, hd2, hd3⟩ := of_decide_eq_true hd
  have he := pr.2 d (Nat.dvd_of_mod_eq_zero hd3)
  omega

theorem covers : data.map scaleNorm = targets ∧ data.length = 2556 := by native_decide

theorem checks : data.all checkSeed = true := by native_decide

theorem corrected_bound (h : Nat) (hi : h ≤ 50000) (mod6 : h % 6 = 1)
    (pr : Prime h) : ∃ s : Seed, SuccessAt s h := by
  have hu := included pr.1 hi mod6 pr
  rw [← covers.1] at hu
  obtain ⟨s, hs, hh⟩ := List.mem_map.mp hu
  subst h
  exact ⟨s, valid (List.all_eq_true.mp checks s hs)⟩

#print axioms corrected_bound
end PrimeLight.Revised
