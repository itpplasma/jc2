# Predictions before the global extractor/Belyi quotient calculation

Date: 2026-09-16.
Branch checkpoint before this wave: `cef0fee184426fe66a9bedaff7a184fd01f2a203`.
Status: predictions only; no H9/H10 promotion.

Import only the AUTHOR-PROOF scope of R12-10 Theorems 19--20.  Thus in
original translated-source coordinates

    v=X^h Y^rho,   rho>h>=1, d0=rho-h,
    A=X^r Y^s F(v),
    B=X Y f(v),
    r>s>=0,
    J(A,B)=lambda*A,        lambda!=0,                  (P0)

with `F(0)f(0)!=0`, `rad(F)|f`, and `deg f=q>=1` at the nontrivial strict
smaller scale.

## P1. Exact target quotient

Direct exponent arithmetic should give the literal identity

    B^W/A^d0 = theta(v),
    theta(v)=v^(r-s) f(v)^W/F(v)^d0,
    W=rho*r-h*s.                                        (P1)

Thus the smaller extractor does not merely have the right endpoint: the old
and new global source polynomials determine a one-variable rational quotient.

## P2. Logarithmic derivative is source-normalized

The H6 source ODE / Darboux identity should be equivalent to

    v*theta'(v)/theta(v)=lambda/f(v).                   (P2)

(up to the fixed sign/convention already absorbed in lambda).  Hence theta
has no critical point away from the zeros/poles of `v f F` and infinity.

## P3. All roots of f are simple

At any nonzero root `a` of f which is not a root of F, multiplicity >1 would
make the left side of the sourced ODE vanish at a, contradicting lambda!=0.
At a root of F, `rad(F)|f`; the same local calculation should force f to have
multiplicity exactly one.  Therefore f is squarefree.                (P3)

If `e_a=ord_a F`, the net divisor order of theta at such a root is

    delta_a=W-d0*e_a !=0,                              (P4)

and the local source equation gives

    a*delta_a*f'(a)=lambda.                             (P5)

## P4. Infinity is the unique third branch value

The infinity-degree cancellation forced by the source equation should be

    (r-s)+W*q=d0*deg(F).                                (P6)

Hence theta(infinity)=theta_inf in C*.
Using (P2), near w=1/v,

    theta-theta_inf = unit*w^q + higher,                (P7)

so infinity has ramification index exactly q over theta_inf.
There are no other branch values away from 0,infinity,theta_inf.       (P8)

## P5. Riemann--Hurwitz should be an identity, not a contradiction

Since f is squarefree of degree q, the finite zero/pole support of theta is
exactly `{0} union roots(f)`, hence q+1 points.  Summing ramification over
0 and infinity plus the index q at v=infinity should make Riemann--Hurwitz
an equality automatically.  Therefore this global extractor quotient is a
three-value/Belyi-type map but does NOT by itself close H9.             (P9)

## Decision rule

If P1--P9 hold, record the exact result and pivot: state realization is
precisely the problem of transporting the complete marked Keller state
through this finite three-value angular quotient.  The mixed third value at
v=infinity is the same obstruction seen in the terminal eigenfunction/passport
lanes; it cannot be deleted by calling B a coordinate.
