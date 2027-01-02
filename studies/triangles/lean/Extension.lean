import E0
import E1
import E2
import E3
import E4
import E5
import L0
import L1
import L2
import L3
import L4
import L5
namespace PrimeLight.Extension
open PrimeLight.Eighteen PrimeLight.AllTen

def radius : Nat := 520184
def data : List Seed := partE0 ++ partE1 ++ partE2 ++ partE3 ++ partE4 ++ partE5 ++ partL0 ++ partL1 ++ partL2 ++ partL3 ++ partL4 ++ partL5

theorem checked : data.all testTen = true := by
  simp only [data, List.all_append, okE0, okE1, okE2, okE3, okE4, okE5, okL0, okL1, okL2, okL3, okL4, okL5]
  <;> rfl

def targets : List Nat :=
  (List.range 250001).filter fun h =>
    decide (50000 < h ∧ h % 6 = 1) &&
    !((List.range 501).any fun d => decide (2 ≤ d ∧ d < h ∧ h % d = 0))

theorem included {h : Nat} (lo : 50000 < h) (hi : h ≤ 250000)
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

theorem covers :
    (data.map scaleNorm).mergeSort (fun x y => decide (x ≤ y)) = targets ∧
    data.length = 8440 := by native_decide

theorem fits : data.all (fun s => decide (box s radius)) = true := by native_decide

/-- A simultaneous ten-prime witness for every eligible prime in the extension.
    This does not assert that the particular witness has smallest radius. -/
theorem extended_bound (h : Nat) (lo : 50000 < h) (hi : h ≤ 250000)
    (mod6 : h % 6 = 1) (pr : Prime h) :
    ∃ s : Seed, scaleNorm s = h ∧ box s radius ∧ (readings s 2).length = 10 ∧
    (h :: readings s 2).Nodup ∧ ∀ n ∈ readings s 2, 7 < n ∧ Prime n := by
  have hu := included lo hi mod6 pr
  rw [← covers.1] at hu
  obtain ⟨s, hs, hh⟩ := List.mem_map.mp (List.mem_mergeSort.mp hu)
  subst h
  have b := List.all_eq_true.mp fits s hs
  exact ⟨s, rfl, of_decide_eq_true b, ten_ok s (List.all_eq_true.mp checked s hs)⟩

#eval ("extended scales and radius bound", data.length, radius)
#print axioms extended_bound
end PrimeLight.Extension
