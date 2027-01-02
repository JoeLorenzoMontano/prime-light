import Pooled

/-! Verify the two aggregate certificates on marks.txt. The inputs are lists
of counts, not primality witnesses. lean.sh separately checks prime rows. -/
namespace PrimeLight.PooledData
open PrimeLight.Pooled

def parseLine (s : String) : Option Scale := do
  let _ :: marks := s.splitOn " " | none
  marks.mapM fun x => do
    let n ← x.toNat?
    if h : n < 11 then some ⟨n,h⟩ else none

def raw := ((include_str "marks.txt").trim.splitOn "\n").mapM parseLine
def sample : List Scale := raw.getD []

def signedNumer (ss : List Scale) : Int :=
  2 * (3 * total linear ss) - total (fun ds => linear ds * (linear ds - 1)) ss

def cubicNumer (ss : List Scale) : Int :=
  40 * (3 * total first ss) - 3 * total ordered ss

theorem totals :
    raw.isSome = true ∧ sample.length = 512 ∧
    signedNumer sample = 3422 ∧ cubicNumer sample = 438852 := by native_decide

theorem primary : 286 ≤ total occupied sample := by
  have hs := totals.2.2.1
  unfold signedNumer at hs
  have h := linear_coverage sample 3 (by decide)
  omega

theorem secondary : 305 ≤ total occupied sample := by
  have hs := totals.2.2.2
  unfold cubicNumer at hs
  have h := coverage sample 3 (by decide)
  omega

#print axioms primary
#print axioms secondary
end PrimeLight.PooledData
