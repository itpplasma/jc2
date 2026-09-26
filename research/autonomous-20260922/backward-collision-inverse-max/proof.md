# An exact planar collision relation covering every affine line

22 September 2026. Author: Astra Max, `backward_collision_inverse_max`.
Status: **AUTHOR-PROOF**, awaiting fresh independent review. Source base:
`4bf6992e6c5577dfd34301ce336bffeda775a045` in the shared `jc2` checkout.
No unrestricted JC2 conclusion.

## Claim and the bridge tested

For an actual polynomial plane Keller map, its off-diagonal collision
surface is closed and affine, smooth, has étale projections to the original
plane, and has a fixed-point-free swap. The two source area forms agree;
their polynomial primitives differ by an exact form. The differences of
the two source coordinate pairs generate the unit ideal.

These properties, **even with a transitive finite-class equivalence
relation on the entire original plane**, do not force an affine line to
avoid collisions. This note constructs an exact countercontrol whose
secant map to the space of all affine lines is surjective and quasi-finite.
It refutes that proposed geometric bridge. It supplies no pair of global
polynomial invariants with constant Jacobian and is not a Keller map to
the plane.

The consumer remains the actual-source one-line theorem: a polynomial
Keller map injective on one source affine line is an automorphism. The
first missing source input is that the entire relation is the equalizer
of two global source polynomials forming a constant-Jacobian pair.

## 1. The closed affine collision surface

Use original source coordinates `(X,Y)` and the polynomial coordinate

    u = X-Y^2.

Put

    U = {u(u^2-1) != 0} subset A2,
    h(u) = u^2 + u^(-2) + u^2/(u^2-1)^2,
    d(u) = u^2 (u^2-1)^2,
    n(u) = (u^2+1) ((u^4+1)(u^2-1)^2 + u^4).

