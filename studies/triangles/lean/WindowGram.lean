import Std

/-! A finite bound for the energy of many tests against the same selector.
The rows and tests are arbitrary lists. Repeated entries allow integral
weights, and rational coefficients may be scaled to integers. -/
namespace PrimeLight.WindowGram

variable {α β : Type}

def total (l : List α) (f : α → Int) : Int := (l.map f).sum

theorem add (l : List α) (f g : α → Int) :
    total l (fun i => f i + g i) = total l f + total l g := by
  induction l with
  | nil => simp [total]
  | cons a l ih =>
    simp only [total, List.map_cons, List.sum_cons] at *
    omega

theorem linear (l : List α) (c : Int) (f : α → Int) :
    total l (fun i => c * f i) = c * total l f := by
  induction l with
  | nil => simp [total]
  | cons a l ih =>
    simp only [total, List.map_cons, List.sum_cons, Int.mul_add] at *
    rw [ih]

theorem swap (l : List α) (s : List β) (f : α → β → Int) :
    total l (fun i => total s (f i)) = total s (fun j => total l (fun i => f i j)) := by
  induction l with
  | nil =>
    change 0 = total s (fun _ => 0)
    induction s with
    | nil => rfl
    | cons _ _ ih => simp only [total, List.map_cons, List.sum_cons, Int.zero_add] at *; exact ih
  | cons a l ih =>
    change total s (f a) + total l (fun i => total s (f i)) =
      total s (fun j => f a j + total l (fun i => f i j))
    rw [add, ih]

theorem mono (l : List α) {f g : α → Int} (h : ∀ i ∈ l, f i ≤ g i) :
    total l f ≤ total l g := by
  induction l with
  | nil => simp [total]
  | cons a l ih =>
    exact Int.add_le_add (h a (by simp)) (ih (fun i hi => h i (by simp [hi])))

theorem sq (a : Int) : 0 ≤ a*a := by
  rw [← Int.natAbs_mul_self]
  omega

theorem young (a b : Int) : a*b+a*b ≤ a*a+b*b := by
  have h := sq (a-b)
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a] at h
  omega

theorem term (x y g : Int) :
    x*y*g+x*y*g ≤ x*x*(g.natAbs : Int)+y*y*(g.natAbs : Int) := by

  have h := young (x.natAbs : Int) (y.natAbs : Int)
  simp only [← Int.natCast_mul, Int.natAbs_mul_self] at h
  have m : 0 ≤ (g.natAbs : Int) := by omega
  have t := Int.mul_le_mul_of_nonneg_right h m
  rw [Int.add_mul, Int.add_mul] at t
  have t' : x*y*g ≤ (x.natAbs : Int)*y.natAbs*g.natAbs := by
    have p : x*y*g ≤ ((x*y*g).natAbs : Int) := Int.le_natAbs
    simpa only [Int.natAbs_mul, Int.natCast_mul] using p
  simp only [Int.natCast_mul] at t
  omega

def dot (l : List α) (f g : α → Int) := total l (fun i => f i * g i)
def combine (s : List β) (a : β → Int) (g : β → α → Int) (i : α) :=
  total s (fun j => a j * g j i)

theorem dot_comm (l : List α) (f g : α → Int) : dot l f g = dot l g f := by
  unfold dot
  simp only [Int.mul_comm]

theorem dot_combine (l : List α) (s : List β) (a : β → Int)
    (f : α → Int) (g : β → α → Int) :
    dot l f (combine s a g) = total s (fun j => a j * dot l f (g j)) := by
  unfold dot combine
  simp only [← linear]
  rw [swap l s (fun i j => f i * (a j * g j i))]
  simp only [Int.mul_left_comm]

theorem dot_young (l : List α) (f g : α → Int) (K : Int) :
    K*dot l f g + K*dot l f g ≤ K*K*dot l f f + dot l g g := by
  unfold dot
  simp only [← linear, ← add]
  apply mono
  intro i _
  have h := young (K*f i) (g i)
  rw [show K*f i*(K*f i) = K*K*(f i*f i) by ac_rfl, Int.mul_assoc K (f i)] at h
  exact h

theorem symmetric_bound (s : List β) (a : β → Int) (G : β → β → Int)
    (K : Int) (symm : ∀ i j, G i j = G j i)
    (cost : ∀ i ∈ s, total s (fun j => ((G i j).natAbs : Int)) ≤ K) :
    total s (fun i => total s (fun j => a i * a j * G i j)) ≤
      K * total s (fun i => a i * a i) := by
  let F := fun i j => a i * a i * ((G i j).natAbs : Int)
  let P := fun i j => a i * a j * G i j
  have h : total s (fun i => total s (P i) + total s (P i)) ≤
      total s (fun i => total s (F i) + total s (fun j => F j i)) := by
    apply mono
    intro i _
    rw [← add, ← add]
    apply mono
    intro j _
    unfold P F
    rw [symm j i]
    exact term _ _ _
  rw [add, add, ← swap s s F] at h
  have b : total s (fun i => total s (F i)) ≤ K * total s (fun i => a i * a i) := by
    rw [← linear]
    apply mono
    intro i hi
    unfold F
    rw [linear, Int.mul_comm K]
    exact Int.mul_le_mul_of_nonneg_left (cost i hi) (sq _)
  change total s (fun i => total s (P i)) ≤ _
  omega

theorem energy (l : List α) (s : List β) (f : α → Int) (g : β → α → Int)
    (K : Int) (pos : 0 < K)
    (cost : ∀ i ∈ s, total s (fun j => ((dot l (g i) (g j)).natAbs : Int)) ≤ K) :
    total s (fun i => dot l f (g i) * dot l f (g i)) ≤ K * dot l f f := by
  let a := fun i => dot l f (g i)
  let v := combine s a g
  have norm : dot l v v ≤ K * total s (fun i => a i * a i) := by
    conv => lhs; rhs; unfold v
    rw [dot_combine]
    have lin : ∀ i, dot l v (g i) = total s (fun j => a j * dot l (g i) (g j)) := by
      intro i
      rw [dot_comm]
      exact dot_combine l s a (g i) g
    conv => lhs; simp only [lin, ← linear, ← Int.mul_assoc]
    exact symmetric_bound s a (fun i j => dot l (g i) (g j)) K
      (fun i j => dot_comm l (g i) (g j)) cost
  have h := dot_young l f v K
  have e : dot l f v = total s (fun i => a i * a i) := dot_combine l s a f g
  rw [e, Int.mul_assoc K K] at h
  change total s (fun i => a i * a i) ≤ _
  apply Int.le_of_mul_le_mul_left _ pos
  omega

#print axioms symmetric_bound
#print axioms energy
end PrimeLight.WindowGram
