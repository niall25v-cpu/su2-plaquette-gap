import Init

/-!
Algebra for the Wilson comparison in the accompanying research note.
These are universal ordered-ring statements. No continuum, spectral or
geometric assumptions are added to Lean. Analytic inputs appear explicitly
as hypotheses in the final comparison.
-/
open Lean.Grind Std

namespace PlaquetteGap.Wilson

variable {R : Type} [CommRing R]

/-- Real parts s,t, imaginary dot product b and full dot product s*t+b.
The bracket square is the three-vector Gram determinant in four dimensions. -/
theorem quaternionGram (s t b : R) :
    (1-s^2)*(1-t^2)-b^2 =
    1-(s*t+b)^2-s^2-t^2+2*s*t*(s*t+b) := by
  grind

/-- Substitute z = 2*w*r in the derivative energy of a rank-two
projection with squared length r on the radius-two sphere. -/
theorem projectionSquare (w r : R) :
    (2*w)^2*r*(1-r) = (2*w*r)*(2*w-2*w*r) := by
  grind

/-- In a basis with the first axis along one imaginary quaternion, the other
two components give the squared cross product. This version uses coordinates
in any frame and records the full Lagrange identity. -/
theorem crossSquare (x y z a b c : R) :
    (y*c-z*b)^2 + (z*a-x*c)^2 + (x*b-y*a)^2 =
    (x^2+y^2+z^2)*(a^2+b^2+c^2) - (x*a+y*b+z*c)^2 := by
  grind

/-- Scalar coordinate of the sum of the three corner losses. -/
theorem triangleIdentity (a b c : R) :
    (a+b)^2+(b+c)^2+(c+a)^2 =
    a^2+b^2+c^2+(a+b+c)^2 := by
  grind

/-- For quaternion imaginary parts p = (x,y,z) and q = (a,b,c), project
the derivative cross terms on p × q. The terms involving the real
parts s,t disappear. This identity is independent of any order. -/
theorem sharedRotation (x y z a b c s t : R) :
    (y*c-z*b)*((-z)*b-y*(-c) + s*(-a)-(-x)*t + x*t-s*a) +
    (z*a-x*c)*((-x)*c-z*(-a) + s*(-b)-(-y)*t + y*t-s*b) +
    (x*b-y*a)*((-y)*a-x*(-b) + s*(-c)-(-z)*t + z*t-s*c) =
    (y*c-z*b)^2 + (z*a-x*c)^2 + (x*b-y*a)^2 := by
  grind

/-- One scalar component of the skew mixed derivatives on the six
arms at a vertex. The six row sums are fixed by the Lie bracket.
The excess over the minimum is the sum of the twenty triangle squares. -/
theorem sixArmIdentity
    (x12 x13 x14 x15 x16
     x23 x24 x25 x26
     x34 x35 x36
     x45 x46
     x56 : R) :
    6 * (x12^2 + x13^2 + x14^2 + x15^2 + x16^2 +
         x23^2 + x24^2 + x25^2 + x26^2 +
         x34^2 + x35^2 + x36^2 +
         x45^2 + x46^2 +
         x56^2) =
    (x12 + x13 + x14 + x15 + x16)^2 +
    (-x12 + x23 + x24 + x25 + x26)^2 +
    (-x13 - x23 + x34 + x35 + x36)^2 +
    (-x14 - x24 - x34 + x45 + x46)^2 +
    (-x15 - x25 - x35 - x45 + x56)^2 +
    (-x16 - x26 - x36 - x46 - x56)^2 +
    (x12 + x23 - x13)^2 + (x12 + x24 - x14)^2 +
    (x12 + x25 - x15)^2 + (x12 + x26 - x16)^2 +
    (x13 + x34 - x14)^2 + (x13 + x35 - x15)^2 +
    (x13 + x36 - x16)^2 + (x14 + x45 - x15)^2 +
    (x14 + x46 - x16)^2 + (x15 + x56 - x16)^2 +
    (x23 + x34 - x24)^2 + (x23 + x35 - x25)^2 +
    (x23 + x36 - x26)^2 + (x24 + x45 - x25)^2 +
    (x24 + x46 - x26)^2 + (x25 + x56 - x26)^2 +
    (x34 + x45 - x35)^2 + (x34 + x46 - x36)^2 +
    (x35 + x56 - x36)^2 + (x45 + x56 - x46)^2 := by
  grind

variable [LE R] [LT R] [LawfulOrderLT R] [IsLinearOrder R] [OrderedRing R]

