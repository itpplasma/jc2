# Variational compactness and mixed generating-function caustics

22 September 2026. **AUTHOR-PROOF; independent review required.**
Source revision: `f43084fb6918dff2ad4623461d145d5da48d1c9d`.
Owner: `variational_hamilton_jacobi_max`. No authoritative state is changed.

## Frontier packet

- **Terminal claim:** the four polynomial inverse identities for every plane
  polynomial Keller pair over `C`, or an exact polynomial counterexample.
- **Original carrier:** `X=A2_(x,y)`, `F=(P,Q)`, `J(P,Q)=1`, and the literal
  inclusion `C[P,Q] subset C[x,y]`. Scaling one output reduces any nonzero
  constant Jacobian to this convention.
- **Established:** the graph is an exact algebraic Lagrangian in the product
  with form `dP wedge dQ-dx wedge dy`; its target projection is a local
  isomorphism. There is a polynomial `H` with `dH=P dQ-x dy`.
- **Proposed implication tested:** these facts supply either one global
  mixed generating-function chart, or compactness/uniqueness for a
  variational action that recovers the inverse.
- **Falsifier/checkpoint:** one polynomial automorphism defeats every mixed
  linear chart. For the actual polynomial pair, zero-level compactness of
  the stationary-constraint action is exactly absence of a nonproper value.
- **Forbidden inference:** nondegenerate stationary points, exact action,
  strict plurisubharmonicity, or uniqueness of a local trajectory does not
  establish global compactness or uniqueness of its inverse sheet.

The information beyond the closest controls is the all-linear-polarizations
quantifier in Section 2 and the exact variational/nonproperness equivalence
in Section 3. This is not a new period, native finite-jet, or retained-pole
test. The consumer is a proposed Hamilton--Jacobi proof: it must supply the
missing global hypothesis identified here from the joint polynomial source.

## 1. Exactness and its precise limitation

Let `lambda=x dy`. On the graph of a normalized Keller pair,

```text
beta = P dQ-x dy,
d beta = dP wedge dQ-dx wedge dy = 0.
```

The polynomial Poincare formula supplies a polynomial primitive: if
`beta=A dx+B dy`, take

```text
H(x,y) = integral_0^1 [x A(tx,ty)+y B(tx,ty)] dt.
```

This is coefficientwise integration of a polynomial over characteristic
zero. It says nothing about descent of `H` to a mixed set of coordinates.
The source projection of the graph is an isomorphism by its definition.
Its target projection is precisely `F`, whose global injectivity is the
question. Moreover, a fibre of the ambient target projection is a symplectic
source plane, not a Lagrangian cotangent fibre. The target projection is not
automatically a configuration-space projection of a generating function.

There is a whole-plane holomorphic control with even stronger exactness:

```text
E(x,y) = (x exp(-y), exp(y)).
```

It has Jacobian one and satisfies `E_1 dE_2=x dy` identically, so `H=0` is
a polynomial primitive. Nevertheless `E(x,y+2 pi i)=E(x,y)`, and its image
is `C times C*`. Thus exactness, the whole simply connected source plane,
and a polynomial action primitive do not imply injectivity in the
holomorphic category. This is not a polynomial Keller counterexample:
both output functions are outside the literal polynomial ring.

The distinction is real even in this special case. If polynomial `P,Q`
satisfy `P dQ=x dy`, then `P Q_x=0` gives `Q=q(y)` and `P q'(y)=x`.
Divisibility in `C[x,y]` forces `q'` to be a nonzero constant `c`, so
`P=x/c`, `Q=cy+d`. No argument here makes the general action primitive
zero by a lawful target change.

## 2. Every mixed linear projection can have caustics

**Theorem 1.** There is a polynomial symplectic automorphism of the plane
for which every projection consisting of one nonzero linear source
coordinate and one nonzero linear target coordinate has a critical point.
This remains true after arbitrary invertible affine linear changes of the
source and target coordinates.

Define

```text
a=x+y^2,       b=y+a^2,
P=a+b^2,       Q=b.
```

These are three elementary symplectic shears. An explicit polynomial
inverse, for target coordinates `(r,s)`, is

```text
A=r-s^2,       Y=s-A^2,       X=A-Y^2.
```

The four inverse compositions follow by reversing the three substitutions.
Its exact graph action is

```text
H=(y^3+2a^3+b^3)/3,
P dQ-x dy = dH.
```

