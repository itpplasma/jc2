# The nonlinear paraboloid admits no dominant plane map

22 September 2026. AUTHOR-PROOF; independent review of this continuation
pending. Source base: `abd26e9aa9fcd5307e6dcbdd0e12f73a166cf45c`.
The unchanged [cover proof](cover.md) has an independent scoped pass in
[its review](review-astra/review.md). The present new implication is not
part of that review.

**Theorem.** For the displayed three-dimensional polynomial map, the smooth
surface `S={c-b^2=0}` admits no dominant morphism from `A^2_C`. In particular,
neither S nor its normalized square-root cover T has a polynomial plane
parametrization, even if ramification is allowed. This rules out extracting
a plane Keller counterexample from this precise nonlinear target slice.

The obstruction is a regular, nonzero logarithmic two-form on T, together
with an explicit lifting argument for any putative plane map to S. A
nontrivial finite etale cover by itself would not give this conclusion.

## Carrier and reviewed inputs

The source coordinates are x,y,z. Set h=1+xy and

```text
a=h^3 z+y^2 h(4+3xy),
b=y+3x h^2 z+3xy^2(4+3xy),
c=2x-3x^2 y-x^3 z,
K=2-3xy-x^2 z.
```

The exact identities in `docs/control-normalization.md` give
`J(a,b,c)=-2` and `c=xK`. The reviewed cover proof establishes that S is
smooth and irreducible, `(a,b):S -> A^2` is etale, and

```text
T = Spec O(S)[r,q]/(r^2-x, rq-b, q^2-K)
```

is a smooth connected finite etale cover of degree two. Its r=0 boundary
consists of both reduced lines `x=y=r=b=0, q^2=2`, with z arbitrary.
They remain part of T throughout this proof. Pullbacks of source functions
to T retain their names. In particular `da wedge db` is nowhere zero on T.

Choose a constant k in C with k^2=6, and define regular functions on T by

```text
v = 3q^2 h-2,
U = v+kq,
V = v-kq.
```

The decisive identity of rational two-forms is

```text
dU wedge db / (U b) = (k/2) r^3 da wedge db.             (1)
```

The right side is globally regular. Establishing (1) in the function
field therefore extends the form across every divisor, including U=0,
q=0, and both r=0 boundary lines.

## Derivation of the logarithmic identity

On the dense open set x!=0, put t=h/x. The original map identities,
restricted to c=b^2, are

```text
b^2 t^3-2t^2+bt-2a=0,
D=3b^2 t^2-4t+b=2/x,
v=3b^2 t-2,
q^2=b^2/x.
```

Let delta denote differentiation with respect to a while b is fixed in
the function field of T. This is defined because the etale coordinates
(a,b) give a basis of differentials. Differentiating the first identity
gives `delta(t)=2/D=x`. Consequently

```text
delta(v)=3b^2 x=3x^2 q^2,
delta(x)=-v x^3,
delta(q)=(v/2) x^2 q.
```

For the middle equation, use `D_t=6b^2 t-4=2v` and x=2/D. For the last,
differentiate `q^2=b^2/x`. These are function-field calculations and do
not assert that t is regular at x=0. Since k^2=6,

```text
delta(U)=3x^2 q^2+(k/2)v x^2 q
        =(k/2)x^2 q U
        =(k/2)r^3 b U.
```

Wedge dU with db in the differential basis da,db to obtain (1).
This also proves the polynomial identity
`dU wedge db=(k/2)r^3 b U da wedge db` everywhere on the smooth T.

The expression is nonzero. Indeed direct substitution using D=2/x gives

```text
UV = v^2-6q^2 = 4-3b^3.                              (2)
```

The function b is nonconstant, as (a,b) are etale coordinates. Hence
U and V are nonzero in the function field. The functions r and b are
also nonzero, and `da wedge db` is nonzero. Equation (1) therefore shows
that U,b are algebraically independent.