theorem triangleLoss (a b c : R) :
    a^2+b^2+c^2 ≤ (a+b)^2+(b+c)^2+(c+a)^2 := by
  rw [triangleIdentity]
  have := OrderedRing.sq_nonneg (a := a+b+c)
  grind

/-- Axial Fourier mode constant on the four slots. -/
theorem axialConstant (s : R) (hs : s ≤ 1) :
    2*(1-s) ≤ 10*(3-3*s) := by
  grind

/-- The nonconstant axial modes have corner eigenvalue 2 or 4. -/
theorem axialOther (s c : R) (hs : -1 ≤ s) (hc : c = 2 ∨ c = 4) :
    2*(1-s)+s*c ≤ 10*(3+s)-5*c := by
  rcases hc with h | h <;> subst c <;> grind

/-- Transverse mode with even index. Here x is a cosine. -/
theorem transverseEven (x : R) (hl : -1 ≤ x) (hu : x ≤ 1) :
    2*(1-(2*x^2-1)) + (2*x^2-1)*(2-2*x) ≤
      10*(3-(1+2*x))-5*(2-2*x) := by
  have ht : 0 ≤ 2+x := by grind
  have hp := OrderedRing.mul_nonneg (OrderedRing.sq_nonneg (a := 1-x)) ht
  have hz : 0 ≤ 1-x := by grind
  grind

/-- The odd index has the opposite sign in the twist. -/
theorem transverseOdd (x : R) (hl : -1 ≤ x) (hu : x ≤ 1) :
    2*(1-(1-2*x^2)) + (1-2*x^2)*(2-2*x) ≤
      10*(3-(-1-2*x))-5*(2-2*x) := by
  have ht : 0 ≤ 2-x := by grind
  have hp := OrderedRing.mul_nonneg (OrderedRing.sq_nonneg (a := 1+x)) ht
  have hz : 0 ≤ 1+x := by grind
  grind

/-- Cost of a noncommuting pair of unit quaternions, with z twice
the squared cross product, s one real part, and r the other. -/
theorem commutatorCharge (s r d z : R)
    (hz : z = 2*((1-s^2)*(1-r^2)-d^2)) (hs : s^2 ≤ 1) :
    z ≤ 4*(1-s) ∧ z ≤ 4*(1+s) := by
  have hy : 0 ≤ 1-s^2 := by grind
  have hp := OrderedRing.mul_nonneg hy (OrderedRing.sq_nonneg (a := r))
  have hd := OrderedRing.sq_nonneg (a := d)
  have hm := OrderedRing.sq_nonneg (a := 1-s)
  have ha := OrderedRing.sq_nonneg (a := 1+s)
  grind

/-- The mode inequalities summed over faces. The inputs use the
unscaled face form A, the corner form C, and the signed form F.
Z includes the link weights. Apply separately to the two signs. -/
theorem contactLoss (E A C F Z : R)
    (face : 5*C + F ≤ 10*(12*E - A))
    (corners : 4*E ≤ C) (comm : Z ≤ 3*F) :
    30*A + Z ≤ 300*E := by
  grind


/-- If two neighbours can be shared and four are private, x is the
sum at the first two and y the sum at the remaining four, in one
scalar coordinate. The coefficient 6/5 comes from outgoing links. -/
theorem fourPrivate (x y shared privateSum : R)
    (hs : x^2 ≤ 2*shared) (hp : y^2 ≤ 4*privateSum) :
    15*(x+y)^2 ≤ 16*(5*shared+6*privateSum) := by
  have := OrderedRing.sq_nonneg (a := 5*x-3*y)
  grind

/-- If there are no shared neighbours, a private vertex has at most two
links charged at both ends. Give such links half weight. -/
theorem noShared (C star outer : R) (hs : C ≤ 6*star)
    (ho : star ≤ 7*outer) (hn : 0 ≤ star) :
    3*C ≤ 16*(star+outer) := by
  grind

/-- At most one of the five outgoing links at an outer vertex is
shared. x is its contribution, y the sum on the other four. -/
theorem outerVertex (x y rest : R) (hy : y^2 ≤ 4*rest) :
    (x+y)^2 ≤ 3*x^2 + 6*rest := by
  have := OrderedRing.sq_nonneg (a:=2*x-y)
  grind

/-- The two incidence counts together retain the nonnegative
sum of squared circulations T. A counts ordered touching pairs. -/
theorem geometricCost (E T A outer D : R) (inner : E + T ≤ 3*A)
    (spread : A ≤ 6*outer) (total : A + outer ≤ D) :
    7*(E+T) ≤ 18*D := by
  grind

