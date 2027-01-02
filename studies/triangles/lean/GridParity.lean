import Std

/-!
Arithmetic after the representation count and the signed prime-power formulas.
The connection of those formulas with all grid points is mathematical input.
No primality oracle, coefficient computation or asymptotic claim occurs here.
-/
namespace PrimeLight.GridParity

/-- Number of positive primitive representations from the distinct split
    prime count, for a nonempty set of split primes and no inert factor. -/
def count (r : Nat) := 2^(r-1)

theorem parity_iff {r : Nat} (hr : 0 < r) :
    count r % 2 = 1 ↔ r = 1 := by
  match r with
  | 0 => omega
  | 1 => decide
  | n+2 =>
    have e : count (n+2) % 2 = 0 := by
      unfold count
      rw [show n+2-1=n+1 by omega, Nat.pow_succ, Nat.mul_mod_left]
    omega

/-- The signed coefficient at a power of a split prime with C = T(p). -/
def trace (p C : Int) : Nat → Int
  | 0 => 1
  | 1 => C
  | j+2 => C*trace p C (j+1) - p*trace p C j

structure UnitAt (p C : Int) : Prop where
  nz : p ≠ 0
  proper : ¬p ∣ 1
  cancel : ∀ t : Int, p ∣ C*t → p ∣ t

theorem not_divisible {p C : Int} (h : UnitAt p C) (j : Nat) :
    ¬p ∣ trace p C j := by
  induction j with
  | zero => exact h.proper
  | succ j ih =>
    intro hd
    apply ih
    apply h.cancel
    cases j with
    | zero => simpa [trace] using hd
    | succ j =>
      rw [trace] at hd
      have hv := Int.dvd_add hd (Int.dvd_mul_right p (trace p C j))
      rwa [Int.sub_add_cancel] at hv

/-- For exponent j+2 the input point either is imprimitive, or the two
    primitive points contribute 2x and the remaining ones p*T(p^j). -/
theorem reject_power {p C x : Int} (h : UnitAt p C) (j : Nat)
    (rep : p ∣ 2*x ∨ trace p C (j+2) = 2*x+p*trace p C j) :
    trace p C (j+2) ≠ 2*x := by
  intro he
  rcases rep with im | prim
  · apply not_divisible h (j+2)
    rw [he]
    exact im
  · have nz : trace p C j ≠ 0 := by
      intro hh
      apply not_divisible h j
      rw [hh]
      exact Int.dvd_zero p
    have hnz := Int.mul_ne_zero h.nz nz
    omega

/-- Explicit input cases for n > 1, n = 1 mod 6.
    nPrime is the proposition that the underlying norm is prime. -/
inductive GridData (nPrime : Prop) (reps : Nat) (T x : Int) : Prop where
  | inert : ¬nPrime → reps = 0 → GridData nPrime reps T x
  | mixed (r : Nat) : ¬nPrime → 2 ≤ r → reps = count r → GridData nPrime reps T x
  | prime : nPrime → reps = 1 → T = 2*x → GridData nPrime reps T x
  | power (p C : Int) (j : Nat) : ¬nPrime → UnitAt p C → T = trace p C (j+2) →
      (p ∣ 2*x ∨ T = 2*x+p*trace p C j) → GridData nPrime reps T x

theorem combine {P : Prop} {reps : Nat} {T x : Int} (data : GridData P reps T x) :
    (reps%2 = 1 ∧ T = 2*x) ↔ P := by
  cases data with
  | inert hp hr => simp [hp,hr]
  | mixed r hp hr e =>
    have odd := parity_iff (r:=r) (by omega)
    simp [hp,e,odd,show r ≠ 1 by omega]
  | prime hp hr ht => simp [hp,hr,ht]
  | power p C j hp h ht rep =>
    rw [ht] at rep ⊢
    simp [hp,reject_power h j rep]

theorem row {α : Type} (xs : List α) (P : α → Prop) (reps : α → Nat)
    (T x : α → Int) (input : ∀ z ∈ xs, GridData (P z) (reps z) (T z) (x z)) :
    (∀ z ∈ xs, reps z % 2 = 1 ∧ T z = 2*x z) ↔ ∀ z ∈ xs, P z := by
  constructor
  · intro pass z hz
    exact (combine (input z hz)).mp (pass z hz)
  · intro prime z hz
    exact (combine (input z hz)).mpr (prime z hz)

#print axioms parity_iff
#print axioms not_divisible
#print axioms reject_power
#print axioms combine
#print axioms row
end PrimeLight.GridParity
