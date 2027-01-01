import Std
namespace PrimeLight.Fast

def scan (n lo stop : UInt64) : Bool :=
  if lo < stop ∧ stop ≤ 1000000000 then
    if n % lo == 0 then false else scan n (lo+2) stop
  else true
termination_by stop.toNat - lo.toNat
decreasing_by
  rw [UInt64.toNat_add]
  simp only [UInt64.lt_iff_toNat_lt, UInt64.le_iff_toNat_le] at *
  have : (2 : UInt64).toNat = 2 := by decide
  have : (1000000000 : UInt64).toNat = 1000000000 := by decide
  omega

end PrimeLight.Fast

namespace PrimeLight.Fast
theorem noFactor {n lo stop : UInt64} (ok : scan n lo stop = true)
    (small : stop.toNat ≤ 1000000000) (odd : lo.toNat % 2 = 1)
    {d : Nat} (hd : lo.toNat ≤ d) (he : d < stop.toNat)
    (ho : d % 2 = 1) : ¬ d ∣ n.toNat := by
  have h : lo < stop ∧ stop ≤ 1000000000 := by
    refine ⟨UInt64.lt_iff_toNat_lt.mpr (by omega), UInt64.le_iff_toNat_le.mpr ?_⟩
    exact small
  rw [scan, if_pos h] at ok
  split at ok
  · contradiction
  · rename_i hne
    by_cases eq : d = lo.toNat
    · subst d
      intro dv
      have hz : (n % lo).toNat = 0 := by
        rw [UInt64.toNat_mod]
        exact Nat.mod_eq_zero_of_dvd dv
      apply hne
      simp only [beq_iff_eq]
      rw [← UInt64.ofNat_toNat (x:=n%lo), hz]; rfl
    have step : (lo+2).toNat = lo.toNat + 2 := by
      rw [UInt64.toNat_add]
      have hc : (2 : UInt64).toNat = 2 := by decide
      omega
    exact noFactor ok small (by omega) (by omega) he ho
termination_by stop.toNat - lo.toNat
decreasing_by omega

end PrimeLight.Fast
