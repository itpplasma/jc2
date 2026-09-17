# R12-03: a deformation-stable global polynomial adjoint, and its H9 boundary

2026-09-16. GPT-6 Astra Pro. **AUTHOR PROOF; independent review pending.**
This is an all-degree, all-coefficient-ring theorem at its stated positive-
weight scope. It is NOT universal H10: the last section gives an exact reason
why the prepared H9 family cannot simply be inserted into its hypotheses.

The point of this attack is to construct an actual scalar adjoint of the
WHOLE polynomial Jacobian map, not a leading-face cochain. Its construction
has only explicit unit pivots, so it survives collisions and nilpotents.

## 1. Statement

Let A be any nonzero commutative C-algebra. Give x weight +1 and y weight -1;
write z=xy. Suppose

    F=x*p(z)+sum_(j=2)^J x^j*p_j(z),                  (1)

where p is a polynomial of fixed degree d>=1 with leading coefficient a unit
u in A, and the p_j are arbitrary polynomials in A[z]. In particular EVERY
monomial of F has strictly positive weight, and its lowest weight is one.

**Theorem R12-POS.** There is an explicitly constructed A-linear functional

    lambda_F:A[x,y] -> A

such that

    lambda_F(J(F,G))=0 for EVERY G in A[x,y],
    lambda_F(1)=1.                                    (2)

The coefficient formula for lambda_F commutes with every base change
preserving the stated leading unit. It does not require distinct roots of p,
a reduced coefficient ring, a fixed bound on deg G, or a generic rank.
Consequently J(F,G)=kappa is impossible whenever kappa is a unit.

Any additional affine endpoint or source marks can be adjoined with zero
weights in lambda_F: (2) annihilates every raw G column before such marks are
imposed. Section 6 gives its literal transport to the translated U1 target.

## 2. The principal negative-weight operators have global split inverses

The weight -k component of A[x,y], k>=1, is `y^k*A[z]`. Direct differentiation
shows

    J(x*p(z),y^k*f(z))=y^(k-1)*L_k(f),
    L_k(f)=z*p*f'+k*(p+z*p')*f.                       (3)

For f=z^i the leading coefficient of L_k(f), at degree i+d, is

    u*(i+k*(d+1)).                                    (4)

It is a unit for every i>=0, k>=1: the integer is positive and u is a named
unit. Therefore every H in A[z] has a UNIQUE decomposition

    H=L_k(f)+r,              deg r<d.                 (5)

Indeed, subtract the top coefficient of H divided by (4), times the
corresponding L_k(z^i), until the remainder has degree <d. Each subtraction
lowers the degree. Uniqueness follows from the same unit leading coefficient:
a nonzero f gives degree deg f+d in L_k(f), even if its leading coefficient
is a zero divisor, because multiplication by a unit cannot kill it.

Let rho_k(H)=f in (5). Then rho_k is A-linear and

    rho_k*L_k=identity.                               (6)

All its finite coefficient formulas use only u^-1 and inverse positive
integers. The degree algorithm may be run with any fixed upper bound, with
zero coefficients permitted, proving compatibility with arbitrary
specialization. No root, discriminant, minor depending on lower coefficients,
or coefficient fraction field is introduced.

## 3. An exact starting adjoint at weight zero

Define a polynomial averaging primitive

    Av(H)=sum_(i>=0) H_i*z^i/(i+1),

and let

    ell_0(H)=[z^0] rem_z(Av(H),p/u).                   (7)

Division is by the monic polynomial p/u, so (7) is defined over A even at
repeated roots and nilpotent coefficients. Since

    L_1(f)=(z*p*f)',  Av(L_1(f))=p*f,

we have

    ell_0(L_1(f))=0,  ell_0(1)=1.                      (8)

The nonconstant-degree hypothesis is essential: for constant p the remainder
of 1 modulo p/u is zero, and x*p is a coordinate with a polynomial mate.

When p=1+z, (7) gives the particularly simple weights

    ell_0(z^i)=(-1)^i/(i+1).

This is finite coefficient algebra, not an analytic integral with selected
sheets. Formula (7), not a root evaluation, defines the general construction.

## 4. Extend through EVERY higher-weight deformation

For 2<=j<=k, direct differentiation gives

    J(x^j*p_j(z),y^k*f(z))=y^(k-j)*M_(j,k)(f),

    M_(j,k)(f)=z^(j-1)*(j*k*p_j*f+k*z*p_j'*f+j*z*p_j*f'). (9)

For j>k the output has positive weight and will be assigned value zero.
Assume ell_0,...,ell_(k-2) already defined. Put

    r_k(f)=-sum_(j=2)^min(J,k) ell_(k-j)(M_(j,k)(f)),
    ell_(k-1)=r_k*rho_k.                              (10)

This is a genuine triangular recursion: each ell_(k-j) has index at most
k-2. Equation (6) gives

    ell_(k-1)(L_k(f))=r_k(f).                          (11)

Define lambda_F to vanish on every positive-weight component and, for q>=0,
set

    lambda_F(y^q*H(z))=ell_q(H).                       (12)

The decomposition into weights is a direct sum. Each input polynomial has
only finitely many components, and evaluating ell_q uses a finite recursion
and the finite polynomial divisions (5). Thus (12) is an A-linear functional
on the ordinary polynomial ring, not on an enlarged formal completion.

**Proof of Theorem R12-POS.** An input G of nonnegative weight has all Jacobian
outputs of positive weight, so its value is zero. For `G=y*f(z)` only the
weight-one component of F can contribute to a nonpositive output; (8) kills
it. For `G=y^k*f(z)`, k>=2, the sum of all potentially nonzero values is

    ell_(k-1)(L_k(f))
        +sum_(j=2)^min(J,k)ell_(k-j)(M_(j,k)(f))=0

