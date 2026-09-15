# Literal coefficient-ring reconstruction and an exact nonreduced source fibre

Status: AUTHOR PROOF, independent review pending. Universal H9 remains OPEN.
Decision: FOLLOW THROUGH on the exact marked one-defect scheme, not its generic or reduced approximation.
Main re-read at this checkpoint: 2eee20e8262c66033c8242ba76061f175d71436d.

The occupied R10-01 sibling's 008-finite-one-defect-elimination.md at
b3cb17332b2afc149b41d2ab7ad94670fbe1da2f already states a coefficient-scheme
elimination using power Bezout splittings. We do not claim that construction
as new. This note gives an explicit inverse certificate for B' itself in
our canonical-source construction, and a new exact nonreduced calibration
showing why equality of reduced zero sets or tangent solvability is inadequate.
The latter is a calibration, NOT a new H6 contact classification or a
counterexample to JC2.

## 1. Hypotheses over a literal coefficient ring

Let A be a commutative Q-algebra, possibly nonreduced and with zero divisors.
Let h,k in A[z] have degrees mE,nE with unit leading coefficients h0,k0,
where 1<m<n are coprime and D,E>=1. Set alpha=mD, beta=nD, S=(m+n)D,
M=mnD and assume the complete identity

    C=beta*h'*k-alpha*h*k' in A^*.

Set Lambda=k0^m/h0^n and B=k^m-Lambda*h^n. The unit assumptions are the
prescribed nonzero contact/source scalars, not new restrictions on interior
coefficients or original source parameters. No fraction field of A is used.

The degree and leading-coefficient identity of 001 holds over A as well:

    d=deg B=(mn-m-n)E+1,
    lc(B)=C*k0^(m-1)/(D*h0*((m+n)E-1)) in A^*.

Indeed scalar cancellation gives deg B<mnE. Descending coefficient comparison
in n*h'*B-h*B'=(C/D)*k^(m-1) forces every coefficient of B above d to vanish:
its multiplier is the unit h0*(mnE-i). At degree d the same comparison gives
the displayed unit coefficient. This argument does not test geometric points
or discard nilpotents.

## 2. Explicit all-ring Bezout certificate for B'

Put p=-alpha*k'/C, q=beta*h'/C. Then p*h+q*k=1. Set L=m+n-2 and define

    A1=sum_(i=n)^L binom(L,i)*p^i*q^(L-i)*h^(i-n)*k^(L-i),
    A2=sum_(i=0)^(n-1) binom(L,i)*p^i*q^(L-i)*h^i*k^(n-1-i).

All exponents are nonnegative. Expanding (p*h+q*k)^L gives exactly

    1=A1*h^n+A2*k^(m-1).

Define

    W=A2+Lambda^(-1)*A1*k,
    I=-(D/C)*h*W,
    J=(D*n/C)*h'*W-Lambda^(-1)*A1.

**Theorem 13.** In the LITERAL polynomial ring A[z],

    B'*I+B*J=1.                                      (41)

Proof. Substitution of h^n=Lambda^(-1)*(k^m-B) gives
k^(m-1)*W=1+Lambda^(-1)*A1*B. Multiplying
h*B'=n*h'*B-(C/D)*k^(m-1) by -D*W/C yields
B'*I=1+(Lambda^(-1)*A1-D*n*h'*W/C)*B, as required. QED.

Thus B' is invertible modulo B without localizing a discriminant, a free
source coefficient, a chosen root difference or a generic minor. All
identities commute with arbitrary base change. The source identity, rather
than an assumed perfect-power or squarefreeness criterion, supplies (41).

## 3. Canonical reconstruction retains nilpotents

Use (41) in 003, replacing the Euclidean inverse of B' by I. Division by B
is legal because lc(B) is a unit. For j>=1 put gamma_j=(S-j)/M<1 and
L_j(W0)=B*W0'+(1-gamma_j)*B'*W0. The coefficient multiplying the leading
term of W0 of degree ell is the UNIT

    lc(B)*(ell+(1-gamma_j)*d).

The second factor is a positive rational number, not a condition on A.
Consequently leading-term division gives a split exact decomposition

    A[z]=L_j(A[z]) direct-sum A[z]_(<d-1).             (42)

The proof of 003 Theorem 10 now works verbatim over A, including uniqueness:
if a source difference is of degree <d-1 and the defect difference is zero,
(41) implies U=B*W0; the unit leading term in (42) forces W0=0. This proof
works even when its leading coefficient is a nonzero zero divisor.

**Theorem 14.** Canonical reconstruction and its finite marked consumer
commute with arbitrary base change of the prescribed contact coefficient
algebra, including nonreduced base change. At any finite row/degree bounds,
their coefficients are polynomial in the free defect coefficients, with
only the prescribed unit scalars inverted. Kernel constants at j=S remain.

Proof. The recursion uses additions, products, derivatives, (41), and
polynomial divisions with the stated unit leading coefficients. It is
therefore defined over A, not A's fraction field. To exhibit specialization
commutation explicitly, choose any proved degree overestimate at each finite
step and perform downward coefficient cancellation through that entire range,
including zero coefficients. Every loop then has a fixed length independent
of specialization and divides only by the specified units. Uniqueness
identifies the specialized result with the canonical construction there.
The finite radial stopping proof and binomial inverse in 004 use polynomial
identities only, so the same statement holds for their scheme equations. QED.