/-- A single charge and six private neighbours. -/
theorem oneCharge (peak star outer : R)
    (hc : 2*peak ≤ 6*star) (ho : star ≤ 5*outer) :
    2*peak ≤ 5*(star+outer) := by
  grind

/-- Two adjoint charges each contribute twice the peak. -/
theorem twoCharges (peak trace : R) (hc : 3*(2*peak+2*peak) ≤ 16*trace) :
    3*peak ≤ 4*trace := by
  grind

/-- Row calculation after removing the first Wilson term. The two diagonal
products and the missing twelve return paths are kept separately. -/
theorem rowPolynomial (l s r products : R)
    (hp : 12*products ≤
      12*(l+r)^2 - l^2 + 4*(l+r)*(2*l+3*r))
    (hr : 9*r ≤ 24*products + 48*l*s) :
    9*r ≤ 48*r^2 + 88*l*r + 38*l^2 + 48*l*s := by
  grind

/-- The maximum principle for the first derivative provides the last
hypothesis. The conclusion is uniform for 0 ≤ l ≤ 1/24. -/
theorem slopeBound (l s : R) (hu : 24*l ≤ 1) (hn : 0 ≤ s)
    (hw : 3*s ≤ 2*l+20*l*s) : 26*s ≤ 1 := by
  have := OrderedRing.mul_le_mul_of_nonneg_right hu hn
  grind

/-- At the proposed boundary the row inequality is impossible.
Continuity of the actual row as a function of l is an analytic step. -/
theorem rowBarrier (l s r : R) (hl : 0 ≤ l) (hu : 24*l ≤ 1)
    (hn : 0 ≤ s) (hw : 3*s ≤ 2*l+20*l*s)
    (hr : 9*r ≤ 48*r^2 + 88*l*r + 38*l^2 + 48*l*s) :
    21*r ≠ 1 := by
  intro h
  have hs := slopeBound l s hu hn hw
  have hrr := congrArg (fun x => x*r) h
  have hlr := congrArg (fun x => l*x) h
  have hll := OrderedRing.mul_le_mul_of_nonneg_right hu hl
  have hls := OrderedRing.mul_le_mul_of_nonneg_right hs hl
  grind

/-- The conditional comparison. E is gradient energy, D the total
derivative cost, B the signed response and G the squared generator norm.
Use the all-volume row bound obtained by continuity for hr. -/
theorem conditionalGap (l r E D B G : R)
    (hu : 24*l ≤ 1) (hr : 21*r ≤ 1) (he : 0 ≤ E)
    (cost : 7*E ≤ 18*D)
    (response : 3*B ≤ (5*l+6*r)*E)
    (balance : G = D-B) :
    113*E ≤ 504*G ∧ 2*E ≤ 9*G := by
  have hl := OrderedRing.mul_le_mul_of_nonneg_right hu he
  have hb := OrderedRing.mul_le_mul_of_nonneg_right hr he
  grind

/-- Obstruction to a bound on all gradients using only energy. For
N ≥ 512 and l ≥ 6/5, the limiting lower bound exceeds 7/18.
N is the vertex count and test is a proposed upper bound. -/
theorem obstruction (n l test : R) (hn : 512 ≤ n) (hl : 6 ≤ 5*l)
    (h : 2*(n-1)*l ≤ 3*(2*n+1)*test) :
    7 < 18*test := by
  have ha : 0 ≤ n-1 := by grind
  have hb : 0 ≤ 2*n+1 := by grind
  have hp := OrderedRing.mul_le_mul_of_nonneg_left hl ha
  apply Classical.byContradiction
  intro hneg
  have hc : 18*test ≤ 7 := by grind
  have ht := OrderedRing.mul_le_mul_of_nonneg_left hc hb
  grind


/-! Sharper contact estimate and the shared-link calculation. -/

/-- The three endpoint patterns with zero, one or three large entries,
up to a permutation of the coordinates. The diagonal coefficient is 3. -/
theorem regularCorners (x y z : R) :
    0 ≤ 3*(x^2+y^2+z^2)+4*(x*y+x*z+y*z) ∧
    0 ≤ 3*(x^2+y^2+z^2)+6*x*y+4*(x*z+y*z) ∧
    0 ≤ 3*(x^2+y^2+z^2)+6*(x*y+x*z+y*z) := by
  have h0 := OrderedRing.sq_nonneg (a:=x+y+z)
  have h1 := OrderedRing.sq_nonneg (a:=x+y)
  have hx := OrderedRing.sq_nonneg (a:=x)
  have hy := OrderedRing.sq_nonneg (a:=y)
  have hz := OrderedRing.sq_nonneg (a:=z)
  grind

