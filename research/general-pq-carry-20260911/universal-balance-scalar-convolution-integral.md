# Universal scalar convolution integral at every balance

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

The exact affine primitives found at beta5 `rho=5,6` are instances of one
universal identity. At every primitive 2:3 balance, the full scalar bracket
row is a total derivative of a finite convolution. This supplies a family-level
higher-jet invariant; it does not by itself exclude its polynomial solutions.

## 1. Balanced expansions

Let `delta=d(beta-alpha)` and keep a balance `3rho<=5delta`. Write

    Hhat=sum_(i>=0)x^i h_i,
    Nhat=x^rho sum_(i>=0)x^i n_i,
    Qhat=x^(2rho) sum_(i>=0)x^i q_i,
    Rhat=x^(3rho) sum_(i>=0)x^i r_i.                    (1)

Put

    **k=5delta-3rho.**                                   (2)

The scalar Jacobian occurs at total x-order `5delta`, hence at relative
convolution order `k`.

For arbitrary actual hatted x-orders use

    B_NQ(a,b;f,g)=(a-2delta)fg'+(3delta-b)f'g,
    B_HR(a,b;f,g)=(a-delta)fg'+(4delta-b)f'g.           (3)

## 2. Coefficient coincidence at scalar order

Take `i+j=k`. For the `N,Q` pair the actual orders are
`a=rho+i`, `b=2rho+j`. Its two coefficients coincide because

    3delta-(2rho+j)
      =3delta-2rho-(5delta-3rho-i)
      =rho+i-2delta.                                    (4)

Thus this contribution is

    (rho+i-2delta)(n_i q_j)'.                           (5)

For the `H,R` pair the actual orders are `a=i`, `b=3rho+j`, and

    4delta-(3rho+j)
      =4delta-3rho-(5delta-3rho-i)
      =i-delta.                                         (6)

Its contribution after the square-core factor `-2` is

    -2(i-delta)(h_i r_j)'.                              (7)

## 3. Universal affine primitive

Summing all pairs with `i+j=k` gives

    **dF_(delta,rho)/dw=(8/3)J,**                       (8)

where

    **F_(delta,rho)
      =sum_(i+j=k)(rho+i-2delta)n_iq_j
       -2sum_(i+j=k)(i-delta)h_ir_j.**                  (9)

Consequently

    **F_(delta,rho)=c w+c_0, c!=0,**                    (10)

up to the fixed nonzero hatted normalization.

At scalar equality `k=0`, (9) is `delta(2Gr-nq/3)` and recovers the affine
integral used to exclude `3rho=5delta`. For beta5 `delta=4`, `rho=5` gives
the fifth convolution in the `a=15` note, while `rho=6` gives

    -2nq2-n1q1+8Gr2+6h1r1+4h2r.                       (11)

## 4. Scope and next use

Equation (10) is a uniform finite invariant at the scalar jet, not an
integrability claim for all higher coefficient rows. Its useful content is
that every surviving balance must realize a nonconstant affine polynomial as
the explicit convolution (9). The next family target is to combine (9) with
two-ended support or UFD-factor transport, rather than extend the falsified
row-by-row recursion.