This supplies no emptiness result: a polynomially defined obstruction may
vanish, have nilpotent zero fibres, or fail only after the original marks.

## 4. An exact double point in the source-free defect scheme

Fix the calibration m=2,n=3,D=E=1,

    h=z^2+1, k=z^3+(3/2)z, C=-3, B=-(3/4)z^2-1.

Over Q[lambda] prescribe the COMPLETE formal defect

    Delta_lambda=t^6*B+lambda*t^4.                    (43)

Let I_source be the ideal in Q[lambda] generated by every coefficient of
all canonical lower source rows rho_j of 003 for (43).

**Theorem 15.** Exactly

    I_source=(lambda^2).                              (44)

Thus the full zero-source scheme on this one-defect line is the nonreduced
double point Spec Q[lambda]/(lambda^2). In particular the nonzero first-order
direction is genuinely source-free over the dual numbers but cannot extend
to a nonzero field-valued parameter on this same complete defect line.
This is a statement about the formal contact coefficient category, NOT
about original H6 polynomial descent.

Proof. Odd rows vanish through the recursion, since all supplied defect
indices and previously constructed nonzero indices are even. At row 2,
canonical reconstruction gives

    f_2=lambda*(2z^2-1)/3, g_2=lambda*z^3, rho_2=0.

The nonlinear contributions at row 4 are, by DIRECT expansion of the pair,

    R_4=(4/3)*lambda^2*z^4,
    T_4=lambda^2*(-z^6/3+z^2-1/3).

Here rho_4 is a scalar because d-1=1. With gamma_4=1/6, the exact
nonresonant equation of 001 is

    nabla_(1/6)(U)
      =lambda^2*(-7z^6/18-4z^4/9+z^2/6-1/18)-(rho_4/3)*B.

Degree comparison and parity give

    U=lambda^2*(z^5/9-z^3/18)-(rho_4/2)*z.

The constant coefficient is then rho_4/2=-lambda^2/18+rho_4/3, forcing

    rho_4=-lambda^2/3.                                (45)

All nonconstant coefficients in that displayed U already match. Therefore
(lambda^2) is contained in I_source.

Conversely reduce modulo lambda^2. The FINITE pair

    F=t^2*h+lambda*(2z^2-1)/3,
    G=t^3*k+lambda*t*z^3

has COMPLETE source -3*t^4 and COMPLETE defect (43) over that quotient:
all products containing two corrections vanish, and the first-order
identities are exactly the row-2 calculation. By the all-ring uniqueness
of Theorem 14 it is the canonical pair there. Therefore every coefficient
of every rho_j reduces to zero modulo lambda^2, so I_source is contained
in (lambda^2). This is an all-order proof, not finite-jet extrapolation.
Together with (45) it proves (44). QED.

The same first-order calculation for a constant defect row epsilon*t^(6-j)
over Q[epsilon]/(epsilon^2) gives, for every j>=1,

    f_j=epsilon*(2z^2-1)/3, g_j=epsilon*z^3,
    rho_j=epsilon*(2-j)/2,

with all other positive-index rows zero. In particular j=1 is obstructed,
j=2 survives to first order, and the source resonance j=5 is obstructed.
No division by S-j or by epsilon occurs.

## 5. Consequence and exact remaining gap

The coefficient scheme may genuinely be nonreduced even for one explicit
contact and a one-dimensional complete-defect family. Replacing it by its
reduction loses first-order source solutions; accepting a tangent solution
loses the quadratic obstruction. Neither procedure is an exact substitute
for the marked coefficient equations.

The universal task remains Theorem 12(a)-(d) being inconsistent for every
ACTUAL globally marked candidate. Equations (41)-(42) make that system
faithful over its literal coefficient ring; (44) is a regression/falsifier
for shortcuts, not a proof of that universal inconsistency. R10-08 records
an independent PASS of the radial boundary repair at its supplied H6 scope,
but no positive-contact exclusion follows from that verdict.

## Predictions frozen before the new checker is executed

P13. Direct expansion of (41) gives 1 for the two (2,3) contacts of 001,
nonunit target scalings replaced by prescribed nonzero rational scalings,
and a symbolic translated coefficient family, including its dual-number
specialization. No generic discriminant is needed.
P14. Canonical reconstruction of (43) through row 4 gives rho_1=rho_2=
rho_3=0 and rho_4=-lambda^2/3, with the stated f_2,g_2. Direct differentiation
of the finite dual-number pair gives exactly the source and defect modulo
lambda^2. These checks regress the written all-order proof of (44).
P15. The constant-defect dual-number tests at j=1,2,5 have source rows
epsilon/2,0,-3epsilon/2 respectively, and preserve every other source row.
P16. The original finite inverse-source map and stopping bound in 004 pass
monomial-by-monomial regressions with zero/nonzero centers and both opposite
face beta strata. A finite-prefix control without the support cap fails a
later Jacobian row and is never called a full marked solution.
