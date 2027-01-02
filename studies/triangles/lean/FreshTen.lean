import AllTen

/- A separate batch of witnesses for 10000 < h ≤ 50000. The theorem
includes the earlier range via every_prime_scale. No minimality claim.
Run sh check_fresh.sh from this directory with Lean 4.19.0 on Linux. -/
namespace PrimeLight.Fresh
open PrimeLight.Eighteen PrimeLight.AllTen

def radius : Nat := 622475

def SuccessAt (s : Seed) (h : Nat) : Prop :=
  scaleNorm s = h ∧ box s radius ∧ (readings s 2).length = 10 ∧
  (h :: readings s 2).Nodup ∧ ∀ n ∈ readings s 2, 7 < n ∧ Prime n

def parseSeed (line : String) : Option Seed := do
  let [h,a,b,c,d] := line.splitOn " " | none
  let s : Seed := ⟨← a.toInt?, ← b.toInt?, ← c.toInt?, ← d.toInt?⟩
  if (← h.toNat?) == scaleNorm s then some s else none

def data : List Seed :=
  ((include_str "../bridge/fives/fresh.txt").splitOn "\n").filterMap parseSeed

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
    decide (10000 < h ∧ h % 6 = 1) &&
    !((List.range 225).any fun d => decide (2 ≤ d ∧ d < h ∧ h % d = 0))

theorem included {h : Nat} (lo : 10000 < h) (hi : h ≤ 50000)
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

theorem covers : data.map scaleNorm = targets ∧ data.length = 1945 := by native_decide

theorem checks : data.all checkSeed = true := by native_decide

theorem through_fifty_thousand (h : Nat) (hi : h ≤ 50000) (mod6 : h % 6 = 1)
    (pr : Prime h) : ∃ s : Seed, SuccessAt s h := by
  by_cases lo : 10000 < h
  · have hu := included lo hi mod6 pr
    rw [← covers.1] at hu
    obtain ⟨s, hs, hh⟩ := List.mem_map.mp hu
    exact ⟨s, hh ▸ valid (List.all_eq_true.mp checks s hs)⟩
  obtain ⟨s,hs,⟨a,b,c,d,e⟩,hn,hd,hp⟩ := every_prime_scale h (by omega) mod6 pr
  have cap : 591745 ≤ radius := by decide
  exact ⟨s,hs,⟨a,Nat.le_trans b cap,Nat.le_trans c cap,d,e⟩,hn,hd,hp⟩

#print axioms through_fifty_thousand
end PrimeLight.Fresh
