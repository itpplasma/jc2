# Full D-adic boundary syzygy

11 September 2026. AUTHOR PROOF; independent review pending. This extends the old identity F_p=-(L/p)F_1 from the two-digit remainder to the complete D-adic remainder.

## Theorem

Use the full D-adic state

    A=D^p+sum_(h=0)^(p-2) C_h D^h

and let F_k be the D^(-k) block numerators of

    S=sum_r a_r A^(r/p),

with polynomial Magnus columns r divisible by p omitted from the negative-tail block system.

Then

    **F_p=-(1/p) sum_(h=1)^(p-2) h C_h F_h.**            (1)

No remainder-degree restriction and no parameter inversion is used.

## Proof

For a multi-index nu=(nu_0,...,nu_(p-2)), put

    n=|nu|,
    s(nu)=sum_h h nu_h.

A monomial prod C_h^(nu_h) from column r lies in F_p exactly when

    p=sum_h(p-h)nu_h-r,

so

    r=p(n-1)-s(nu),
    lambda:=r/p=n-1-s(nu)/p.                             (2)

Its coefficient in F_p is

    c_nu=a_r binom(lambda,n) multinomial(n;nu).           (3)

Suppose h>=1 and nu_h>0. Removing one C_h changes the block number by -(p-h), so the resulting monomial lies in F_h. Let c_(nu-e_h)^(h) be its coefficient there. Direct binomial comparison gives

    c_nu / c_(nu-e_h)^(h)
       =(lambda-n+1)/nu_h
       =-s(nu)/(p nu_h).                                 (4)

Therefore the coefficient of prod C_h^(nu_h) in

    sum_(h=1)^(p-2) h C_h F_h

is

    sum_h h c_(nu-e_h)^(h)
      =-p c_nu * (sum_h h nu_h)/s(nu)
      =-p c_nu,                                          (5)

provided s(nu)>0.

If s(nu)=0, every positive-index digit is absent and only C_0 occurs. Then (2) gives

    r=p(n-1),

so the source column is polynomial and is omitted from the negative-tail block system. Thus there is no unmatched term.

Equation (5) proves (1) term by term.

## Checks against previous cases

If only C_1=L and C_0=E are nonzero, (1) becomes

    F_p=-(L/p)F_1,

exactly the previously proved two-digit identity.

For p=8 the complete arbitrary-remainder relation is

    F_8=-(1/8)(
       C_1 F_1+2C_2 F_2+3C_3 F_3+4C_4 F_4+5C_5 F_5+6C_6 F_6).

This applies directly to the genuine (72,108) tuple (alpha,beta,p,q)=(4,5,8,12), irrespective of the approximate-root remainder degree.

For p=6 it gives

    F_6=-(1/6)(C_1F_1+2C_2F_2+3C_3F_3+4C_4F_4),

so the old F_6=-(L/6)F_1 is the low-remainder specialization C_2=C_3=C_4=0.

## Significance and scope

The identity shows that the boundary block F_p never introduces an independent arbitrary-remainder state: it is an exact weighted combination of the first p-2 positive blocks and the existing D-adic digits.

Together with the multi-digit differential chain in `full-d-adic-block-calculus.md`, this supplies a finite block skeleton for the entire approximate-root remainder range. It does not by itself prove inconsistency or original polynomial descent.
