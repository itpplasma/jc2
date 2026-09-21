# An affine plane extension with two linked missing disks

21 September 2026. Exact author control over C (all displayed coefficients
are rational). This is NOT a Keller example. It tests the carrier, linking,
Chern and finite-map distinctions in `proof.md`.

## 1. Surface, literal plane, and missing primes

Let

    Y={ (x,y,z) in A3 : xz=y(y^2-1) }.

It is smooth: simultaneous vanishing of the three partial derivatives of
`xz-y^3+y` would force `x=z=0`, `3y^2-1=0`, and `y(y^2-1)=0`, impossible.
As a closed affine surface it is Stein.

The map

    j:A2_(x,t) -> Y,
    (x,t) |-> (x,xt,t(x^2 t^2-1))                       (1.1)

identifies the literal plane with

    X=Y minus (M_+ union M_-),
    M_+={x=0,y=1},     M_-={x=0,y=-1}.

Both M's are disjoint affine z-lines. On `x!=0`, the inverse is `t=y/x`;
near the retained component `M_0={x=0,y=0}` it is
`t=z/(y^2-1)`, by the surface equation. These formulas agree where both
are defined and cover X. Thus this is an open immersion, not merely a
birational parametrization.

## 2. Full trace on the same compactification

The map `(x,y,z)->(x,y)` realizes Y as the blowup of A2 at the three
points `(0,0),(0,1),(0,-1)`, minus the strict transform of `x=0`.
Indeed the blowup of `(x,y(y^2-1))` has the affine chart
`xz=y(y^2-1)`; the omitted chart locus is exactly that strict transform.
The distinct simple roots make the blowup the ordinary blowup of those
three disjoint points.

For a compactification take

    V=Bl_(three points)(P1_x times P1_y),
    B_infty=F_(x=infty) union F_(y=infty)
                           union strict(F_(x=0)).

Write `F_x,F_y` for the two fibre classes, with square zero and
`F_x.F_y=1`, and `E_0,E_+,E_-` for the exceptional classes, each of square
-1. Then the third boundary component has class

    D_0=F_x-E_0-E_+-E_-.

The missing lines compactify to `E_+,E_-`, each meeting D_0 once and
disjoint from every other component of B_infty. Thus the same full-boundary
comparison as in `proof.md` gives a B4 compact core for X and two handles
for Y, with these two missing disks as cocores.

At z=0 the complex normal disks to M_+ and M_- are exactly

    y=+1 or -1,  z=0,  |x|<=epsilon.

In the original plane (1.1), their positive normal-circle boundaries are

    K_+(theta)=(epsilon exp(i theta),
                            epsilon^(-1) exp(-i theta)),
    K_-(theta)=(epsilon exp(i theta),
                           -epsilon^(-1) exp(-i theta)).              (2.1)

They lie on one round source sphere of radius
`sqrt(epsilon^2+epsilon^(-2))`. They are two coherent `(1,-1)` torus
fibres: the negative Hopf link, with linking -1. The source end comparison
can use that sphere, since each annular product collar can be made to
agree with it near these circles. Thus (2.1) describes the actual incoming
attaching link, not only a link inferred from the outgoing boundary.

The compact homology classes dual to the two missing cocores are

    v_+=E_0-E_+,      v_-=E_0-E_-.

They are orthogonal to every B_infty component, and their pairings with
`E_+,E_-` are the identity matrix. They are exactly the images of the
primitive handle basis: writing a class of V as a combination of
`F_x,F_y,E_0,E_+,E_-`, orthogonality to the first two boundary fibres
kills its F coefficients, and orthogonality to D_0 makes the three
exceptional coefficients sum to zero. Hence v_+,v_- give the whole
integral orthogonal complement. The handle classes supply these two
independent classes, so their identification is integral and primitive.

Intersecting them on V determines the FULL actual trace framing matrix:

    Q=[ [-2,-1],[-1,-2] ].                              (2.2)

