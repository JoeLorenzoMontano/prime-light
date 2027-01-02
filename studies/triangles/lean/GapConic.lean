import Std

/-!
Integer geometry for two shifted norms. Coordinates (u,v) stand for
u + v√(-3). The input consists of two norm equations with a common
shift (a,b), scaled factor sums x and x+k and scaled gaps g and h.
No bounds for the number of solutions or their primality are assumed
or deduced here.
-/
namespace PrimeLight.GapConic

def norm (u v : Int) := u^2 + 3*v^2
def dot (u v a b : Int) := u*a + 3*v*b
def det (u v a b : Int) := u*b - v*a

private theorem sq (x : Int) : x^2 = x*x := by
  rw [Int.pow_succ, Int.pow_succ, Int.pow_zero, Int.one_mul]

private theorem two : (2 : Int) = 1+1 := by decide
private theorem three : (3 : Int) = 1+1+1 := by decide
private theorem four : (4 : Int) = 2+2 := by decide
private theorem twelve : (12 : Int) = 4+4+4 := by decide

/-- The Gram determinant for the triangular norm. -/
theorem gram (u v a b : Int) :
    (dot u v a b)^2 + 3*(det u v a b)^2 = norm a b * norm u v := by
  simp only [norm, dot, det, sq, three, Int.mul_add, Int.add_mul, Int.mul_sub,
    Int.sub_mul, Int.one_mul, Int.mul_one, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

theorem projection (u v a b x k g h : Int)
    (hu : norm u v = x^2 - g^2)
    (hv : norm (u+a) (v+b) = (x+k)^2 - h^2) :
    2 * dot u v a b = 2*k*x + (g^2-h^2-(norm a b-k^2)) := by
  simp only [norm, dot, sq, two, three, Int.mul_add, Int.add_mul, Int.mul_sub,
    Int.sub_mul, Int.one_mul, Int.mul_one, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    at hu hv ⊢
  omega

private theorem eliminate (z w d x k g C : Int)
    (hp : 2*z = 2*k*x + C)
    (hg : z^2 + 3*w^2 = d*(x^2-g^2)) :
    12*w^2 = 4*(d-k^2)*x^2 - 4*k*C*x - C^2 - 4*d*g^2 := by
  have hs := congrArg (fun t : Int => t^2) hp
  dsimp only at hs
  simp only [sq, twelve, four, three, two, Int.mul_add, Int.add_mul, Int.mul_sub,
    Int.sub_mul, Int.one_mul, Int.mul_one, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    at hs hg ⊢
  omega

private theorem complete (w d s x k g C : Int)
    (hd : d = s+k^2)
    (he : 12*w^2 = 4*s*x^2 - 4*k*C*x - C^2 - 4*d*g^2) :
    (2*s*x - k*C)^2 - 12*s*w^2 = d*(C^2 + 4*s*g^2) := by
  have ht := congrArg (fun t : Int => s*t) he
  have hc := congrArg (fun t : Int => t*C^2) hd
  dsimp only at ht hc
  simp only [sq, twelve, four, two, Int.mul_add, Int.add_mul, Int.mul_sub,
    Int.sub_mul, Int.one_mul, Int.mul_one, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    at ht hc ⊢
  omega

/-- Equations (2) and (3) hold also when s vanishes. -/
theorem conic (u v a b x k g h : Int)
    (hu : norm u v = x^2 - g^2)
    (hv : norm (u+a) (v+b) = (x+k)^2 - h^2) :
    let d := norm a b
    let s := d-k^2
    let C := g^2-h^2-s
    let w := det u v a b
    2 * dot u v a b = 2*k*x+C ∧
    12*w^2 = 4*s*x^2 - 4*k*C*x - C^2 - 4*d*g^2 ∧
    (2*s*x - k*C)^2 - 12*s*w^2 = d*(C^2 + 4*s*g^2) := by
  have hp := projection u v a b x k g h hu hv
  have hg := gram u v a b
  rw [hu] at hg
  have he := eliminate _ _ _ _ _ _ _ hp hg
  exact ⟨hp, he, complete _ _ _ _ _ _ _ (by omega) he⟩

#print axioms gram
#print axioms projection
#print axioms conic
end PrimeLight.GapConic
