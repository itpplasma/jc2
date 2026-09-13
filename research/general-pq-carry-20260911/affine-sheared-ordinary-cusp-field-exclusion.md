# The complete affine-sheared ordinary cusp field has only one source generator

13 September 2026. PROVED HERE at the complete-field scope below;
independent Astra/max audit PASS. Frozen mathematical base:
`1f414a95d157b598a5f718825de0e6132bea8f3e`; see
`source-reduction-wave-independent-review.md`. This complements
`canonical-cusp-field-exclusion.md`; neither theorem infers a global
factor from a local cusp.

## Claim and named prediction

Use the actual original chart

    r=x*y^3-c*y, w=1/y, c!=0,
    A=C[x,y] intersection C[r,w].

Let a be arbitrary and e,lambda be nonzero complex numbers. Set

    t=r-a+e*w,
    U=t^2+lambda*w,
    V=t*w+2*t^3/(3*lambda),
    M=C(U,V).

The full source intersection is a polynomial ring in ONE explicit element:

    A intersection M=C[H].                              (1)

In particular M cannot contain the target field of any actual polynomial
Keller pair. Component degrees p,q are unrestricted. The e=0 stratum is
covered by the earlier canonical-cusp theorem, with its different exact
intersection C[Z,UZ,U^2Z]. Together the results cover EVERY affine shear
t=r-a+e*w of the complete ordinary cusp factor.

Prediction before the full-parameter computation: after canceling the
positive source powers in a monic quadratic-in-V and cubic-in-U element,
its source residue is an affine nonconstant function of x. Its monic
quadratic relation then gives two basis sectors with different pole parity,
forcing (1). The computation suggested the coefficients below; the
polynomial identities and basis proof supply all parameter quantifiers.

## 1. Exact generator and its original expression

Define

    D=V^2-4*U^3/(9*lambda^2),
    alpha=1/(3*e^2),
    beta=a*lambda/e^2-lambda^2/(3*e^3),
    gamma=(a^2*e-a*lambda+2*c*e^2)/(3*e^3),
    H=D+alpha*U^2+beta*V+gamma*U.                        (2)

This H is monic of degree two in V over C[U]. Its ORIGINAL pullback is a
polynomial, with

    H(x,0)=(2*e/3)*x+C0,
    C0=(-a^3*lambda-3*a*c*e*lambda+3*c^2*e^3
          +3*c*lambda^2)/(9*e^3).                       (3)

All a and C0=0 strata are retained. The coefficient 2e/3 is nonzero on
the entire stated e!=0 stratum.

Here is a direct source-ring identity proving polynomiality, without
inferring it from a finite Taylor check. Put

    L0=-4*a/3+2*lambda/(3*e),
    B0=2*a^2/(3*e)+a*lambda/(3*e^2)
          -lambda^2/(3*e^3)+4*c/3,
    D0(r)=4*r^2/(3*e)-2*a*r/e+B0,
    E0(r)=(r-a)^4/(3*e^2)
           +(2*a/(3*e^2)-2*lambda/(9*e^3))*(r-a)^3
           +gamma*(r-a)^2.

Expanding the finite polynomials in (2) gives the exact chart identity

    H=(2*e/3)*w^2*(c+r*w)
        +(5/3)*(r*w)^2+L0*w*(c+r*w)
        +(r*w)*D0(r)+E0(r).                             (4)

Each displayed generator is in the actual source intersection A. On the
original plane, w^2*(c+r*w)=x, w*(c+r*w)=xy, and r*w=xy^2-c. Evaluating
(4) at y=0 therefore gives

    (2*e/3)*x+(5/3)*c^2-c*B0+E0(0),

which simplifies to (3). No branch or zero stratum was removed.

## 2. Finite field descent still applies

The affine shear (r,w)->(t,w) is a polynomial automorphism. The full cusp
identities remain

    J_rw(U,V)=-lambda*w,
    t^3-3*U*t+3*lambda*V=0,
    w=(U-t^2)/lambda.

Thus C[r,w] is integral over the normal polynomial ring C[U,V], and

    C[r,w] intersection C(U,V)=C[U,V].                  (5)

This supplies the rational-field version, not merely polynomial
postcomposition. The argument uses an actual finite chart map, not a
formal cusp germ.

## 3. The monic basis prevents every pole cancellation

From the original substitution r=-c*y+x*y^3, w=1/y, one has

    U=e^2*y^-2+O(y^-1),
    V=(2*e^3/(3*lambda))*y^-3+O(y^-2),
    H=(2*e/3)*x+C0+O(y).                                (6)

Because H is monic quadratic in V over C[U], every polynomial in U,V
has a unique representation

    A_0(U,H)+V*A_1(U,H), A_0,A_1 in C[U,H].              (7)

Existence follows by division by the monic quadratic relation defining H.
Uniqueness follows either from its degree two over C(U,H), or by comparing
the highest V degrees in the original polynomial ring C[U,V].

For every nonzero c(H) in C[H], its residue c((2e/3)x+C0) is a nonzero
polynomial in the free original x. Hence v_y(c(H))=0. If A_0 is nonzero
and has U-degree i, (6) gives v_y(A_0)=-2i: its highest-U term cannot
cancel against a lower-U term. Similarly a nonzero V*A_1 with A_1 of
U-degree j has valuation -3-2j.

These two valuations have different parity. Thus the two sectors in (7)
cannot cancel their leading pole. An element of (7) is original-polynomial
if and only if A_1=0 and A_0 has U-degree zero, i.e. if and only if it
belongs to C[H]. Together with (4)-(5), this proves (1).

Any two elements of C[H] have zero original Jacobian. Therefore no
original polynomial Keller pair whose components are chart polynomials
can have its field contained in M.

## 4. Scope and actual remaining attachment

This argument handles arbitrary a, all nonzero e,lambda,c, and arbitrary
component degrees. It is stronger than a constant-Jacobian obstruction:
the complete finite cusp field contains only one algebraically independent
source-owned polynomial generator.

It does not prove that a general ordinary cusp has a complete affine-sheared
canonical factor. Polynomial shears of degree greater than one, arbitrary
étale coordinate changes, and global inertia/normalization attachment are
not supplied by this note. These are missing hypotheses, not results of the
finite checks. The ordinary-cusp family and unrestricted JC2 remain OPEN
outside the stated complete-factor family.

The companion checker verifies (4), the literal original residue (3), the
finite identity, and direct Laurent expansions of both basis sectors.
The proof above, rather than the bounded checker, gives universal scope.