No boundary component is discarded by the calculation. Along r=0,
v=4 and `UV=4`, and the extension in (1) vanishes to order three on
each boundary line. Along q=0, one has b=0, x!=0, h=-1/2 and U=V=-2;
the right side of (1) is still regular. Along U=0, (2) gives
`b^3=4/3`, so b is nonzero, and the same global identity supplies the
extension. These observations are consistent checks; global regularity
already follows from the right side of (1).

## Why the plane cannot dominate T

We use the polynomial logarithmic-form obstruction already independently
reviewed for the affine slices; its short proof is included here.

If P,Q in C[s,t] are algebraically independent and
`dP wedge dQ/(P Q)` is regular on A^2, then

```text
J(P,Q)=P Q R
```

for a polynomial R. Characteristic zero and algebraic independence give
`J(P,Q)!=0`, so R!=0. Total degrees would then satisfy both

```text
deg J(P,Q) <= deg P+deg Q-2,
deg(P Q R) >= deg P+deg Q,
```

a contradiction. This is the plane-specific step.

A dominant morphism `A^2 -> T` would pull U,b back to algebraically
independent polynomials. The globally regular form (1) would pull back
to their logarithmic two-form, contradicting this degree argument. No
etaleness assumption on the proposed plane morphism is used.

## Every dominant plane map to S lifts to T

Suppose `phi:A^2 -> S` is dominant. Write X,Y,Z,B,K0 for the polynomial
pullbacks of x,y,z,b,K. The equations of S give

```text
X K0=B^2,
K0=2-X(3Y+XZ).
```

Thus `(X,K0)=(1)` in C[s,t]. Dominance ensures that X,K0,B are nonzero.
In this unique factorization domain, each irreducible factor of X occurs
with an even exponent: it cannot divide K0, and its exponent in B^2 is
even. The same holds for K0. All nonzero constants have square roots in
C, so there are polynomials R,Q with `R^2=X` and `Q^2=K0`. The domain
identity `(RQ)^2=B^2` gives RQ=B after changing one sign if necessary.
These equations define a morphism `psi:A^2 -> T` lifting phi.

The lift is dominant: if the closure of its image had dimension less
than two, its image under the finite map `T -> S` could not be dense in
the two-dimensional S. This contradicts the preceding exclusion of
dominant plane maps to T and proves the theorem.

Unit and zero specializations do not create exceptions. A dominant phi
cannot make the nonzero functions X or B vanish identically, or make the
nonconstant x or b constant. The square-factor argument itself permits
nonzero constant X or K0. A dominant lift cannot make U or b constant,
because they are algebraically independent on T. Maps with image a curve
or a point are outside the theorem and are not excluded.

## Exact checks and scope

The companion `check-continuation.sage` verifies the original map and
computes its lifted a-derivation directly from the inverse Jacobian,
independently of the t-coordinate calculation. In the full original
polynomial ring, before restricting to S, it checks

```text
delta(x)=-v x^3,
delta(K)=v x^2 K,
delta(v)=3x^2 K,
v^2-6K=4-3bc,
```

with v=3Kh-2. It also checks the logarithmic factorization, both retained
boundary types, and a deliberately incorrect square-root coefficient.
Identity-plane and dependent-function controls delimit the degree lemma.
The calculation uses exact rational arithmetic and Q(k), k^2=6; no finite
search or numerical extrapolation supplies the universal conclusion.

Executed on 22 September 2026: the companion checker exited zero and
reported `PASS: original derivation, logarithmic identity, full boundary, and controls`.

The only retired construction is a dominant polynomial plane map into
this particular nonlinear slice (or T). Other nonlinear target slices,
rational or holomorphic parametrizations, arbitrary bracket-one pairs
on the separate Danielewski surface, and unrestricted JC2 remain outside
the theorem. The recorded three-point collision on S is genuine but
cannot be transferred to a plane source through the ruled-out map.
No claim of novelty, independent review of this continuation, or JC2
resolution is made.
