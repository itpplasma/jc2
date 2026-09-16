# Positive all-degree source separation for a smooth mixed-monomial family

Date: 2026-09-16. Status: **AUTHOR PROOF, independent review pending**.
This is a genuine source-nonvanishing theorem over nonreduced rings, but for a
specified calibration family, not for every H9/H10 terminal record.

## Theorem

Let A be a commutative Q-algebra, let mu be a unit of A, and let a>=2,b>=1 be
integers. Put

    P=x+mu*x^a*y^b,       D=J(P,-).

There is an explicitly defined A-linear map ell:A[x,y]->A with

    ell(1)=1,             ell(Dq)=0 for every q in A[x,y].          (30)

Consequently the canonical source submodule A*[1] in A[x,y]/D(A[x,y]) is a
split copy of A. For every A-algebra A' the same statement holds after base
change. In particular, for every nonzero kappa in A' there is **no** polynomial
q with J(P',q)=kappa. This includes nilpotent nonzero source scalars, not only
unit scalars, provided the prescribed mu stays a unit.

The same conclusion holds after arbitrary polynomial translations x->x+c,
y->y+d and addition of a constant to P, including nilpotent translation
parameters. No degree bound on q is imposed.

## Explicit functional and proof

For k>=0 define

    alpha_0=1,
    alpha_k=(-1)^k mu^(-k) product_(v=0)^(k-1) (vb+1)/(vb+a).

Each denominator vb+a is a positive integer, hence a unit in A. On monomials
set

    ell(x^i y^j)=alpha_k  if (i,j)=(k(a-1),kb) for some k>=0,
    ell(x^i y^j)=0        otherwise.                              (31)

Extend A-linearly. Each input polynomial has finite support, so its evaluation
uses only finitely many alpha_k. This is not a finite A[P]-module assertion.
On any fixed literal finite target rectangle it restricts to an explicit
finite row covector.

Direct differentiation gives

    D(x^i y^j)=j*x^i*y^(j-1)
            +mu*(aj-bi)*x^(i+a-1)*y^(j+b-1).                    (32)

A first term can meet the support in (31) only for
(i,j)=(k(a-1),kb+1). A nonzero second term meets that support only for the
same family of inputs (with the output index k+1). There is no additional
input at output index zero, since a>=2. For those columns (32) pairs to

    (kb+1)alpha_k + mu*(kb+a)alpha_(k+1)=0

by the defining recurrence. Thus ell D=0 on every monomial and hence on every
polynomial, while ell(1)=1. It descends to the displayed quotient, and is a
left inverse to A->[A[x,y]/D(A[x,y])], u->[u]. All identities are over A and
remain identities over every A-algebra. They do not test only geometric points.

A coordinate translation is an A-algebra automorphism of determinant one;
transport ell by its inverse. Constants added to P do not affect D. This
proves the translation assertion.

## Smoothness and homogeneous corrections

This family satisfies an explicit unit-gradient certificate:

    (1-a*mu*x^(a-1)y^b) P_x
       +(a^2/b)*mu*x^(a-2)y^(b+1) P_y = 1.                       (33)

Hence these are smooth P's, not critical-point obstructions. All homogeneous
polynomial corrections and in fact all derivatives Dq pair to zero under ell.
The source evaluates to ell(kappa)=kappa. This supplies an actual nonzero
source class and dual, rather than merely naming a quotient.

For a=b=2, mu=1, on the full target of the (3,3) primitive rectangle the row is

    ell(f)=[1]f -(1/2)[x*y^2]f +(3/8)[x^2*y^4]f.                 (34)

It annihilates every raw Jacobian column, including the last nonzero row, and
pairs to 1 on the source. Its translation was independently recovered from
the matrix splitting in note 01. This supplies a literal linear combination
of the full Jacobian equations equal to kappa for that entire translated
coefficient family.

## Scope and the terminal gap

The full source/contact marks of arbitrary H9/H10 states do not force P to be
of this mixed-monomial form. No such reduction is asserted. Thus (30) is a
positive all-degree calibration of the proposed source-separation mechanism,
not a replacement for the missing universal source-order-ideal certificate.
The next unsupported implication would be that every actual terminal P admits
a covector with the recurrence property of (31), or an equally strong
nonlinear substitute. This note proves neither implication.

The unit premise is also essential: note 01's P=x+eps*x^2*y^2 over the dual
numbers has a polynomial unit-source mate when eps is not a unit. Dividing by
mu in (31) on that ring would be illegal.

## Exact checks

The written monomial proof is universal in a,b and q. The checker additionally
evaluates (30)-(33) for a=2,3,4, b=1,2,3, a symbolic invertible mu, and all
monomials x^i y^j with 0<=i,j<=6. These are 459 additional exact regression
assertions. Together with the splitting/complex/nilpotent checks the current
checker has **729 passing assertions**. This number is not evidence for
unrestricted H9/H10 beyond the theorem's explicitly stated family.