This computation uses the same compactified carrier, not the determinant
3 of its boundary alone. Its diagonal entries are the individual framings
of the actual negative-Hopf attachment. The capped unknot disks give
embedded primitive spheres of square -2.

## 3. Canonical form and adjunction

The residue form

    omega_Y=dx wedge dy/x

is regular and nowhere zero on Y. Where `3y^2-1!=0`, it equals
`dx wedge dz/(3y^2-1)`; where that denominator vanishes, the surface
equation forces `x!=0`, so the first formula is regular. On X it is
exactly `dx wedge dt`. Thus `K_Y=0` and the inherited Chern vector is

    c=(0,0).                                            (3.1)

Both unknot spheres satisfy adjunction with equality, `-2<=-2`. The
annulus class `v_+-v_-` is another nonzero sphere, but its square is -2,
also allowed. This actual affine surface falsifies any attempted
incompatibility theorem using only smoothness, two missing A1s, a literal
plane complement, linked 2-handles, primitive pairings and Steinness.

## 4. A finite cusp map with both normal indices two

The finite projection

    pi_0:Y->A2_(u,v),        (u,v)=(x,z)

has degree three: y satisfies the monic equation `y^3-y=uv`, and
`C[Y]` is free of rank three over `C[u,v]` with basis `1,y,y^2`.
On X its Jacobian is `3x^2 t^2-1`. The two missing lines map residue-one
and unramified to `u=0`.

Now compose with the finite degree-three polynomial map

    G(u,v)=(P,Q)=(v^2+u, v^3+(3/2)uv).

Its Jacobian in `(u,v)` is `(3/2)u`; the monic relation
`v^3-3Pv+2Q=0`, followed by `u=P-v^2`, proves finiteness and freeness of
rank three. Therefore `pi=G composed with pi_0:Y->A2_(P,Q)` is finite
of degree nine. The ring C[Y], being normal and finite over C[P,Q], is
the actual integral closure in the original plane function field C(x,t).

Put `z=t(x^2 t^2-1)` on X. The resulting exact polynomial pair is

    P=z^2+x,
    Q=z^3+(3/2)xz,
    Jac_(x,t)(P,Q)=(3/2)x(3x^2 t^2-1).                 (4.1)

It is quasi-finite, but not etale. Its complete nonproper divisor is
the cusp parametrized by `(v^2,v^3)`: pi_0 has precisely the omitted
`u=0` line as its nonproper image, and the proper finite G takes that
line to this cusp. Equivalently, an escaping sequence with bounded G-image
has bounded `(u,v)` by properness of G, and must escape through one of
the two omitted lines. This also proves the converse along every point
of the cusp by approaching either missing line in Y from X.

Both M_+ and M_- map to the cusp with normalization parameter z, hence
residue degree one and coprime degrees `(r,s)=(2,3)`. The projection pi_0
is unramified along each, while G has simple ramification along `u=0`;
thus each missing normal index is `e_+=e_-=2`. At z=0 the cusp map has
rank zero, which causes no singularity of Y or either missing line.

The exact lost Keller datum is visible in the volume form:

    pi^*(dP wedge dQ)=(3/2)x(3y^2-1) omega_Y.

Its ramification divisor includes not only M_+ and M_-, but also the
retained line M_0 and the two retained curves `3y^2-1=0`. The divisor of
x is `M_0+M_++M_-`; the divisor of `3y^2-1` is principal as well. Thus
the true canonical class is still zero. Assigning the false vector
`(1-e_+,1-e_-)=(-1,-1)` would discard the retained ramification terms.
In fact it would already falsely violate the -2-sphere adjunction bound.

The actual nonproper cusp complement is also not an etale-cover base:
the retained critical curves have additional branch images. Hence the
whole-Seifert cover/transfer premise and the boundary-only ramification
identity of `proof.md` both fail for the stated reason. This is a hostile
non-Keller control, not a source passport or a counterexample to Theorem T2.

All surface, map and polynomial claims above have direct exact derivations.
The companion script checks the polynomial identities and intersection
arithmetic only; it does not independently verify the topological adapter.
