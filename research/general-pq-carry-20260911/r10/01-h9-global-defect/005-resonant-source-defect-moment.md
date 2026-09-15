# The resonant source row: one constant across the entire binomial divisor

Status: AUTHOR PROOF, independent review pending; universal H9 OPEN.
Decision: FOLLOW THROUGH, coupling the SAME defect to an exact source moment.
This extends 002 rather than imposing any F-only condition or local
factorization. Notation and unit hypotheses are exactly those of 002.

## 1. A polynomial change of tangent coordinates

For arbitrary f,g in A[z] write

    f=h'*u+mD*h*v,
    g=k'*u+nD*k*v.                                      (1)

The determinant of this polynomial matrix is C, a prescribed unit. Thus
(1) is an isomorphism over A[z], with

    u=(nD*k*f-mD*h*g)/C,
    v=(h'*g-k'*f)/C.                                    (2)

Its exact row equations at relative drop r are

    Dlt(f,g)=B'*u+M*B*v,
    Src_r(f,g)=C*(u'+(S-r)*v).                          (3)

Proof. Substitute (1) in (5)--(6) of 002. The coefficient of u' in the
source is D(nh'k-mhk')=C, its coefficient of v is (S-r)C,
its coefficient of u is the derivative of C, hence zero, and that of
v' cancels. The defect formula follows by differentiating B and Euler's
radial degree M. This also follows by viewing u*t^-r and v*t^(1-r) as
coordinate variations, but direct polynomial calculation proves the signs.

This is a two-component polynomial inverse using the full nonzero contact
Jacobian, not a division by h, k, h', k' or a chosen minor.

## 2. Exact source-free modes, including the resonance

If Src_r=0 and r!=S, (3) gives

    u=(S-r)*q, v=-q',
    Dlt=(S-r)*B'*q-M*B*q', q in A[z].                   (4)

If r=S, the correct statement is instead

    u=c in A, v arbitrary in A[z],
    Dlt=c*B'+M*B*v.                                    (5)

The constant c must be retained. The naive substitution r=S in (4) loses
it and is false. Characteristic zero ensures that u'=0 implies u is a
constant even over nonreduced A. This exact resonance occurs at the SOURCE
row t^-1, since its exponent is S-r-1. No claim identifies it with some
other note's differently normalized bottom affine source moment.

## 3. A finite-algebra necessary AND sufficient moment test

Since B has unit leading coefficient and (B,B')=A[z], the algebra

    E_B=A[z]/(B)

is free of rank I over A and B' is invertible in E_B. The inverse can be
constructed polynomially using (2)--(3) of 002 and its explicit power
Bezout; no root splitting or discriminant division is required.

**Theorem 8 (resonant source-defect compatibility).** For arbitrary
prescribed rows d,s in A[z], define

    U_s(z)=integral from 0 to z of s(w)/C dw.

This is an exact polynomial, with only positive integers and C inverted.
The row system Dlt=d, Src_S=s is solvable if and only if

    class((B')^-1*d-U_s) in E_B belongs to A*1.         (6)

Equivalently there is ONE c in A such that

    B divides d-B'*(U_s+c).                             (7)

When this holds c is unique, and the unique solution is

    u=U_s+c,
    v=(d-B'*u)/(M*B),
    f=h'*u+mD*h*v, g=k'*u+nD*k*v.                     (8)

Proof. At r=S the source equation (3) integrates to u=U_s+c. Its defect
equation is exactly (7); multiplication by M is invertible. Since B is
unit-leading, division by B has zero remainder precisely when the quotient
in (8) is polynomial. Conversely (8) solves both equations. Uniqueness of
c follows because B' is invertible modulo B and constants inject into the
free quotient E_B; uniqueness of v,f,g follows. QED.

Thus the obstruction naturally lies in the free A-module E_B/(A*1), of
rank I-1=LE, without discarding a kernel constant. This is the same number
of exact conditions as 002 Theorem 3, now expressed directly on the one
binomial divisor rather than via a large power Bezout splitting.

Over C, B has I distinct roots. Equation (6) says that

    d(xi)/B'(xi)-U_s(xi)

has the SAME value at EVERY root xi of B. The quotient formulation (6),
not a generic-root evaluation, is the universal assertion over A. It
continues to hold on all source coefficient strata and their nilpotent
thickenings. The repeated roots of the incoming H9 effective face were
never assumed absent; simplicity of this terminal B was proved from C.

## 4. Application to the COMPLETE nonlinear pair

At r=S, compute d_S,s_S by the full recursion (14) of 002. They include
ALL lower-row products already determined at drops less than S. Test (6)
for those particular polynomials. Setting s_S=0 merely because the desired
source is a monomial would be wrong: s_S also subtracts the known nonlinear
Jacobian contribution. Similarly d_S is not the raw Delta coefficient
unless the earlier binomial cross terms vanish.

The resulting defect row has radial exponent M-S=LD>0. It belongs to the
complete globally descended Delta and must also obey the transported
original source support, both endpoints, deck character and inverse source
conditions. Formula (6) is therefore an exact point at which those global
marks can be coupled to the source, with all contact locations sharing
one scalar c. It is not merely a separate local condition at each root.

## 5. Predictions before execution

A companion checker will independently differentiate (1) in z,t to verify
(3), test r=S with c!=0,v=0, and test both solvable and obstructed moment
rows over rational contacts and both R9-02 quadratic roots. A deliberately
root-dependent class in E_B must be rejected; a common nonzero c must be
accepted. The source-polynomial identity underlying 004 will be replayed
directly in (q,y) coordinates, retaining both quadratic roots and the full
positive/negative chart source. No computation for this note is claimed at
commit time.

## FIRST GAP

The globally marked unknown Delta is not yet forced to violate (6). The
same global defect must pass every 002 row test and all original image
marks; proving that their intersection is empty remains the H9 obligation.
This explicit resonant moment is a new elimination interface, not a proof
of universal nonvanishing. The root-dependent obstruction examples below
will be controls only, never replacements for a globally marked input.
