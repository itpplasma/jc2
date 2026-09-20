# Audit: southwest-corner proof does not exclude RNS

20 September 2026. **NEGATIVE CONTROL / PROPOSED TERMINAL PROOF REJECTED.**
Base inspected: main@c3b7ffb74f5491c5a6618d31db7417be372f5eed.

The proposed theorem claiming universal exclusion of the rectangular monomial
residual equation

    H^(r-1) J(H, r V - beta s H^(s-r) U) + J(U,V) = 1,
    H = x^u y^v

is not proved by the supplied southwest-corner argument. This equation remains
the canonical open node RNS_RECTANGULAR_RESIDUAL. No JC2 conclusion is
promoted.

## 1. Valid support and image statement

For H = x^u y^v with u,v > 0,

    D_H(x^i y^j) = (u j - v i) x^(i+u-1) y^(j+v-1).

Hence H^(r-1) Im(D_H) is supported in

    a >= r u - 1,    b >= r v - 1,

and its coefficient on the resonant line

    u (b+1) = v (a+1)

vanishes. The literal southwest corner (r u - 1, r v - 1) would have to come
from the constant monomial of the Hamiltonian input and is absent because
D_H(1) = 0. Thus every RNS solution satisfies

    [x^(r u - 1) y^(r v - 1)] (J(U,V) - 1) = 0.

This necessary condition is not contradictory.

## 2. Exact falsifier to the claimed corner-forcing step

Take H = x y^2, (u,v) = (1,2), (r,s) = (2,3), and

    U = x,    V = y + x^2 y^4.

The literal rectangular support conditions hold:

    supp(U) is contained in [0,2] x [0,4] minus {(2,4)},
    supp(V) is contained in [0,3] x [0,6] minus {(3,6)}.

Directly,

    J(U,V) = 1 + 4 x^2 y^3.

The proposed southwest corner is (r u - 1, r v - 1) = (1,3), but
[x y^3](J(U,V)-1) = 0. The first nonconstant monomial is instead at (2,3).

This is also an exact quotient/image control. Since D_H(2x) = -4 x y,

    H D_H(2x) = -4 x^2 y^3,

and therefore

    H^(r-1) D_H(2x) + J(U,V) = 1.

What fails in this control is the crucial RNS coupling

    W = r V - beta s H^(s-r) U.

For the displayed (U,V), the Hamiltonian input W = 2x is not of this coupled
form for any scalar beta. A successful RNS proof must use this coupling
essentially; support of H^(r-1) Im(D_H) alone cannot close the equation.

## 3. Why maximal/minimal exponents do not force the corner

A Jacobian coefficient at (A,B) is a sum over every pair of source monomials
x^i y^j in U and x^k y^ell in V with

    i + k - 1 = A,    j + ell - 1 = B,

weighted by i ell - j k. Rectangular support does not impose an ordering that
forces the first nonconstant coefficient after the constant to lie at one
prescribed southwest corner. Individual pairs may be absent, determinants may
vanish, and contributions may cancel. The displayed control realizes this
failure exactly.

The repository's previous CAS/dual-certificate programme reached the same
boundary: fixed-support families admit exclusion certificates, but no
support-independent correction row was extracted.

## 4. The primitive-to-monomial reduction is unsupported

The statement that every primitive positive hyperbolic homogeneous A can be
polynomially reduced to x^u y^v is false in this form. For the weight
w(x) = -1, w(y) = 1, take

    A = y (1 + x y) = y + x y^2.

This is homogeneous of positive weight, primitive, not a proper power, and not
a coordinate: its zero fibre is reducible, with disjoint components

    {y = 0},    {1 + x y = 0}.

For a monomial x^u y^v with u,v > 0, the two reduced components {x=0} and
{y=0} intersect. A polynomial automorphism preserves irreducible-component
incidence, so no polynomial source automorphism sends A, up to a nonzero
scalar, to x^u y^v. Birational or Laurent monomialization is not a legal
replacement.

## 5. The fixed positive-degree defect is not eliminated

The exceptional degree-nine root c in

    T = C[a,b,c^2,c^3,a c,b c]
      contained in C[a,b,c]/(a c^2 - b^3 - a^4)

is not covered by the failed monomial theorem, and no bridge identifies it
with a monomial RNS root. It remains at its previously recorded scope.

## 6. Existing stronger RNS structure

The repository has already pushed the monomial RNS problem beyond the raw
southwest support test. At current reviewed or author scopes it has:

1. the exact all-row native generating recurrence;
2. the inhomogeneous endpoint ODE;
3. a common perfect-power first signed face for both components;
4. exclusion of the slope-one sector by the Liouville residue;
5. a source-automorphism invariant residue criterion;
6. original polynomial support wedges in the log chart;
7. exact rational and polynomial-one-component controls showing that corrected
   endpoint poles are not enough;
8. the monogenic conductor polynomial, whose unitness remains open.

The proof graph identifies the current terminal bridge as converting this
native/endpoint information into a violation of the original polynomial
support constraints of both components simultaneously (equivalently, an
original affine polar identification or a conductor-unit theorem).

## 7. Exact verdict

The proposed monomial theorem remains OPEN. The new draft contributes no
valid terminal exclusion beyond the already known support/resonance
conditions. Its corner-forcing implication is falsified by an explicit
polynomial control satisfying the full quotient/image equation, and its
proposed general monomialization step is false.

**Status:** southwest-corner route closed as insufficient;
RNS/native-to-original support bridge remains the live terminal target.