Thus `n/d=(1+u^2)h(u)`. Define on `U`

    u' = 1/u,
    Y' = -u^2 Y + (1+u^2)h(u),
    X' = u' + (Y')^2.                              (1)

Call this map `tau`. Since `h(1/u)=h(u)`, substitution in (1) gives
`tau^2=id`. A fixed point would have `u=1/u`, whereas `u=+1,-1` are
excluded. Hence `tau` is a free involution of `U`.

Let `D` be its graph in `A2_(X,Y) x A2_(X',Y')`. This graph is **closed
in the full product**, not just in `U x U`. Indeed, writing
`v=X'-(Y')^2`, its complete defining equations are

    u v = 1,
    d(u)(Y' + u^2 Y) = n(u).                        (2)

We have `n(0)=1` and `n(1)=n(-1)=2`, so `gcd(d,n)=1`. The second equation
makes `d` a unit in the quotient, by a polynomial Bézout identity for
`d,n`. The first and second equations then eliminate `v,Y'` and identify
the entire coordinate ring with

    C[u, u^(-1), (u^2-1)^(-1), Y].                  (3)

Conversely (1) satisfies (2), proving the identification without omitting
any components or points. Thus `D` is a smooth closed affine surface,
and both projections to `A2` are open immersions onto `U`, hence étale.
Swapping the two factors of the product induces `tau` on `D`.

Set `DeltaX=X-X'`, `DeltaY=Y-Y'`. On `D` the explicit identity

    1 = [u/(u^2-1)] DeltaX
          - [u(Y+Y')/(u^2-1)] DeltaY               (4)

follows from `u v=1` and `u-v=DeltaX-(Y+Y')DeltaY`. In particular `D`
is disjoint from the diagonal and the difference row is unimodular.

## 2. The area form and its primitive are preserved in the required sense

The change `(u,Y) -> (X,Y)=(u+Y^2,Y)` has determinant one. In `(u,Y)`
coordinates the determinant of (1) is

    (-u^(-2))(-u^2) = 1.

Consequently the two projections pull back `dX wedge dY` to the same
nowhere-vanishing form on `D`.

This control also retains exactness, which preservation of area alone
would not ensure on this punctured chart. Use the polynomial source
primitive

    lambda = -Y du,
    d lambda = du wedge dY = dX wedge dY.

Define the regular function on `U`

    G(u) = u^3/3 + u - u^(-1) - u^(-3)/3 - u/(u^2-1).

Then

    tau*lambda - lambda
      = (1+u^(-2)) h(u) du = dG.                   (5)

The last identity follows by differentiation: both coefficients equal

    u^2+1+u^(-2)+u^(-4)+(u^2+1)/(u^2-1)^2.

Since `lambda=X dY+d(-XY+2Y^3/3)`, (5) also gives exactness for the
standard polynomial source primitive `X dY`. The primitive in (5) is
regular on the closed affine `D`; we do not claim it is the difference
of the pullbacks of a single polynomial on the whole source plane.

## 3. Every affine line has a finite, nonempty collision set

A point of `D` determines the affine line through its two distinct source
points. This defines a regular secant map

    sigma : D -> L = P2_dual minus {[0:0:1]}.

In homogeneous line coefficients it is

    (X,Y,X',Y') |-> [Y-Y' : X'-X : X Y'-X' Y].

There are no base points by (4). It factors through the free swap.

### Horizontal lines

For every `k in C`, set `Y=k` and `u=i`. Formula (1) gives

    (X,Y)=(i+k^2,k),
    (X',Y')=(-i+k^2,k).

Thus every horizontal line has a genuine collision. Its complete
collision condition is

    (1+u^2)(h(u)-k)=0.

This has finitely many solutions in `u`, because `h` is a nonconstant
rational function. Each determines the pair uniquely.

### All remaining lines

Write any nonhorizontal line uniquely as

    X+bY+c=0.

Its first incidence equation in `(u,Y)` is the monic quadratic

    f(Y) = Y^2+bY+u+c=0.                           (6)

Put `N=n-u^2 d Y`, so that `Y'=N/d`. Multiplying the second incidence
equation by `d^2` gives the polynomial

    g(Y) = N^2+b d N+d^2(u^(-1)+c).                (7)

The term `d^2/u=u^3(u^2-1)^4` is polynomial. Reducing (7) modulo (6)
gives `g=A Y+B`, where

    A = -u^2 d (2n+b d(u^2+1)),
    B = n^2-u^4 d^2(u+c)+b d n+d^2(u^(-1)+c).

The exact resultant, or the norm in the rank-two algebra defined by
(6), is therefore

    R_(b,c)(u) = B^2-b A B+(u+c) A^2.              (8)

Here `deg_u d=6`, `deg_u n=10`, both are monic, `deg_u A=18` with
leading coefficient `-2`, and `deg_u B=20` with leading coefficient `1`.
Thus for **every** `b,c in C`, (8) is monic of degree 40: its three
summands have degrees 40, at most 38, and 37 respectively. Moreover

    R_(b,c)(0)=1,
    R_(b,c)(1)=R_(b,c)(-1)=16.                    (9)

Indeed at these three values `d=0`, hence `A=0`, `B=n^2`.

The fundamental theorem of algebra gives a root `u0` of (8), and (9)
ensures `u0 != 0,+1,-1`. Since (6) is monic in `Y`, vanishing of its
resultant with (7) gives a common complex root `Y0`. All denominators
in (1) are nonzero at `u0`. Equations (6)-(7) therefore give two actual,
distinct points on the prescribed line. Nothing is inferred from a
bounded numerical search.

Conversely every collision on this line has `u` among the finitely many
roots of (8), with at most two `Y` values for each `u`. Its full collision
set is consequently finite. This proves that `sigma` is surjective and
quasi-finite. The same holds for the unordered secant map

    D/<swap> -> L,

because the free finite quotient exists for the affine `D`, and its
fibers are the finite unordered collision sets.

## 4. Which full-relation properties are retained, and which are absent

This is stronger than a correspondence lacking transitivity. Define on
the **whole original affine plane**

    R = diagonal_(A2) disjoint-union D.             (10)

Both summands are closed in `A2 x A2`, and they are disjoint by (4).
Therefore (10) is a closed affine reduced relation. Each projection is
étale. The associated equivalence classes are precisely

    {p,tau(p)} for p in U;
    {p}        for p outside U.

Thus reflexivity, symmetry and transitivity all hold. Scheme-theoretic
composition also holds: the four open-and-closed components of
`R x_(A2) R` are the two identity compositions, the composition on
`D x_(A2) D` equal to the diagonal by `tau^2=id`, and the diagonal
composition itself. The generic class has size two, and every class is
finite. The relation maps to the full source product as a closed
immersion. There is no omitted closure or transitivity hypothesis in
this control.

The projections of (10) are **not finite morphisms**: their `D` component
is the nonclosed open immersion `U -> A2`. Quasi-finite étale projections
are the hypotheses inherited from a possibly nonproper Keller map;
finite classes must not be confused with a finite morphism.

What has not been supplied is a pair

    P,Q in C[X,Y],  J(P,Q) in C*,

whose **entire** fiber-product equivalence relation is (10). In
particular no invariant-ring assertion

    C[P,Q] = {f in C[X,Y] : f(p)=f(q) on R}

or polynomial generation of an appropriate target ring is established.
The rational involution and the finite affine quotient `U/<tau>` are
not substitutes for that literal polynomial target. Nor does exactness
of (5) produce the special primitive obtained from an actual polynomial
pair: if `dH=P dQ-kappa X dY`, then equality of `P,Q` on collisions
forces the primitive to be `(H(p)-H(q))/kappa`.

Thus this control refutes only the implication from the listed collision
geometry to an injective affine line. It does not refute a theorem that
uses the additional global polynomial pair, its literal invariant ring,
or this special polynomial coboundary condition.

## 5. Actual-source consumer, higher-dimensional control, and provenance

For an actual plane Keller map, each affine-line restriction is an
immersion and is finite onto its curve image. Its normalization is an
affine line: the polynomial parametrization extends to a finite map
`P1 -> P1`, with the unique point at infinity having a unique preimage.
If the parametrization had degree greater than one onto the
normalization, it would factor through a polynomial of degree greater
than one, whose derivative vanishes somewhere over `C`. This contradicts
immersion. The restriction is therefore birational onto its image.
The finitely many singular points of that image account for all
off-diagonal pairs. This justifies quasi-finiteness of the actual secant
map, without asserting properness.

The reviewed Gwozdziewicz consumer says that if any one actual source
affine line has no collisions, the Keller map is a polynomial
automorphism. Its primary two-page proof and exact hypotheses were read:
J. Gwozdziewicz, *Injectivity on one line*,
arXiv:alg-geom/9305008v1, Theorem 1.1,
<https://arxiv.org/pdf/alg-geom/9305008>.
The repository's scoped consumer and review are
`research/frontier-parallel-20260920/E-SPECIAL/06-integral-centroid-symmetry-descent.md`
and `07-luna-review-centroid.md`. The generic-symmetry producer there
remains open and is not repeated here.

The original polynomial three-dimensional hostile control, with
constant Jacobian `-2` and three distinct points in one fiber, was loaded
from `docs/control-normalization.md` and
`research/cx-20260910/README.md`, and its primary source was checked:
S. Gao, arXiv:2608.00222v1, Section 3.4,
<https://arxiv.org/html/2608.00222v1>.
No dimension-independent injective-line consumer is used. In dimension
three the collision locus has dimension three while the space of affine
lines has dimension four, so its secant image cannot contain a general
line. The one-line consumer is specific to dimension two. The new
control in this note is itself two-dimensional and strengthens the
falsification of a purely intrinsic secant argument.

The old off-diagonal-idempotent and coefficient-adic escape deductions
in `research/stafford-generalization-20260909/DIAGONAL.md` and
`ATTEMPT.md` were read and are not claimed as new. A repository search
found no earlier theorem about this secant-line map; no global novelty
claim is made.

Run the accompanying `exact_oracle.py` with the existing project Python
environment. It checks the formulas directly over rational-function
fields and independently computes the resultant from (6)-(7), rather
than assuming (8). It also checks the whole-plane diagonal-disjointness
certificate, an exact line witness, and the failure of fixed-point
exclusion when the pole term is deliberately removed. A fresh
independent mathematical audit is still required before promotion.

The surviving task is an actual polynomial-source producer that uses
information absent from this relation. This note does not prove the
existence of an injective line, source-coordinate recovery, any of the
four unrestricted polynomial inverse identities, or a JC2 counterexample.