by (10)-(11). These are ALL weight components, not a source-prefix test.
Linearity proves the first identity in (2); the second is (8).
Every finite evaluation uses only polynomial operations, the fixed leading
unit and numerical units; hence all base changes commute with the displayed
formulas. This includes collisions, vanishing lower coefficients, and
arbitrary nilpotent thickenings. QED.

For a raw G rectangle with y-degree <=E, only ell_0,...,ell_(E-1) are needed
to verify annihilation of its nonpositive Jacobian outputs: the minimum
input weight is -E and the minimum F weight is one. Thus restricting this
functional to any actual finite raw target is finite and explicit; it does
not impose a bound on the theorem itself.

## 5. Exact integral-source annihilator: rationalization really loses it

Specialize only here to A=C and no higher terms: P=x*p(xy), deg p>=1.
Let D_P=J(P,-), and view

    M=C[x,y]/D_P(C[x,y])

as a C[P]-module. This module structure is legitimate because D_P(P)=0.

**Theorem R12-TORSION.** The class [1] is nonzero and

    Ann_(C[P])([1])=(P).                              (13)

Proof. Direct differentiation gives

    D_P(x*y)=P.                                       (14)

So every multiple of P annihilates [1]. Conversely, lambda_P kills the
image of D_P and lambda_P(1)=1. Every monomial of P has weight one, so P^r
has weight r>0, and lambda_P(P^r)=0 for r>=1. If f(P) is in the image,
applying lambda_P therefore gives f(0)=0, hence f is divisible by P.
This proves (13), including nonvanishing of [1]. QED.

In particular

    J(P,(x*y)/P)=1                                    (15)

in the localized ring. The source class vanishes after tensoring with C(P),
although it is nonzero in the literal polynomial module. This is an exact
family-wide demonstration of why fraction-field source solvability cannot
be substituted for the integral marked problem. These P are not asserted to
be actual H9 first components.

## 6. Transport to the WHOLE translated raw map

Use the complete target of note 01. A raw row indexed by (i,b) represents

    u^i*t^[rho*(i+1)-h*(b+1)-1].

Dividing by the exact source multiplier `-h*t^(rho-h-1)` and applying the
inverse dictionary turns it into `-(x-1)^i*y^b/h`. Therefore define the raw
Jacobian row weights

    ell_raw[(i,b)]=-lambda_F((x-1)^i*y^b)/h,            (16)

and give every affine mark row weight zero. Then, on every raw column,

    ell_raw*L_F=0,
    (0,ell_raw)*b_source=kappa.                        (17)

The first equality follows either by the full chart chain rule or by
substituting every column into (16). The second follows from the source row
(i,b)=(0,0) and lambda_F(1)=1. Thus the sign, multiplier, affine marks,
negative endpoint, and whole-G restriction are explicit. No separate
endpoint gauge has been introduced.

The checker verifies the raw entry formula against independent polynomial
differentiation and then verifies (17) on every column of full rectangles
for `(rho,h)=(2,1),(3,2),(4,3)`.

## 7. Hostile automorphism control: a mixed-weight face is NOT enough

Consider the exact polynomial automorphism

    Q=y+x^2,    P=x+Q^2=x+y^2+2*x^2*y+x^4.             (18)

Its Jacobian is 1. The weight-one component of P is nevertheless
`x*(1+2*x*y)`, with nonconstant p. Its other terms have weights -2 and +4.
It is the forbidden negative term y^2 that prevents (1).

For `Pplus=P-y^2`, Theorem R12-POS gives

    lambda(1)=1, lambda(x*y)=-1/4,
    J(Pplus,Q)=1+4*x*y, lambda(J(Pplus,Q))=0,
    J(y^2,Q)=-4*x*y,  lambda(J(y^2,Q))=1.              (19)

Thus the very term a face-only argument would drop contributes the ENTIRE
missing unit source. Equations (18)-(19) rigorously falsify the attempted
extension of this theorem to an arbitrary mixed-weight polynomial by
retaining only its weight-one slice. They do not falsify the proved theorem.
The checker explicitly rejects (18) as an input to the positive-weight API.

## 8. Exact H9 applicability boundary, and the next pivot

The current prepared H6 orientation has U<V and a nonzero top coefficient
at (mU,mV), of negative x-y weight. Its starting face has r0>s0; in
`x^r0*y^s0*product(x^h*y^rho-lambda_i)^e_i` the nonzero constant terms of the
factors give the monomial x^r0*y^s0, of positive x-y weight. The m-th power
retains that extreme face coefficient. Thus the ACTUAL source has both
signs. Reversing x and y merely reverses them; it does not make them all
positive. The same applies to Q with its prescribed n-th-power face.

Consequently the reviewed H6/H9 input does not satisfy (1) in the original
source coordinates. No legal, endpoint-preserving polynomial adapter from
all actual H9 data to (1) has been established here. A rational s-coordinate
or deleting the opposite face cannot serve as that adapter, as (18)-(19)
show concretely. Claiming universal H10 from Theorem R12-POS would therefore
insert an unsupported interface, not finish the proof.

The next pivot of this run is the higher symmetric incidence object of
notes 01-02. It keeps precisely the interfering opposite-weight terms in the
same variables and allows higher polynomial certificates where an adjoint
lift cannot be justified. The remaining obligation is to prove the actual
H9-specific source nilpotence, not to call this calibrated family H10.
