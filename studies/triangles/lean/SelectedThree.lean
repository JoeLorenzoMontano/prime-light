import Std

/-! A chosen row contributes d flagged positions out of ten. A missing
row contributes nothing. We bound the number of unflagged selected
rows via single, pair and triple counts without label independence. -/
namespace PrimeLight.SelectedThree

def singles (d : Fin 11) := d.val
def pairs (d : Fin 11) := d.val * (d.val - 1) / 2
def triples (d : Fin 11) := d.val * (d.val - 1) * (d.val - 2) / 6
def clear (d : Fin 11) : Nat := if d.val = 0 then 1 else 0

theorem point : ∀ d : Fin 11,
    1 + pairs d ≤ clear d + singles d + triples d ∧
    5 + pairs d ≤ 5 * (clear d + singles d) ∧
    1 ≤ clear d + singles d := by decide

def tally (f : Fin 11 → Nat) (rows : List (Fin 11)) := (rows.map f).sum

theorem certificate (rows : List (Fin 11)) :
    rows.length + tally pairs rows ≤
      tally clear rows + tally singles rows + tally triples rows ∧
    5 * rows.length + tally pairs rows ≤
      5 * (tally clear rows + tally singles rows) ∧
    rows.length ≤ tally clear rows + tally singles rows := by
  induction rows with
  | nil => simp [tally]
  | cons d ds ih =>
    have x := point d
    simp only [tally, List.length_cons, List.map_cons, List.sum_cons] at ih ⊢
    omega

#print axioms point
#print axioms certificate
end PrimeLight.SelectedThree
