# Clearing the auxiliary binomial pole necessarily destroys the negative Euler weight

Date: 2026-09-16. **AUTHOR PROOF; independent review pending.**
Branch: `worker/r12-03-h10-allstrata-separator-20260916`.

This note tests a quantitative repair of the terminal algebraic eigenfunction.
R12-04 proves that the finite algebraization has genuine affine ramification
above every irreducible component of

    Delta=Q^m-Lambda P^n=0,

while Sol proves that a nonzero eigenfunction integral over `C[P,Q]` cannot
have negative weighted-Euler eigenvalue.  One might therefore try to multiply
the algebraic terminal eigenfunction by enough powers of the binomial divisor
to make it integral while keeping its eigenvalue negative.  This note proves
that the strategy is impossible: the minimum pole-clearing Euler weight is
already strictly larger than the magnitude of the negative eigenvalue.

This is a no-go theorem for that repair, not H10 closure.

## 1. Terminal valuation of the eigenfunction at the mixed binomial fibre

Use the R12-04 notation

    c=H/D=H0/D0,
    rho=(m+n)E-1,
    psi=k^m/h^n,
    R0=h^a k^b,              a*m+b*n=1,
    Yhat^D0=R0(Z)^H0/r^H0,   r=P^a Q^b.                (1)

The exact Wronskian gives at the distinguished mixed-fibre point `Z=infinity`

    ord_infinity(psi-Lambda)=rho,                       (2)

and because

    deg R0=a*mE+b*nE=E,                                 (3)

one has

    ord_infinity R0=-E.                                 (4)

Let `D_i` be any irreducible component of the reduced divisor `Delta=0` in
the original source plane.  R12-04 proves that the finite algebraic cover has
a branch over the generic point of every such `D_i` corresponding to this
same `Z=infinity` point.  The Keller identity also proves that `P,Q` are units
at the generic point of `D_i`, hence `r` is a unit there.

Normalize the divisorial valuation `v_i` on the algebraic branch by

    v_i(Delta)=1.                                       (5)

Since `psi-Lambda=Delta/P^n` and P is a unit, (2) says that one unit of base
divisorial order corresponds to `rho` units of the infinity parameter.
Equations (1),(3),(4) therefore give the rational valuation

    v_i(Yhat)=-E*H0/(rho*D0)=-E*c/rho.                  (6)

This computation is independent of the cyclic quotient degree used to
algebraize the angular constant: passing through an intermediate quotient
rescales numerator and denominator of the valuation by the same ramification
index.

## 2. Minimum polynomial vanishing needed to remove the pole

Let `A in C[x,y]` be a polynomial such that `A*Yhat` is integral at every
branch above the generic point of every component of Delta.  Write

    s_i=ord_(D_i)(A).

Equation (6) forces

    s_i >= E*c/rho.                                     (7)

Thus with

    s0=ceil(E*c/rho),                                   (8)

one has `s_i>=s0` for every irreducible component.  Since Delta is reduced
at those generic points by the exact identity

    J(P,Delta)=m*Q^(m-1)*kappa !=0,                     (9)

its factorization is squarefree there, and consequently

    Delta^s0 divides A                                 (10)

whenever a single polynomial multiplier clears the pole along the complete
binomial divisor.

For an arbitrary polynomial A this divisibility says nothing about whether
`A*Yhat` remains an Euler eigenfunction.  The only relevant multipliers for
the Sol integral-eigenfunction contradiction are Darboux/eigenpolynomial
multipliers.  Because

    V(Delta)=mn*Delta,                                  (11)

every irreducible factor of Delta is a V-Darboux polynomial.  Indeed, if
`Delta=prod delta_i` is its reduced factorization, then

    sum_i V(delta_i)/delta_i=mn.

The summands have disjoint polar divisors; hence each `V(delta_i)/delta_i` is
a polynomial without poles, and degree considerations for the polynomial
vector field force it to be a constant `lambda_i`.  Therefore

    V(delta_i)=lambda_i*delta_i,
    sum_i lambda_i=mn.                                  (12)

Every polynomial V-eigenmultiplier which vanishes to order at least s0 along
each component has Euler weight at least

    s0*sum_i lambda_i=s0*mn,                            (13)

with any additional eigenpolynomial factors contributing nonnegative target
weight.

## 3. The corrected weight is necessarily positive

By definition of the ceiling,

    s0*rho >= E*c.                                      (14)

For coprime `1<m<n` and `E>=1`,

    mnE-rho
      =E*(mn-m-n)+1
      >0.                                               (15)

Indeed `mn-m-n=(m-1)(n-1)-1>=1` for the smallest coprime pair `(2,3)`, and
increases thereafter.  Multiplying (14) by `mn/rho` and using (15) yields

    s0*mn >= E*c*mn/rho > c.                            (16)

Hence if A is an eigenmultiplier of weight lambda_A sufficient to clear all
binomial poles, then

    lambda_A >= s0*mn > c.                              (17)

The terminal eigenfunction has eigenvalue `-c`.  Therefore

    V(A*Yhat)=(lambda_A-c)*(A*Yhat)                     (18)

has **strictly positive**, not negative, eigenvalue.

### Theorem R12-PC

No polynomial V-eigenmultiplier which clears the unavoidable terminal poles
of Yhat along every component of `Q^m-Lambda P^n=0` can turn Yhat into a
negative-weight element integral over `C[P,Q]`.  The minimum clearing weight
already exceeds `c=H/D`.

Thus Sol's no-integral-negative-eigenfunction theorem cannot be activated by
simply multiplying the algebraic eigenfunction by its affine binomial pole
divisor.

## 4. Why invariant rational clearing does not repair this

The ratio

    zeta-Lambda=Delta/P^n                              (19)

has V-weight zero.  Multiplying by a power of (19) can remove the local pole
without changing the eigenvalue, but it introduces a denominator `P^(ns)`.
It therefore does not produce an element integral over `C[P,Q]`; localizing
the target ring at P destroys the nonnegative-weight argument behind Sol's
integrality theorem.  Replacing (19) by Delta restores integrality but costs
exactly the positive weight quantified above.

Likewise clearing one irreducible component only is insufficient: R12-04's
mixed branch occurs above every component, so global target integrality
requires the lower bound (7) on each one.

## 5. Consequence for the remaining strategy

The affine binomial ramification is not a removable nuisance.  Any successful
terminal proof must eliminate it rather than multiply it away.  Equivalent
high-value targets remain:

1. prove the straightening eigenfunction/logarithmic scalar itself lies in the
   original field, activating the Sol mixed-fibre contradiction;
2. construct a finite full-frame integral lattice stable under the source
   derivations, forcing the auxiliary different to vanish;
3. prove the literal marked source-nilpotence certificate in the complete
   H10 forcing algebra, which bypasses the eigenfunction language entirely.

The exact pole computation (6) can be used as a quantitative falsifier for
future proposed denominator-clearance arguments.

## 6. Verification

Predictions were committed before the arithmetic run.  The exact checker
`check_binomial_pole_clearance.py` tests coprime `2<=m<n<=13`, `1<=E<=8`
and rational `c=H/D` for `1<=H<=30`, `1<=D<=12`.  It reports

    363216 PASS, 0 FAIL.

The universal theorem is the algebraic argument above; the sweep is regression
evidence only.
