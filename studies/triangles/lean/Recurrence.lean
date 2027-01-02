import Std

/-!
Finite form of the one-sided recurrence in last.md §5.
The sample is a list of counts. Repetition gives arbitrary natural weights.
For a positive target a/b, tail counts X ≥ i and marked sums X over X > i.
The pair count is the sum of X(X-1). The main theorem bounds the error
in b(i+1) mass(i+1) = a mass(i) for every i below a chosen cutoff.
The only remaining tail term is controlled by tail_bound or by iterating
advance. The list may have entries beyond the cutoff.
-/

namespace PrimeLight.Recurrence

def tail : List Nat → Nat → Nat
  | [], _ => 0
  | x :: xs, i => (if i ≤ x then 1 else 0) + tail xs i

def marked : List Nat → Nat → Nat
  | [], _ => 0
  | x :: xs, i => (if i < x then x else 0) + marked xs i

def mass : List Nat → Nat → Nat
  | [], _ => 0
  | x :: xs, i => (if i = x then 1 else 0) + mass xs i

def pairs : List Nat → Nat
  | [] => 0
  | x :: xs => x * (x-1) + pairs xs

/-- Positive indices 1 through n. -/
def part (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => part f n + f (n+1)

private theorem part_add (f g : Nat → Nat) (n : Nat) :
    part (fun i => f i + g i) n = part f n + part g n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [part, ih]; omega

private theorem part_step (x y n : Nat) :
    part (fun i => if i ≤ x then y else 0) n = min n x * y := by
  induction n with
  | zero => simp [part]
  | succ n ih =>
    rw [part, ih]
    by_cases h : n+1 ≤ x
    · rw [if_pos h, Nat.min_eq_left h, Nat.min_eq_left (by omega : n ≤ x), Nat.succ_mul]
    · rw [if_neg h, Nat.min_eq_right (by omega : x ≤ n+1),
          Nat.min_eq_right (by omega : x ≤ n), Nat.add_zero]

private theorem step_cost (a b n x : Nat) (h : a ≤ b*(n+1)) :
    b*(min n (x-1)*x) + a*x ≤ b*(x*(x-1)) + a*min (n+1) x := by
  by_cases hx : x ≤ n+1
  · rw [Nat.min_eq_right hx, Nat.min_eq_right (by omega : x-1 ≤ n), Nat.mul_comm (x-1)]
    exact Nat.le_refl _
  have gx : n+1 ≤ x := by omega
  obtain ⟨z, hz⟩ := Nat.exists_eq_add_of_le gx
  have bound := Nat.mul_le_mul_right z (Nat.le_trans h (Nat.mul_le_mul_left b gx))
  rw [Nat.mul_assoc] at bound
  have eq : a*x = a*(n+1) + a*z := by rw [hz, Nat.mul_add]
  rw [Nat.min_eq_left gx, Nat.min_eq_left (by omega : n ≤ x-1),
      show x-1 = n+z by omega, Nat.mul_comm n x, Nat.mul_add x, Nat.mul_add b]
  omega

/-- The unused pair mass pays for all but one level of the missing tail. -/
theorem truncated (xs : List Nat) (a b n : Nat) (h : a ≤ b*(n+1)) :
    b * part (marked xs) n + a * marked xs 0 ≤
      b * pairs xs + a * part (tail xs) (n+1) := by
  induction xs with
  | nil =>
    have hz (k : Nat) : part (fun _ => 0) k = 0 := by simpa using part_step 0 0 k
    simp [marked, tail, pairs, hz]
  | cons x xs ih =>
    have eq : marked (x::xs) = fun i => (if i ≤ x-1 then x else 0) + marked xs i := by
      funext i
      rw [marked]
      split <;> split <;> omega
    rw [eq, show tail (x::xs) = fun i => (if i ≤ x then 1 else 0) + tail xs i from rfl,
        part_add, part_add, part_step, part_step, Nat.mul_one, pairs]
    simp only [Nat.zero_le, if_true]
    have := step_cost a b n x h
    simp only [Nat.mul_add]
    omega

theorem marked_lower (xs : List Nat) (i : Nat) :
    (i+1) * tail xs (i+1) ≤ marked xs i := by
  induction xs with
  | nil => simp [tail, marked]
  | cons x xs ih =>
    rw [tail, marked, Nat.mul_add]
    by_cases h : i < x
    · rw [if_pos h, if_pos (show i+1 ≤ x from h), Nat.mul_one]
      omega
    · rw [if_neg h, if_neg (by omega : ¬ i+1 ≤ x), Nat.mul_zero]
      omega

/-- The untested term is at most the pair count divided by n(n+1) for n>0. -/
theorem tail_bound (xs : List Nat) (n : Nat) :
    ((n+1)*n) * tail xs (n+1) ≤ pairs xs := by
  induction xs with
  | nil => simp [tail, pairs]
  | cons x xs ih =>
    rw [tail, pairs, Nat.mul_add]
    apply Nat.add_le_add _ ih
    by_cases h : n+1 ≤ x
    · rw [if_pos h, Nat.mul_one]
      exact Nat.mul_le_mul h (by omega)
    · simp [h]

theorem adjacent (xs : List Nat) (i : Nat) :
    tail xs i = mass xs i + tail xs (i+1) ∧
    marked xs i = (i+1) * mass xs (i+1) + marked xs (i+1) := by
  induction xs with
  | nil => simp [tail, mass, marked]
  | cons x xs ih =>
    simp only [tail, mass, marked, Nat.mul_add]
    by_cases h : i+1 = x
    all_goals
      first | rw [if_pos h, Nat.mul_one] | rw [if_neg h, Nat.mul_zero]
      constructor
      · split <;> split <;> split <;> omega
      · split <;> split <;> omega

-- To telescope the row inequalities, give index zero weight a, others b.
private def weigh (a b : Nat) (f : Nat → Nat) : Nat → Nat
  | 0 => a * f 0
  | n+1 => weigh a b f n + b * f (n+1)

private theorem linear (a b c e n : Nat) (f : Nat → Nat) :
    weigh a b (fun i => c * f i + e) n =
      a * (c * f 0 + e) + b * (c * part f n + n * e) := by
  induction n with
  | zero => simp [weigh, part]
  | succ n ih =>
    rw [weigh, ih, part, Nat.succ_mul n]
    simp only [Nat.mul_add]
    omega

private theorem extract (d z x y : Nat) (hd : d ≤ z) (h : x ≤ y) :
    d*y + z*x ≤ d*x + z*y := by
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hd
  have := Nat.mul_le_mul_left m h
  simp only [Nat.add_mul]
  omega

private theorem isolate (a b d n : Nat) (f g : Nat → Nat)
    (da : d ≤ a) (db : d ≤ b) (h : ∀ j, j ≤ n → f j ≤ g j) :
    weigh a b f n ≤ weigh a b g n ∧
    ∀ i, i ≤ n → d*g i + weigh a b f n ≤ d*f i + weigh a b g n := by
  induction n with
  | zero =>
    rw [weigh, weigh]
    have h0 := h 0 (by omega)
    refine ⟨Nat.mul_le_mul_left a h0, ?_⟩
    intro i hi
    rw [show i = 0 by omega]
    exact extract _ _ _ _ da h0
  | succ n ih =>
    rw [weigh, weigh]
    obtain ⟨mono, each⟩ := ih (fun j hj => h j (by omega))
    have hn := h (n+1) (by omega)
    have mul := Nat.mul_le_mul_left b hn
    refine ⟨by omega, ?_⟩
    intro i hi
    by_cases he : i = n+1
    · subst i
      have := extract _ _ _ _ db hn
      omega
    · have := each i (by omega)
      omega

def budget (xs : List Nat) (a b n e q : Nat) :=
  q + a*e + b*(n*e) + a*(b*tail xs (n+1))

private theorem total (xs : List Nat) (a b n e q : Nat)
    (hn : a ≤ b*(n+1))
    (hp : b * (b * pairs xs) ≤ a * (a * tail xs 0) + q) :
    weigh a b (fun i => b * marked xs i + e) n ≤
    weigh a b (fun i => a * tail xs i + 0) n + budget xs a b n e q := by
  have ht := Nat.mul_le_mul_left b (truncated xs a b n hn)
  rw [part] at ht
  rw [linear, linear, budget]
  simp only [Nat.mul_add, Nat.zero_mul, Nat.mul_zero, Nat.add_zero, Nat.mul_left_comm b a] at ht ⊢
  omega

/-- Approximate Poisson recurrence. Only the signs at indices 0,...,n are used.
    e bounds their individual shortfalls and q is the allowed pair excess.
    In signed notation min(a,b) |b(i+1) mass(i+1) - a mass(i)| ≤ budget. -/
theorem recurrence (xs : List Nat) (a b n e q : Nat)
    (hn : a ≤ b*(n+1))
    (hp : b * (b * pairs xs) ≤ a * (a * tail xs 0) + q)
    (hs : ∀ j, j ≤ n → a * tail xs j ≤ b * marked xs j + e)
    (i : Nat) (hi : i < n) :
    let d := min a b
    let B := budget xs a b n e q
    d * (b * ((i+1) * mass xs (i+1))) ≤ d * (a * mass xs i) + B ∧
    d * (a * mass xs i) ≤ d * (b * ((i+1) * mass xs (i+1))) + B := by
  have bound := total xs a b n e q hn hp
  have point := (isolate a b (min a b) n (fun j => a * tail xs j + 0)
    (fun j => b * marked xs j + e) (Nat.min_le_left _ _) (Nat.min_le_right _ _) hs).2
  have both (j : Nat) (hj : j ≤ n) :
      min a b * (a * tail xs j) ≤ min a b * (b * marked xs j + e) ∧
      min a b * (b * marked xs j + e) ≤
        min a b * (a * tail xs j) + budget xs a b n e q := by
    have := point j hj
    simp only [Nat.add_zero] at this bound
    exact ⟨Nat.mul_le_mul_left _ (hs j hj), by omega⟩
  have left := both i (by omega)
  have right := both (i+1) hi
  obtain ⟨ht, hm⟩ := adjacent xs i
  rw [ht, hm] at left
  simp only [Nat.mul_add] at left right
  constructor <;> omega

/-- Using signs only through n, with s = a/b and T = tail,
    (n+2-s) T(n+2) ≤ s T(n+1) + (q+(a+bn)e)/b² when b is positive. -/
theorem advance (xs : List Nat) (a b n e q : Nat)
    (hn : a ≤ b*(n+2))
    (hp : b * (b * pairs xs) ≤ a * (a * tail xs 0) + q)
    (hs : ∀ j, j ≤ n → a * tail xs j ≤ b * marked xs j + e) :
    b * (b * ((n+2)*tail xs (n+2))) ≤
    a * (b * tail xs (n+1)) + a * (b * tail xs (n+2)) + q + a*e + b*(n*e) := by
  have bound := total xs a b (n+1) e q hn hp
  have low := (isolate a b (min a b) n (fun j => a * tail xs j + 0)
    (fun j => b * marked xs j + e) (Nat.min_le_left _ _) (Nat.min_le_right _ _) hs).1
  have next := Nat.mul_le_mul_left b (Nat.mul_le_mul_left b (marked_lower xs (n+1)))
  rw [weigh, weigh, budget, Nat.succ_mul n] at bound
  rw [Nat.add_zero (a * tail xs (n+1)), Nat.mul_add b (b * _), Nat.mul_add b (n * e),
      Nat.mul_left_comm b a] at bound
  rw [show n+1+1 = n+2 by rfl] at bound next
  omega

#print axioms truncated
#print axioms marked_lower
#print axioms tail_bound
#print axioms adjacent
#print axioms recurrence
#print axioms advance

end PrimeLight.Recurrence
