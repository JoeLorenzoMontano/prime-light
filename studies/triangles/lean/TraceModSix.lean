import GridParity

/-!
Prime power recurrence modulo six. The recurrence and representation
classification are inputs, as in GridParity.lean.
-/
namespace PrimeLight.GridParity

private theorem step_six {p C a b : Int} (hp : p%6 = 1) (hc : C%6 = 2) :
    (C*b - p*a)%6 = (2*b-a)%6 := by
  rw [Int.sub_emod, Int.mul_emod C, Int.mul_emod p, hp, hc]
  omega

theorem trace_pair {p C : Int} (hp : p%6 = 1) (hc : C%6 = 2) (j : Nat) :
    trace p C j % 6 = ((j:Int)+1)%6 ∧
    trace p C (j+1) % 6 = ((j:Int)+2)%6 := by
  induction j with
  | zero =>
    rw [trace, trace]
    omega
  | succ j ih =>
    refine ⟨by omega, ?_⟩
    rw [trace, step_six hp hc]
    omega

theorem trace_mod_six {p C : Int} (hp : p%6 = 1) (hc : C%6 = 2) (j : Nat) :
    trace p C j % 6 = 2 ↔ j%6 = 1 := by
  rw [(trace_pair hp hc j).1]
  omega

theorem first_possible_power {p C : Int} (hp : p%6 = 1) (hc : C%6 = 2)
    {j : Nat} (high : 2 ≤ j) (fit : trace p C j % 6 = 2) : 7 ≤ j := by
  have := (trace_mod_six hp hc j).mp fit
  omega

#print axioms trace_mod_six
#print axioms first_possible_power
end PrimeLight.GridParity
