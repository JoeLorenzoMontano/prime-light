import AllTen

/-! Two actual starts on one prime scale. The only composite in each
    occurs on a different side of the sign split. No exclusion of other
    starts on the same scale is asserted. Concrete checks use native_decide. -/
namespace PrimeLight.SignExample
open PrimeLight.Eighteen PrimeLight.AllTen

def left : Seed := ⟨35707,-57197,38335,364918⟩
def right : Seed := ⟨10388,147770,38335,364918⟩

def Nine (s : Seed) (r : Int) (i bad d : Nat) : Prop :=
  box s 150000 ∧ scaleNorm s = 400965012397 ∧
  (readings s 2).length = 10 ∧ (scaleNorm s :: readings s 2).Nodup ∧
  (readings s 2)[i]? = some bad ∧ value s 25 r = bad ∧ d ∣ bad ∧ 1 < d ∧ d < bad ∧
  ¬ Prime bad ∧ ∀ n ∈ scaleNorm s :: (readings s 2).eraseIdx i, 7 < n ∧ Prime n

def test (s : Seed) (r : Int) (i bad d : Nat) : Bool :=
  decide (box s 150000 ∧ scaleNorm s = 400965012397 ∧
    (readings s 2).length = 10 ∧ (scaleNorm s :: readings s 2).Nodup ∧
    (readings s 2)[i]? = some bad ∧ value s 25 r = bad ∧ d ∣ bad ∧ 1 < d ∧ d < bad) &&
  (scaleNorm s :: (readings s 2).eraseIdx i).all
    (fun n => decide (7 < n) && checkFast 8000000 n)

theorem of_test {s : Seed} {r : Int} {i bad d : Nat} (pass : test s r i bad d = true) :
    Nine s r i bad d := by
  simp only [test, Bool.and_eq_true, decide_eq_true_eq] at pass
  obtain ⟨⟨a,b,c,e,f,g,divides,lo,hi⟩,good⟩ := pass
  refine ⟨a,b,c,e,f,g,divides,lo,hi,?_,?_⟩
  · intro prime
    have := prime.2 d divides
    omega
  · intro n hn
    have ok := List.all_eq_true.mp good n hn
    simp only [Bool.and_eq_true, decide_eq_true_eq] at ok
    exact ⟨ok.1, prime_of_fast ok.2⟩

theorem negative_five : Nine left 3 9 10906732197769 96787 :=
  of_test (by native_decide)

theorem positive_five : Nine right (-1) 7 41931689099791 160243 :=
  of_test (by native_decide)

#print axioms of_test
#print axioms negative_five
#print axioms positive_five
end PrimeLight.SignExample
