# Algebra of interference between Wilson plaquettes

[Lean theorems](lean/Interference.lean) · [Axiom audit](lean/Audit.lean) · [Finite checks](checks/interference.py) · [Build instructions](VERIFICATION.md)

This AI-assisted development is a companion to a working argument for the homogeneous SU(2) Hamiltonian. The four earlier certificates in `Coefficients.lean` concern isolated graphs. This module asks how simultaneous rotations constrain the response of a collective mode. It uses Lean core and a generic ordered commutative ring. No spectral statement on a Hilbert space has been formalised.

## Why three arms matter

For any three real inputs,

$$
(a+b)^2+(b+c)^2+(c+a)^2 = a^2+b^2+c^2 + (a+b+c)^2 .
$$

Two pairs can cancel exactly, forcing a cost on the third. Sum the identity over vector coordinates. The triangle bound uses only Euclidean geometry. SU(2) enters through the Lie bracket in the constraints on the six incident arms and through the two noncommuting plaquette products. The local measurements use

$$
z(P,Q) = 1 - \tfrac12\operatorname{tr}(PQP^{-1}Q^{-1})
=2|\operatorname{Im}P\times\operatorname{Im}Q|^2 .
$$

Three separate tasks are to prove the quaternion identities, to bound the direct mixed derivative of the interaction, and to control the remainder in the logarithm of the vacuum. The third task involves the rest of the lattice.

| Lean declaration or group | What it checks | Additional input in the analysis |
| --- | --- | --- |
| `quaternionGram`, `projectionSquare`, `crossSquare`, `sharedRotation` | Scalar identities for a quaternion pair | Identifying the seven link rotations with the chosen coordinates |
| `sixArmIdentity`, `outerVertex`, `geometricCost` | Sum of twenty squares and incidence arithmetic | Gauge differentiation, comparability of frames and actual degree counts |
| `triangleLoss`, axial and transverse theorems, `contactLoss` | Mode inequalities and their summed consequence | Diagonalisation of the plaquette form and summation on the lattice |
| `regularCorners`, `exceptionalCorner`, `endpointMix` | Endpoint forms and an interpolation step | Applying the matrix inequality to a triple of arms |
| `oneCharge`, `twoCharges`, `fourPrivate`, `noShared` | Constants in the two neighbourhood estimates | Hessian maximum principle and group action at the vertices |
| `driftLoss`, `sevenLinkDrift` | Bounds for two products | The diffusion equation and its time integration |
| `obstruction` | Final scalar comparison for a proposed correlation test | Cycle-space projection and localisation by invariant functions |

## The conditional theorem

For the proposed application, the space is a periodic cubic spatial lattice of side at least seven, with one unit quaternion per link. The kinetic coefficient is one, a link with spin j costs j(j+1), and the same magnetic coefficient $l$ multiplies each term $1-\operatorname{tr}(U_p)/2$. Write $w$ for the logarithm of the vacuum and $L$ for the nonnegative ground-state transform. With $v=Df$ and $Q_{ij}=X_j X_i w$, the intended dictionary is

| Symbol | Intended value |
| --- | --- |
| $E$ | Integrated squared norm of $v$ in the vacuum law |
| $B$ | Twice the integrated quadratic form of the off-diagonal link blocks of $Q$ on $v$ |
| $D$ | Sum of squared single-link generator norms and squared mixed derivatives on ordered distinct links |
| $G$ | Integrated squared norm of $Lf$ |
| $s(l)$ | Maximum norm of a single-link log vacuum gradient |
| $r(l)$ | Maximum off-diagonal row sum of supremum block norms of $Q + V''/3$ |
| $p(l)$ | A bound for the off-diagonal row sums of the products from $QQ^T$ |

The theorem `fromAnalyticEstimates` states its functional assumptions for every parameter $u$ between zero and $l$. With the arguments of $s,r,p$ suppressed, these include

$$
3s\le 2u+20us,\quad
12p\le12(u+r)^2-u^2+4(u+r)(2u+3r),\quad
9r\le24p+48us.
$$

Here the letter $u$ is the running coefficient. The crossing hypothesis expresses the intermediate-value property needed if $r(l)$ reaches or exceeds $1/21$. The comparison also requires $E\ge0$, $7E\le18D$, $3B\le(5l+6r(l))E$ and $G=D-B$.

For $0\le l\le1/24$, the conclusion is

$$
21r(l)<1,\qquad 196B\le83D,\qquad113E\le504G.
$$

The argument uses the failure of the row inequality exactly at $r=1/21$. No estimate on the derivative of the row as volume grows is assumed. The analytic estimates for a Wilson vacuum, the spectral interpretation and any passage to a continuum theory remain outside the Lean proof. The coefficient range is sufficient for this comparison and has no proposed physical significance.

## A limitation on extending this proof

The direct Wilson term loses strength at noncommuting plaquettes. The signed correlations between paths on different links also enter the energy balance. Bounds on their ratio to gradient energy alone are vulnerable to highly oscillatory test functions supported near exceptional configurations. Retaining the full derivative cost or restricting the test to slow modes changes that problem. Universal contraction at each finite coefficient is unresolved in this work.
