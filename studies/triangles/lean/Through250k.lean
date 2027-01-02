import RevisedTen
import Extension

namespace PrimeLight
open Eighteen AllTen

/-- One uniform ten-reading witness bound, with no claim of minimality. -/
theorem through_250000 (h : Nat) (hi : h ≤ 250000) (mod6 : h % 6 = 1) (pr : Prime h) :
    ∃ s : Seed, scaleNorm s = h ∧ box s 520184 ∧ (readings s 2).length = 10 ∧
    (h :: readings s 2).Nodup ∧ ∀ n ∈ readings s 2, 7 < n ∧ Prime n := by
  by_cases lo : h ≤ 50000
  · obtain ⟨s, hs⟩ := Revised.corrected_bound h lo mod6 pr
    obtain ⟨hn, hb, ht⟩ := hs
    refine ⟨s, hn, ?_, ht⟩
    unfold box at hb ⊢
    unfold Revised.radius at hb
    omega
  · exact Extension.extended_bound h (by omega) hi mod6 pr

#print axioms through_250000
end PrimeLight