Indeed the three successive Liouville changes are respectively
`d(y^3/3)`, `d(2a^3/3)`, and `d(b^3/3)`.

Take arbitrary nonzero vectors `(u,v)` and `(alpha,beta)`. The Jacobian of
the mixed projection

```text
(x,y) |-> (u x+v y, alpha P+beta Q)
```

is `u(alpha P_y+beta Q_y)-v(alpha P_x+beta Q_x)`. Its relevant leading
terms, for ordinary total degree, are

```text
P_y = 8 y^7 + lower total degree,
P_x = 4 y^6 + lower total degree,
Q_y = 4 y^3 + lower total degree,
Q_x = 2 y^2 + lower total degree.
```

If `alpha!=0` and `u!=0`, the mixed Jacobian has leading term
`8u alpha y^7`. If `alpha!=0` and `u=0`, then `v!=0` and its leading term
is `-4v alpha y^6`. If `alpha=0`, then `beta!=0`; the corresponding leading
terms are `4u beta y^3` or `-2v beta y^2`. Thus the mixed Jacobian is a
nonconstant polynomial in every case. Over `C` it vanishes somewhere.
Affine constants do not affect this calculation, proving the theorem.

A classical mixed generating function valid smoothly on the entire graph
would need its chosen mixed variables to give local coordinates everywhere.
The theorem excludes that prerequisite for every fixed linear choice in
this example. It does not exclude a local atlas, nonlinear polarizations,
or generating families with auxiliary variables. It also does not signal
failure of the target projection: this `F` is explicitly an automorphism.

## 3. A polynomial stationary action exposes the exact compactness gap

For an actual normalized polynomial Keller pair and a target point
`c=(r,s)`, introduce independent multipliers `w=(u,v)` and set

```text
Phi_c(z,w) = u(P(z)-r)+v(Q(z)-s),       z=(x,y).
```

This is a stationary-constraint action, not an assertion that the graph has
a global classical mixed generating function. It is also the doubled
Hessian potential already present in the immutable target, with linear
terms subtracted.

**Theorem 2.** Its critical points are precisely

```text
Crit(Phi_c) = {(z,0): F(z)=c}.
```

Every critical value is zero. Its complex Hessian determinant is one
everywhere on `C4`, not just at the critical points. Finally, the following
are equivalent:

1. `c` is not a nonproper value of `F`.
2. Every sequence with `Phi_c -> 0` and `d Phi_c -> 0` has a convergent
   subsequence in `C4`.
3. Every sequence with `d Phi_c -> 0` has a convergent subsequence in `C4`.

Here a nonproper value means that some `||z_j|| -> infinity` satisfies
`F(z_j)->c`. Norms are ordinary Euclidean norms. Condition 2 is the exact
zero-level Palais--Smale compactness condition being tested, with no
unstated coercivity hypothesis.

**Proof.** Differentiation gives

```text
partial_w Phi_c = F(z)-c,
partial_z Phi_c = DF(z)^T w.
```

Since `DF` is invertible everywhere, these vanish exactly at the claimed
points. In the `(z,w)` order, the Hessian is

```text
[ u Hess(P)+v Hess(Q)    DF^T ]
[        DF                0 ].
```

Swapping its two blocks of columns has sign `(-1)^4=1` and produces a
block triangular matrix with diagonal blocks `DF^T,DF`. Its determinant
is therefore `(det DF)^2=1`.

If `c` is a nonproper value, take the defining escape sequence and put
`w_j=0`. Then `Phi_c(z_j,0)=0` and `d Phi_c(z_j,0)=(0,F(z_j)-c)->0`, so
Condition 2 fails.

Conversely assume Condition 1, and let `d Phi_c(z_j,w_j)->0`. Then
`F(z_j)->c`. The sequence `z_j` is bounded, since otherwise a subsequence
would be a defining escape sequence for `c`. On its compact closure,
`DF(z)^{-T}` is bounded. The second derivative equation consequently gives
`w_j=DF(z_j)^{-T} partial_z Phi_c(z_j,w_j)->0`. The sequence in `C4` is
bounded and has a convergent subsequence. This proves 1 => 3 => 2 => 1.

Thus uniform validity of this compactness condition for all target points
is equivalent to properness of `F`: a bounded-image escaping sequence has
a convergent target subsequence, and a proper map has no such sequence.
Nondegeneracy, polynomiality of the action, and constant Hessian determinant
have already been proved before this missing condition is supplied.