/-- The exceptional pattern, after permuting the two large entries to
the last column. t is the positive solution of t² + 2t = 18. -/
theorem exceptionalCorner (x y z t : R) (ht : 3 ≤ t) (he : t^2 + 2*t = 18) :
    0 ≤ t*(x^2+y^2+z^2)+4*x*y+6*(x*z+y*z) := by
  let q := t*(x^2+y^2+z^2)+4*x*y+6*(x*z+y*z)
  have ht0 : 0 < 2*t := by grind
  have ht2 : 0 ≤ t*(t-2) := OrderedRing.mul_nonneg (by grind) (by grind)
  have hp := OrderedRing.mul_nonneg ht2 (OrderedRing.sq_nonneg (a:=x-y))
  have hs := OrderedRing.sq_nonneg (a:=t*z+3*(x+y))
  have eq : 2*t*q = t*(t-2)*(x-y)^2 + 2*(t*z+3*(x+y))^2 := by
    dsimp [q]
    grind
  have hq : 0 ≤ (2*t)*q := by grind
  change 0 ≤ q
  rcases (OrderedRing.mul_nonneg_iff.mp hq) with h | h <;> grind

/-- Conditioning on two signs, let p be the probability of the better
endpoint. This is the interpolation used for the third edge. -/
theorem endpointMix (p q low high base extra : R)
    (hpp : 0 ≤ p) (hp : p ≤ 1) (hq : q ≤ p)
    (hlo : base ≤ low) (hhi : base + extra ≤ high) (hd : 0 ≤ extra) :
    base + q*extra ≤ p*high + (1-p)*low := by
  have h1 := OrderedRing.mul_le_mul_of_nonneg_left hhi hpp
  have h2 := OrderedRing.mul_le_mul_of_nonneg_left hlo (show 0 ≤ 1-p by grind)
  have h3 := OrderedRing.mul_le_mul_of_nonneg_right hq hd
  grind

/-- One loop. Apply with x = 1 and y = S times the square root
of its squared imaginary length. -/
theorem driftLoss (x y : R) :
    24*x*y ≤ 9*x^2+16*y^2 := by
  have := OrderedRing.sq_nonneg (a := 3*x-4*y)
  grind

/-- The drift on the seven links, with x² the sum of the seven
weights and y² = 14 S² z. -/
theorem sevenLinkDrift (x y : R) :
    2*x*y ≤ x^2+y^2 := by
  have := OrderedRing.sq_nonneg (a := x-y)
  grind

/-- All-volume comparison conditional on the displayed analytic estimates.
The crossing hypothesis is the sole use of continuity. It follows for an
actual continuous nonnegative row function r on [0,l] with r(0) = 0. -/
theorem fromAnalyticEstimates (l E D B G : R) (s r p : R → R)
    (_hl : 0 ≤ l) (hu : 24*l ≤ 1)
    (est : ∀ u : R, 0 ≤ u → u ≤ l →
      0 ≤ s u ∧ 3*s u ≤ 2*u + 20*u*s u ∧
      12*p u ≤ 12*(u+r u)^2 - u^2 + 4*(u+r u)*(2*u+3*r u) ∧
      9*r u ≤ 24*p u + 48*u*s u)
    (crossing : 1 ≤ 21*r l → ∃ u, 0 ≤ u ∧ u ≤ l ∧ 21*r u = 1)
    (he : 0 ≤ E) (cost : 7*E ≤ 18*D)
    (response : 3*B ≤ (5*l+6*r l)*E)
    (balance : G = D-B) :
    21*r l < 1 ∧ 196*B ≤ 83*D ∧ 113*E ≤ 504*G := by
  have hr : 21*r l < 1 := by
    apply Classical.byContradiction
    intro h
    obtain ⟨u, hn, hb, hu1⟩ := crossing (by grind)
    obtain ⟨hs, hw, hp, hc⟩ := est u hn hb
    exact rowBarrier u (s u) (r u) hn (by grind) hs hw
      (rowPolynomial u (s u) (r u) (p u) hp hc) hu1
  have h1 := OrderedRing.mul_le_mul_of_nonneg_right hu he
  have h2 := OrderedRing.mul_le_mul_of_nonneg_right
    (show 21*r l ≤ 1 by grind) he
  have hs := conditionalGap l (r l) E D B G hu (by grind) he cost response balance
  exact ⟨hr, by grind, hs.1⟩

end PlaquetteGap.Wilson
