import TenEndpoint

/-!
Relate the formal screen to the first original ten-prime hit in any
ordered list of grid coordinates, without assuming any preprocessing.
-/

namespace PrimeLight.TenEndpoint
open PrimeLight.Eighteen PrimeLight.AllTen

def base (H z : Point) : Bool :=
  let vals := readings (seed H z) 2
  decide (0 < z.1) && decide ((scaleNorm (seed H z) :: vals).Nodup) &&
    vals.all (fun x => decide (7 < x))

def hit (H z : Point) : Bool :=
  base H z && (readings (seed H z) 2).all (fun x => !(rejected x))

theorem hit_iff (H z : Point) :
    hit H z = true ↔ 0 < z.1 ∧
      (scaleNorm (seed H z) :: readings (seed H z) 2).Nodup ∧
      ∀ x ∈ readings (seed H z) 2, 7 < x ∧ Prime x := by
  simp only [hit, base, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true,
      Bool.not_eq_true', rejected_iff]
  constructor
  · rintro ⟨⟨⟨ha,hd⟩,hl⟩,hp⟩
    exact ⟨ha,hd,fun x hx => ⟨hl x hx,hp x hx⟩⟩
  · rintro ⟨ha,hd,hr⟩
    exact ⟨⟨⟨ha,hd⟩,fun x hx => (hr x hx).1⟩,fun x hx => (hr x hx).2⟩

theorem valid_of_hit (H z : Point) (ok : hit H z = true) : valid z := by
  obtain ⟨ha,_,pr⟩ := (hit_iff H z).mp ok
  refine ⟨ha, ?_⟩
  intro hd
  have mem : value (seed H z) 1 (-1) ∈ readings (seed H z) 2 := by simp [readings]
  obtain ⟨big, prime⟩ := pr _ mem
  have hm : (1*z.1 - 3*(-1)*H.2)^2 % 3 = 0 := by
    have h : (1*z.1 - 3*(-1)*H.2) % 3 = 0 := by omega
    rw [Int.pow_succ, Int.mul_emod, h, Int.mul_zero]
    decide
  have div : 3 ∣ value (seed H z) 1 (-1) := by
    apply Nat.dvd_of_mod_eq_zero
    simp only [value, seed]
    omega
  have := prime.2 3 div
  omega

def keepRow (H z : Point) := base H z && decide (z.1 % 3 ≠ 0)

theorem first_hit (H : Point) (xs : List Point) :
    actual H (xs.filter (keepRow H)) = (xs.find? (hit H)).map radius := by
  unfold actual
  rw [List.find?_filter]
  have heq : (fun z => decide (keepRow H z = true ∧ passes H z = true)) = hit H := by
    funext z
    apply Bool.eq_iff_iff.mpr
    rw [decide_eq_true_eq]
    constructor
    · rintro ⟨hk,hp⟩
      obtain ⟨hb,hd⟩ := Bool.and_eq_true_iff.mp hk
      have hpos : 0 < z.1 := by
        simp only [base, Bool.and_eq_true, decide_eq_true_eq] at hb
        exact hb.1.1
      have hv : valid z := ⟨hpos,of_decide_eq_true hd⟩
      simp only [hit, hb, Bool.true_and, List.all_eq_true, Bool.not_eq_true', rejected_iff]
      exact (passes_iff H z hv).mp hp
    · intro hh
      have hv := valid_of_hit H z hh
      have hb := (Bool.and_eq_true_iff.mp hh).1
      refine ⟨?_, (passes_iff H z hv).mpr (fun x hx => ((hit_iff H z).mp hh).2.2 x hx |>.2)⟩
      simp [keepRow,hb,hv.2]
  rw [heq]

theorem original_error (cut : Nat → Nat) (H : Point) (xs : List Point) (n : Nat) :
    let ys := xs.filter (keepRow H)
    (n+1)*n * (if approximate cut H ys n ≠ (xs.find? (hit H)).map radius then 1 else 0)
      ≤ countBad cut H ys * (countBad cut H ys - 1) := by
  rw [← first_hit]
  apply radius_error
  intro z hz
  have hk := (List.mem_filter.mp hz).2
  simp only [keepRow, base, Bool.and_eq_true, decide_eq_true_eq] at hk
  exact ⟨hk.1.1.1, hk.2⟩

#print axioms hit_iff
#print axioms valid_of_hit
#print axioms first_hit
#print axioms original_error
end PrimeLight.TenEndpoint