## 4. Positive complex Hessians do not provide real convexity

Another natural action on the actual source is

```text
Psi_c(z) = (1/2) ||F(z)-c||^2.
```

Its real critical points are exactly `F^{-1}(c)`. At each such point its
real Hessian is `DF_R^T DF_R`, positive definite. Its complex Levi matrix
everywhere is `(1/2) DF^* DF`, also positive definite, with determinant
`1/4`. These statements follow directly by differentiation and `det DF=1`.

However, requiring `Psi_c` to be real convex for every `c` forces `F` to
be affine. For a real tangent vector `v`, its second directional derivative
at `z` is

```text
||DF_R(z)v||^2 + Re <D^2F(z)[v,v], F(z)-c>.
```

If `D^2F(z)[v,v]` were nonzero, choosing
`c=F(z)+t D^2F(z)[v,v]` with large positive real `t` would make the
expression negative. Hence uniform convexity implies all second
derivatives vanish, by polarization. Conversely an affine local
isomorphism gives strictly convex quadratic actions.

Even the polynomial shear `F=(x+y^2,y)` fails real convexity: for `c=0`,
restricting to the real plane, the Hessian of `Psi_0` at `(-1,0)` is
`diag(1,-1)`. This map nevertheless has an explicit polynomial inverse.
Strict plurisubharmonicity is therefore not a replacement for real
convexity in a least-action uniqueness argument.

Coercivity of `Psi_c` is precisely properness of `F`, for any fixed `c`.
If properness is supplied, the usual conditional suffix survives: a proper
local isomorphism onto `C2` is a covering (its image is open and closed),
and connectedness of the source and simple connectedness of the target
make its degree one. The reviewed actual-source finite-normalization
interface then yields the polynomial inverse. No such properness producer
is supplied by the actions above.

## 5. Dimension guard and relation to the existing controls

For the polynomial three-dimensional map `G` in
`docs/control-normalization.md`, `det DG=-2` and the displayed three
distinct source points have the same image. Its cotangent lift is

```text
(q,p) |-> (G(q), DG(q)^(-T) p).
```

The inverse derivative matrix is polynomial by the adjugate formula. Thus
this is a polynomial map on `C6`. It preserves the canonical Liouville form
exactly, since `(DG^{-T}p)^T dG=p^T dq`, and its Jacobian is one. The
three source points, with zero covector, remain a collision. Hence a
dimension-independent inference from polynomial exact symplecticity or
variational stationarity to invertibility is false. This uses the
repository's explicit higher-dimensional control, not a plane example.

The unchanged reviewed R28 native-jet theorem already gives polynomial
gauges at every finite variational order; it does not supply global
compactness. The retained-pole classification already separates global
polynomiality of the mate from local exactness. The exact multi-place
curve controls already show that a polynomial primitive can annihilate
the entire Liouville class on a positive-genus embedded curve. None is
reopened or strengthened into a source theorem here.

The new scoped conclusion is narrower: a single mixed linear
Hamilton--Jacobi chart is not automatic even for polynomial automorphisms,
and the explicit polynomial stationary action requires exactly the
nonproper-value exclusion that the inverse problem lacks. Any continuation
needs a genuinely plane-specific argument using both whole-plane
polynomial outputs to produce compactness, or another global constraint.
Local causality or noncrossing does not compare distinct inverse sheets.

## Verification and handoff

`check_exact.py`, run with the repository's `.venv/bin/python`, checks the
three-shear Jacobian, all four explicit inverse identities, both coefficients
of the graph-action differential, a deliberately wrong action coefficient,
the stationary-action Hessian determinant, and the negative real-convexity
control. The explicit inverse is the independent behavioral oracle for
the automorphism claim. The all-polarization and compactness quantifiers
are proved above, not extrapolated from a bounded computation.

```text
MODE / RESULT: FALSIFY + exact reformulation; AUTHOR-PROOF.
CLAIM AND SCOPE: Theorems 1 and 2, plus the uniform-convexity lemma.
FIRST GAP: derive global compactness from the actual plane polynomial pair.
SURVIVING CONDITIONAL SUFFIX: proper local isomorphism -> polynomial inverse.
NON-CLAIMS: no JC2 proof, plane counterexample, flow representation,
            completeness theorem, or independent review.
NEXT DISTINCT ACTION: audit these exact quantified claims; continue only
                      with a plane-specific compactness producer or a
                      nonlinear generating atlas controlling infinity.
```
