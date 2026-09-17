# Residual sourced contact and its exact Belyi passport

Date: 2026-09-16.
Status: **AUTHOR PROOF; independent review pending. Universal H9/H10 remain OPEN.**

This note identifies the squarefree resonant branch of note 08 with the same
three-value passport appearing independently in the R12 escape/ramification
lane.  The derivation here starts only from the relative escape defect and its
sourced ODE; no Belyi or ramification conclusion is assumed.

## 1. Squarefree resonant equation

Retain note 08 notation.  Assume rho is squarefree.  Then

    Y=rho*S,       gcd(rho,S)=1,                              (1)

and the reduced equation is

    A*rho'*S-g*rho*S'=C,       C!=0,       A=c-g>0.          (2)

Positivity of A is forced whenever `deg S>0`: leading degree comparison gives
`A deg(rho)=g deg(S)`.  If S were constant, (2) would force rho linear and is
the already pure one-root branch.

Equation (2) immediately implies that rho and S are both squarefree and
coprime.  A common root kills the left side.  A repeated root of rho makes
both terms vanish there; the same holds for a repeated root of S.  Each would
contradict C!=0.

Put

    d0=gcd(A,g),       m=A/d0,       n=g/d0,       gcd(m,n)=1.      (3)

The leading coefficient in (2) yields

    m*deg(rho)=n*deg(S).                                           (4)

Hence there is an integer E>=1 with

    deg(rho)=n*E,       deg(S)=m*E.                                (5)

No ordering between m,n is needed for the algebra below; if desired exchange
zero and infinity so that 1<m<n in the terminal convention.

## 2. Primitive residue map

Define

    psi(z)=rho(z)^m/S(z)^n.                                        (6)

The d0-th power of psi is the rational function naturally produced directly
from note 08:

    psi^d0 = rho^A/S^g.                                            (7)

Divide (2) by `d0*rho*S`.  One obtains

    psi'/psi=C/(d0*rho*S).                                        (8)

Thus psi' is nonzero away from the zeros of rho and S.  The finite critical
points are exactly among those zeros, and their ramification is read directly
from (6).

## 3. Exact passport

Let

    N=m*n*E,
    J=(m+n)*E-1,
    I=(m*n-m-n)*E+1.                                               (9)

### Theorem 1

The degree-N rational map psi:P1->P1 has passport

    0:        m^(nE),
    infinity: n^(mE),
    lambda:   J, 1^I,                                             (10)

for the nonzero finite value `lambda=psi(infinity)`.

Proof.  Every one of the nE simple roots of rho is a zero of psi of order m.
Every one of the mE simple roots of S is a pole of order n.  Thus the degree is
N on both sides and all finite ramification over 0 and infinity is listed.
Because the degrees in numerator and denominator are equal, infinity maps to a
finite nonzero value lambda.

From (8), as z tends to infinity,

    psi'(z) = const*z^(-(m+n)E)+higher negative powers.             (11)

In the local coordinate u=1/z this means

    psi-lambda = const*u^J+higher,                                 (12)

so infinity has ramification index J over lambda.  Equation (8) has no other
critical point outside the roots of rho,S and infinity.  Therefore every other
point over lambda is simple.  Their number is

    N-J=I.                                                         (13)

This proves (10).  Riemann-Hurwitz is an internal check:

    nE(m-1)+mE(n-1)+(J-1)=2N-2.                                   (14)

QED.

The number I is exactly the terminal defect degree `(mn-m-n)E+1`; here it is
not inserted from the earlier contact theorem but recovered as the number of
simple sheets in the third fibre.

## 4. The covered function and cyclic quotient

The function naturally attached before primitive gcd removal is `psi^d0`.
Thus any deck calculation performed on the covered escape residue must keep the
cyclic power d0 distinct from the primitive degree-N map.  In particular a
ramification index observed on `psi^d0` may be multiplied by d0 and cannot be
silently assigned to psi.

This reproduces, from a different route, the primitive-versus-covered warning
in R12-08.  It also explains algebraically why a common divisor of the sourced
weights enters the cyclic quotient passport.

## 5. Relation to the original relative class

The sequence of exact constructions is now

    legal-lattice relative class
       -> mandatory high-centre angular escape
       -> common-power maximal pair
       -> primitive escape defect
       -> sourced residual ODE
       -> passport (10).                                          (15)

Every arrow before the final passage to the residue variable was obtained from
literal polynomial descent and the complete constant source.  What has NOT
been proved is descent of psi itself from the boundary residue field (or an
auxiliary H-fold chart cover) to a rational function in the original field
`C(x,y)` with the terminal eigenfunction data required by the Sol bypass.
That is exactly the formal/residue-to-rational globalization gap; this note
does not hide it.

Likewise passport (10) is realizable algebraically: the standard terminal
(2,3) contact supplies a calibration.  The passport alone is not a
contradiction.  It becomes terminal only if combined with an additional global
ramification/different bound or a proof that the corresponding residue object
must globalize in the original Keller function field.

## 6. New bridge available to sibling lanes

The relative/Koszul lane can now hand the ramification and globalization lanes
a concrete object rather than an abstract cohomological obstruction:

* the primitive map psi of (6);
* its exact differential (8);
* the passport (10);
* the explicit cyclic covering exponent d0;
* provenance from the literal non-descent class.

Conversely any R12-08/R12-11 bound excluding this passport, or any reviewed
Sol theorem excluding its original-field globalization, excludes the entire
squarefree resonant high-centre branch which produced it.

The repeated-root branch remains governed by note 08 equation (28); it must be
reduced without discarding the multiplicity algebra.
