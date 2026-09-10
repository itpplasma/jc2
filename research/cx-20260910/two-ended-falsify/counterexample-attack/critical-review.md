# Universal critical-point obstruction for the two-ended ansatz

AUTHOR DERIVATION by the independent module/audit worker; integration and
independent review pending. This excludes the stated ansatz, not JC2.

## Exact answer

For every a>=1, b>=3, p>=2 and c in C, the polynomial

    H=y+x^a (y^b+c*y^(b-2)),   P=H^p+x

has a common complex zero of P_x and P_y. Consequently it has no polynomial
Keller mate Q with nonzero constant Jacobian. There are no exceptional
values of c, including c=0.

The proof is an elimination certificate, not a degree enumeration.
It actually applies to every F in C[y] with deg F=b>=2 in the formula
H=y+x^a F(y), P=H^p+x.

## Elimination and reconstruction

Write D=F', G=yD-F. At a common critical point H cannot be zero, because
then P_x=1. Since P_y=p*H^(p-1)*(1+x^a D), criticality requires

    x^a D=-1.

In particular x and D are nonzero, and H=G/D. The remaining equation
P_x=0 becomes

    x=pa*F*G^(p-1)/D^p.

Thus define the polynomial

    E(y)=(pa)^a F(y)^a G(y)^(a(p-1)) + D(y)^(ap-1).         (1)

Every root y0 of E with D(y0) nonzero reconstructs a critical point
using the displayed formula for x. Equation (1) then ensures x^a D=-1;
it also ensures F,G,x are nonzero. Substitution gives H=G/D and

    P_y=0,
    P_x=1-pa*F*G^(p-1)/(x*D^p)=0.

Conversely every critical point arises this way. In particular the proof
constructs a common zero without introducing extraneous solutions from
denominator clearing.

## Why a valid root always exists

For b>=2, G has degree b with leading coefficient (b-1) times that of F.
The first term of E therefore has degree apb, strictly greater than
deg D^(ap-1)=(b-1)(ap-1). Thus deg E=apb.

If E(y0)=D(y0)=0, then G(y0)=-F(y0), so necessarily F(y0)=0.
The invalid roots are therefore exactly the repeated roots of F.
At a root rho of F with multiplicity m>=2, D has order m-1. If rho
is nonzero, G has order m-1; if rho=0, G has order m. In both cases
the first term of E has strictly larger vanishing order than the second.
Hence E has multiplicity exactly (ap-1)(m-1) there.

If r_F is the number of distinct roots of F, the total invalid-root
multiplicity is (ap-1)(b-r_F). The remaining valid-root multiplicity is

    apb-(ap-1)(b-r_F)=b+(ap-1)r_F >0.                     (2)

The fundamental theorem of algebra supplies a valid root, and the
reconstruction proves the asserted critical point. Formula (2) counts
roots with multiplicity, not necessarily distinct points.

## Reduced certificates for the requested binomial

For F=y^(b-2)(y^2+c), put

    J=b*y^2+(b-2)c,
    K=(b-1)y^2+(b-3)c.

Then D=y^(b-3)J, G=y^(b-2)K, and E has the explicit factorization

    E=y^((b-3)(ap-1)) R_c(y),
    R_c=(pa)^a y^(ap+b-3)(y^2+c)^a K^(a(p-1)) + J^(ap-1).

If c is nonzero, R_c(0)=((b-2)c)^(ap-1) is nonzero and
deg R_c=3ap+b-3. A root of J has nonzero y and satisfies
y^2+c=2c/b and K=-2c/b, so it cannot be a root of R_c.
Thus every root of R_c is valid. This includes b=3, where K=2y^2.

If c=0, remove the remaining zero factor. The reduced equation is

    (pa)^a (b-1)^(a(p-1)) y^(ap+b-1) + b^(ap-1)=0.

It has ap+b-1 nonzero roots, all valid. Reconstruction simplifies to

    x=pa*(b-1)^(p-1)/b^p * y^p,
    H=(b-1)y/b.

This gives an especially simple explicit family of critical points when
the lower binomial coefficient vanishes.

## Scope and efficient consequence

For any polynomial Q, its Jacobian with P vanishes at every common zero
of P_x,P_y, so it cannot be a nonzero constant. Therefore no search over
Q, Magnus constants, or larger truncation orders can turn this particular
P ansatz into a Keller pair. The entire family is excluded at once.

This applies to the earlier arbitrary-jet construction, where a=K+1,
b=K+2, p=6 and c=1: despite its endpoint geometry and arbitrarily long
fixed Keller jets, its first component admits no polynomial Keller mate
at all. The conclusion is stronger than detecting the failure of its
particular proposed Q.

The degree hypothesis in the general-F extension matters. For F(y)=A*y
with A nonzero, G=0 and this critical-point argument gives no zero;
indeed the gradient has no common zero. No claim that the general
degree-one homogeneous family is Keller or invertible is made.

All formulas were independently derived from the polynomial gradient.
No external proof prose, code, or historical novelty claim is used.
